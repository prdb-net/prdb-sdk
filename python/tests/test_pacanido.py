"""Pacanido and REST share a key but never send both headers."""

import json
from pathlib import Path

import httpx
import pytest
from kiota_abstractions.base_request_configuration import RequestConfiguration

from prdb_sdk import CrossOriginRedirectError, create_client
from prdb_sdk.generated.models.pacanido_batch_item import PacanidoBatchItem
from prdb_sdk.generated.models.pacanido_batch_lookup import PacanidoBatchLookup
from prdb_sdk.generated.models.pacanido_hashes import PacanidoHashes
from prdb_sdk.generated.models.pacanido_lookup import PacanidoLookup
from prdb_sdk.generated.models.pacanido_search import PacanidoSearch
from prdb_sdk.generated.models.problem_details import ProblemDetails

FIXTURE = json.loads((Path(__file__).resolve().parents[2] / "tests/fixtures/pacanido.json").read_text())
BASE = "https://api.example.test/root"
IMAGE = b"\xff\x00\x80\xfe"


async def test_pacanido_contract():
    match = FIXTURE["response"]["results"][0]["match"]

    def respond(request):
        path = request.url.path
        if path == "/root/health":
            assert request.headers.get_list("X-Api-Key") == ["test-key"]
            assert "Authorization" not in request.headers
            return httpx.Response(200, json={"status": "healthy"})
        assert request.headers.get_list("Authorization") == ["Bearer test-key"]
        assert "X-Api-Key" not in request.headers
        if path == "/root/pacanido/v1/capabilities":
            return httpx.Response(200, json=FIXTURE["capabilities"])
        if path == "/root/pacanido/v1/lookup":
            body = json.loads(request.content)
            if body == FIXTURE["unknown"]:
                return httpx.Response(404, json=FIXTURE["notFound"])
            assert body == FIXTURE["lookup"]
            return httpx.Response(200, json=match)
        if path == "/root/pacanido/v1/lookup/batch":
            assert json.loads(request.content) == FIXTURE["batch"]
            return httpx.Response(200, json=FIXTURE["response"])
        assert path == "/root/pacanido/v1/artwork/preview-1"
        return httpx.Response(200, content=IMAGE, headers={"Content-Type": "image/webp"})

    headers = {"X-Api-Key": "old", "Authorization": "Bearer old"}
    async with httpx.AsyncClient(transport=httpx.MockTransport(respond), headers=headers) as http:
        client = create_client("test-key", base_url=BASE + "/", http_client=http)
        api = client.pacanido.v1
        config = RequestConfiguration()
        for name, value in headers.items():
            config.headers.add(name, value)
        caps = await api.capabilities.get(config)
        assert (caps.authentication, caps.max_batch_size) == ("bearer", 50)
        known = PacanidoHashes(oshash="0123456789abcdef")
        unknown = PacanidoHashes(oshash="aaaaaaaaaaaaaaaa")
        doc = (await api.lookup.post(PacanidoLookup(hashes=known))).document
        assert doc.versions[0].hashes.oshash == known.oshash
        assert doc.video.description is None and doc.video.published_on is None
        assert doc.people[0].custom_social_url1 == "https://example.test/alex"
        assert doc.people[1].portrait is None
        with pytest.raises(ProblemDetails) as error:
            await api.lookup.post(PacanidoLookup(hashes=unknown))
        assert error.value.status == 404
        batch = PacanidoBatchLookup(items=[
            PacanidoBatchItem(id=0, hashes=known), PacanidoBatchItem(id=99, hashes=unknown)
        ])
        hit, miss = (await api.lookup.batch.post(batch)).results
        assert (hit.id, hit.status, hit.match.confidence) == (0, "match", "exact")
        assert (miss.id, miss.status, miss.match) == (99, "missing", None)
        assert await api.artwork.by_id(doc.preview_images[0].path).get() == IMAGE
        assert (await client.health.get(config)).status == "healthy"
        assert http.headers["X-Api-Key"] == "old"


async def test_pacanido_redirects_reselect_credentials_only_on_the_same_origin():
    def respond(request):
        assert request.url.host == "api.example.test"
        if request.url.path == "/root/pacanido/v1/capabilities":
            assert request.headers["Authorization"] == "Bearer test-key"
            return httpx.Response(307, headers={"Location": "/root/health"})
        assert request.headers["X-Api-Key"] == "test-key"
        assert "Authorization" not in request.headers
        return httpx.Response(307, headers={"Location": "https://other.example.test/"})

    async with httpx.AsyncClient(transport=httpx.MockTransport(respond)) as http:
        client = create_client("test-key", base_url=BASE, http_client=http)
        with pytest.raises(CrossOriginRedirectError):
            await client.pacanido.v1.capabilities.get()


async def test_pacanido_profile_routes_use_the_bearer_token_and_reselect_it_on_redirects():
    paths = []

    def respond(request):
        assert request.url.host == "api.example.test"
        paths.append(request.url.path)
        if request.url.path == "/root/health":
            assert request.headers["X-Api-Key"] == "test-key"
            assert "Authorization" not in request.headers
            return httpx.Response(
                307, headers={"Location": "/root/pacanido/profiles/net.prdb/v1/capabilities"})
        assert request.headers["Authorization"] == "Bearer test-key"
        assert "X-Api-Key" not in request.headers
        if request.url.path.endswith("/capabilities"):
            return httpx.Response(307, headers={"Location": "https://other.example.test/"})
        return httpx.Response(200, json={})

    async with httpx.AsyncClient(transport=httpx.MockTransport(respond)) as http:
        client = create_client("test-key", base_url=BASE, http_client=http)
        await client.pacanido.profiles.net_prdb.v1.search.post(PacanidoSearch(query="example", limit=1))
        with pytest.raises(CrossOriginRedirectError):
            await client.health.get()
    assert paths == [
        "/root/pacanido/profiles/net.prdb/v1/search",
        "/root/health",
        "/root/pacanido/profiles/net.prdb/v1/capabilities",
    ]


async def test_pacanido_credentials_are_bound_to_the_api_host_and_path():
    def respond(request):
        assert "Authorization" not in request.headers
        if request.url.host == "api.example.test":
            assert request.headers["X-Api-Key"] == "test-key"
        else:
            assert "X-Api-Key" not in request.headers
        return httpx.Response(200, json={})

    async with httpx.AsyncClient(transport=httpx.MockTransport(respond)) as http:
        api = create_client("test-key", base_url=BASE, http_client=http).pacanido.v1
        await api.capabilities.with_url(BASE + "/pacanido/v10/?next=/pacanido/v1/").get()
        await api.capabilities.with_url(BASE + "/pacanido/profiles/net.prdb/v10/").get()
        await api.capabilities.with_url(BASE + "/pacanido/profiles/net.prdb.json").get()
        # Older Kiota rejects a foreign host before transport. Newer Kiota
        # sends the request without credentials, like the other SDKs.
        for path in ("/pacanido/v1/capabilities", "/pacanido/profiles/net.prdb/v1/capabilities"):
            foreign = "https://other.example.test/root" + path
            try:
                await api.capabilities.with_url(foreign).get()
            except ValueError as error:
                assert foreign in str(error)
