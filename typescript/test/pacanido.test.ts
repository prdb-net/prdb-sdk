import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { it } from "node:test";
import { createClient, CrossOriginRedirectError } from "../src/index.js";

const fixture = JSON.parse(readFileSync(new URL("../../../tests/fixtures/pacanido.json", import.meta.url), "utf8"));
const baseUrl = "https://api.example.test/root";
const image = new Uint8Array([255, 0, 128, 254]);

it("uses one credential per route and preserves the Pacanido wire contract", async () => {
	const client = createClient({
		apiKey: "test-key", baseUrl: baseUrl + "/",
		customFetch: async (url, init) => {
			const headers = new Headers(init.headers);
			const path = new URL(url).pathname;
			if (path === "/root/health") {
				assert.equal(headers.get("X-Api-Key"), "test-key");
				assert.equal(headers.get("Authorization"), null);
				return Response.json({ status: "healthy" });
			}
			assert.equal(headers.get("Authorization"), "Bearer test-key");
			assert.equal(headers.get("X-Api-Key"), null);
			switch (path) {
				case "/root/pacanido/v1/capabilities":
					return Response.json(fixture.capabilities);
				case "/root/pacanido/v1/lookup": {
					const body = await new Response(init.body).json();
					if (body.hashes.oshash === fixture.unknown.hashes.oshash) {
						return Response.json(fixture.notFound, { status: 404 });
					}
					assert.deepEqual(body, fixture.lookup);
					return Response.json(fixture.response.results[0].match);
				}
				case "/root/pacanido/v1/lookup/batch":
					assert.deepEqual(await new Response(init.body).json(), fixture.batch);
					return Response.json(fixture.response);
				default:
					assert.equal(path, "/root/pacanido/v1/artwork/preview-1");
					return new Response(image, { headers: { "content-type": "image/png" } });
			}
		},
	});
	const api = client.pacanido.v1;
	const config = { headers: { "X-Api-Key": "old", Authorization: "Bearer old" } };
	const caps = await api.capabilities.get(config);
	assert.equal(caps?.authentication, "bearer");
	assert.equal(caps?.maxBatchSize, 50);
	const hashes = { oshash: "0123456789abcdef" };
	const unknown = { oshash: "aaaaaaaaaaaaaaaa" };
	const doc = (await api.lookup.post({ hashes }))?.document;
	assert.equal(doc?.versions?.[0].hashes?.oshash, hashes.oshash);
	assert.ok(doc?.video);
	assert.ok(doc.video.description == null && doc.video.publishedOn == null);
	assert.equal(doc.people?.[0].customSocialUrl1, "https://example.test/alex");
	assert.ok(doc.people?.[1].portrait == null);
	await assert.rejects(api.lookup.post({ hashes: unknown }), { status: 404 });
	const batch = await api.lookup.batch.post({ items: [{ id: 0, hashes }, { id: 99, hashes: unknown }] });
	const [hit, miss] = batch!.results!;
	assert.deepEqual([hit.id, hit.status, hit.match?.confidence], [0, "match", "exact"]);
	assert.deepEqual([miss.id, miss.status], [99, "missing"]);
	assert.ok(miss.match == null);
	const bytes = await api.artwork.byId(doc.previewImages![0].path!).get();
	assert.deepEqual(new Uint8Array(bytes!), image);
	assert.equal((await client.health.get(config))?.status, "healthy");
});

it("reselects credentials on same-origin redirects and refuses an origin change", async () => {
	const client = createClient({
		apiKey: "test-key", baseUrl,
		customFetch: async (url, init) => {
			const headers = new Headers(init.headers);
			if (url === baseUrl + "/pacanido/v1/capabilities") {
				assert.equal(headers.get("Authorization"), "Bearer test-key");
				return Response.redirect(baseUrl + "/health", 307);
			}
			assert.equal(url, baseUrl + "/health");
			assert.equal(headers.get("X-Api-Key"), "test-key");
			assert.equal(headers.get("Authorization"), null);
			return Response.redirect("https://other.example.test/", 307);
		},
	});
	await assert.rejects(client.pacanido.v1.capabilities.get(), CrossOriginRedirectError);
});

it("uses the bearer token on profile routes and reselects it on redirects", async () => {
	const paths: string[] = [];
	const client = createClient({
		apiKey: "test-key", baseUrl,
		customFetch: async (url, init) => {
			const headers = new Headers(init.headers);
			const path = new URL(url).pathname;
			paths.push(path);
			const rest = path === "/root/health";
			assert.equal(headers.get("X-Api-Key"), rest ? "test-key" : null);
			assert.equal(headers.get("Authorization"), rest ? null : "Bearer test-key");
			if (rest) return Response.redirect(baseUrl + "/pacanido/profiles/net.prdb/v1/capabilities", 307);
			if (path.endsWith("/capabilities")) return Response.redirect("https://other.example.test/", 307);
			return Response.json({});
		},
	});
	await client.pacanido.profiles.netPrdb.v1.search.post({ query: "example", limit: 1 });
	await assert.rejects(client.health.get(), CrossOriginRedirectError);
	assert.deepEqual(paths, [
		"/root/pacanido/profiles/net.prdb/v1/search", "/root/health", "/root/pacanido/profiles/net.prdb/v1/capabilities",
	]);
});

it("binds Pacanido credentials to the API host and path", async () => {
	const client = createClient({
		apiKey: "test-key", baseUrl,
		customFetch: async (url, init) => {
			const headers = new Headers(init.headers);
			assert.equal(headers.get("Authorization"), null);
			assert.equal(headers.get("X-Api-Key"), new URL(url).hostname === "api.example.test" ? "test-key" : null);
			return Response.json({});
		},
	});
	const caps = client.pacanido.v1.capabilities;
	await caps.withUrl(baseUrl + "/pacanido/v10/?next=/pacanido/v1/").get();
	await caps.withUrl(baseUrl + "/pacanido/profiles/net.prdb/v10/").get();
	await caps.withUrl(baseUrl + "/pacanido/profiles/net.prdb.json").get();
	await caps.withUrl("https://other.example.test/root/pacanido/v1/capabilities").get();
	await caps.withUrl("https://other.example.test/root/pacanido/profiles/net.prdb/v1/capabilities").get();
});
