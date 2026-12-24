# prdb SDKs

Official client libraries for the [prdb Public API](https://apidocs.prdb.net/),
in Python, TypeScript, Go and C#.

All four are generated with [Kiota](https://learn.microsoft.com/openapi/kiota/)
from the API's own OpenAPI document, so every language exposes the same 76
operations with the same shapes. The generated code is committed, so you can
read it here on GitHub and build the SDKs without installing a generator.

| Language | Package | Directory |
|---|---|---|
| Python | `prdb-sdk` | [`python/`](python/) |
| TypeScript | `@prdb/sdk` | [`typescript/`](typescript/) |
| Go | `github.com/prdb-net/prdb-sdk/go` | [`go/`](go/) |
| C# | `Prdb.Sdk` | [`csharp/`](csharp/) |

## Authentication

Every endpoint except `GET /health` requires a PRDB API key. Pass the key to
the client once. The SDK sends `Authorization: Bearer <key>` under
`/pacanido/v1/` and `/pacanido/profiles/net.prdb/v1/`, and `X-Api-Key`
everywhere else. Sending both headers causes the API to reject the request.

All four SDKs refuse redirects to another origin. They require an `https` base
URL except on loopback (`localhost`, `127.0.0.1` or `::1`), where plain `http`
works for a local server.

Neither the HTTP stacks nor Kiota do this for us — they strip only
`Authorization` across origins, and `X-Api-Key` is a custom header. It is the
wrappers' own rule, and each SDK has a test for it.

All API keys and MCP connections for an account share hourly and rolling
31-day request budgets. Each REST call costs one unit, and MCP batch work
counts one unit per target. Interrupted MCP plans reuse their reserved units.
`GET /rate-limit` reports the remaining units in both windows, and a `429`
response carries a `Retry-After` header.

## Pacanido v1

Use `GET /pacanido/v1/capabilities` to check the connection. For
`POST /pacanido/v1/lookup`, supply `hashes.oshash` as 16 lowercase hexadecimal
digits. An exact match contains a sidecar document with one version. Optional
metadata such as a portrait or publication date can be absent. Unknown and
ambiguous hashes both return HTTP 404.

`POST /pacanido/v1/lookup/batch` accepts 1–50 items with distinct integer IDs
from 0 to 99. Use each result's ID and `status` (`match`, `missing` or `error`)
to find the matching document. The whole batch costs one request.

Pass a preview path or portrait ID from the document to
`GET /pacanido/v1/artwork/{id}` for JPEG, PNG or WebP bytes.

`POST /pacanido/v1/catalog` browses a collection and `POST /pacanido/v1/search`
searches one. Both return up to 100 records per page. For videos, you can filter
by release date. Repeat the same collection, query and filters with each cursor.

`POST /pacanido/v1/sync` keeps a local copy of a collection current. Omit the
cursor for a snapshot and continue with `nextCursor` until you receive a
`checkpoint`. Use the checkpoint to request later changes. Start again without a
cursor after HTTP 410. `POST /pacanido/v1/video` fetches the complete document
for an ID from the `hashIndex` collection.

The same operations exist under `/pacanido/profiles/net.prdb/v1/`, for clients
that use the [net.prdb profile](https://api.prdb.net/pacanido/profiles/net.prdb.json).

## Quickstart

The request builders mirror the API's URL structure, so `GET /videos/{id}` reads
the same way in all four languages.

**Python**

```python
from prdb_sdk import create_client

client = create_client(api_key="...")
page = await client.videos.get()
video = await client.videos.by_id(video_id).get()
```

**TypeScript**

```ts
import { createClient } from "@prdb/sdk";

const client = createClient({ apiKey: "..." });
const page = await client.videos.get();
const video = await client.videos.byId(videoId).get();
```

**Go**

```go
client, err := prdb.NewClient("...")
if err != nil {
    return err
}
page, err := client.Videos().Get(ctx, nil)
video, err := client.Videos().ById(videoID).Get(ctx, nil)
```

**C#**

```csharp
var client = PrdbClientFactory.Create("...");
var page = await client.Videos.GetAsync();
var video = await client.Videos[videoId].GetAsync();
```

Each directory has its own README with installation instructions and the
details for that language.

## What the API offers

Videos, actors and sites with their metadata; the scene pre-database; file
hashes for videos; the images a site supplies for a video and the ones users
submit; and the per-user lists built on top of all of it — favourite actors and
sites, and wanted videos.

Clients contribute hash-to-video assignments through
`POST /videos/filehash-submissions`. Non-conflicted submissions are aggregated
once enough distinct users agree, and the resulting set is available through
`GET /videos/filehashes/latest` and `/changes`; no indexer is named in that
loop. A `UserConfirmed` contribution must be opt-in and off by default, while a
`ClientDetected` contribution may default on but must be switchable off.
The optional technical profile submitted with an assignment comes back on every
filehash payload and its change feed. Videos expose the resulting consensus
duration and, in detail responses, counts of known files by stored resolution
and video codec.

Endpoints named `/{resource}/changes` are delta feeds. They return the current
state of rows changed since a cursor, including soft-deleted rows as tombstones,
rather than a full history of every mutation — which makes them the right tool
for keeping a local copy in sync. All of them page the same way, so one cursor
loop drives any of them.

Every feed reads two minutes behind the server clock. A row is returned once its
`updatedAtUtc` is at least that old, and a page's `serverTimeUtc` is the server
clock minus that delay, never older than a row on the page. The server stamps a
row before it commits it; reading up to the present could hand out a cursor
beyond a row that was not visible yet, and that row would never be returned.
So changes reach a consumer up to two minutes after they are made, and
persisting `serverTimeUtc` as the next `since` after an empty page stays
correct.

`GET /videos/changes` and `GET /sites/changes` include current catalogue
content and minimal deletion tombstones. They support a full baseline and
include edits to nested content. See [Catalogue synchronization](docs/catalog-sync.md)
for cursor handling and the request builders in each language.

`previewEnrichmentEligible` on video detail, `POST /videos/batch` and
`GET /videos/changes` says whether prdb would welcome a preview image for the
video from a client that already holds one of its files. Version 3 covers
confirmed active videos on OnlyFans or Fansly that pass the preview checks.
Use the flag to select preview candidates from files you already hold, and
verify file identity and posting freshness independently. The value can
change without the video being edited, and every change reaches the feed.
Tombstones carry `false`. Generated types make it nullable in
every language, so a response from an older server that omits it reads as
`null`/`None`/`nil`/`undefined`: treat that as unknown, never as eligible or as
`false`.

`POST /releases/resolve` identifies single-video release metadata before acquisition,
with typed decisions, Site/Actor context and recheck times. See
[Release resolution](docs/release-resolution.md) for safe automatic selection,
nullable fields and the distinction from file/hash identification.

`GET /videos/images/changes` is the exception to the tombstones: those rows are
hard deleted, so its `eventType` is only ever `created` or `updated`, and a
removed image stops appearing rather than arriving as a `deleted` event. A
consumer that needs to notice removals has to reconcile against the images it
already holds.

`GET /video-user-images/changes` reports visibility rather than storage. An
image that is deleted, or hidden, denied or removed in moderation, arrives as
`deleted` with an empty `url` and a null `vttUrl`; if moderation restores it, it
reappears as `updated` with its URLs. `url` stays a non-nullable string, so
treat `""` as "no image" rather than as a URL to request.

## Creator platforms and accounts

`GET /platforms` lists active publishing platforms with stable UUIDs, keys and
titles. Platforms are separate from studio-group Networks. Site and Video
catalogue payloads carry nullable `platformId`, `platformKey`, `platformTitle`
and `accountHandle` fields, including nested sites, favorite/ignored sites and
current-state change feeds. Classic sites have null platform metadata.

`GET /sites` and `GET /videos` accept `PlatformId` to select one platform or
`ClassicOnly=true` to select sites without a platform and their videos. Leave
both unset for the full catalogue; combining the filters returns the existing
validation problem response.

In Go, use `WithUrl` for filtered Video requests: the pinned runtime also
visits the unset timestamp fields in a typed Video query configuration and
panics. See the [Go filter example](go/README.md#platform-filters).

`GET /actors/{id}/accounts` and `GET /sites/{id}/owners` return confirmed
creator account relationships, with at most 200 items in deterministic order.
Guest credits do not imply ownership. All three new endpoints require an API
key.

| Language | Platforms | Actor accounts | Site owners |
|---|---|---|---|
| Python | `client.platforms.get()` | `client.actors.by_actor_id(actor_id).accounts.get()` | `client.sites.by_id(site_id).owners.get()` |
| TypeScript | `client.platforms.get()` | `client.actors.byActorId(actorId).accounts.get()` | `client.sites.byId(siteId).owners.get()` |
| Go | `client.Platforms().Get(ctx, nil)` | `client.Actors().ByActorId(actorID).Accounts().Get(ctx, nil)` | `client.Sites().ById(siteID).Owners().Get(ctx, nil)` |
| C# | `client.Platforms.GetAsync()` | `client.Actors[actorId].Accounts.GetAsync()` | `client.Sites[siteId].Owners.GetAsync()` |

Full reference: <https://apidocs.prdb.net/>

## Ratings

All four SDKs support separate Actor/Video rating summaries, the authenticated
account's own stars and immutable review text, and the paginated
`GET /ratings/mine` collection. All 13 operations require an API key; existing
catalogue and change-feed payloads do not include ratings or review text.

See [Ratings](docs/ratings.md) for request builders, idempotency keys, safe review
states and pagination. Version 0.26.0 renames Actor item access to Python
`by_actor_id`, TypeScript `byActorId` and Go `ByActorId`, including existing
Actor detail/account calls. C# keeps its indexer.

## Video hashing

Several endpoints identify a file by its `osHash` and `pHash` rather than by its
name. Both are defined in [`docs/video-hashing.md`](docs/video-hashing.md),
which is normative and detailed enough to implement from — including public test
vectors, because "compatible with everyone else's hashes" is otherwise just a
claim.

The values are only comparable if everyone computes them the same way: two
64-bit perceptual hashes from different methods sit about 32 bits apart whether
or not they describe the same video. They match what
[Stash](https://github.com/stashapp/stash) computes, bit for bit.

For C# there is a package that implements it —
[`Prdb.Hashing`](csharp/src/Prdb.Hashing/), separate from the SDK because it
starts processes and needs ffmpeg:

```csharp
string? osHash = OsHash.Compute(path);
var result = await new VideoPerceptualHasher().ComputeAsync(path);
```

The other three languages have no such package yet. The specification is the
contract, not the C# code, so an implementation that agrees with the test
vectors is correct whatever it shares.

## Regenerating

The spec is pinned at [`spec/openapi.json`](spec/openapi.json) and the generated
code is committed alongside it. The two are always updated together.

```bash
scripts/update-spec.sh   # refresh spec/openapi.json from apidocs.prdb.net
scripts/generate.sh      # regenerate all four SDKs
```

`scripts/generate.sh` only rewrites the `generated/` directories. The
hand-written wrapper next to each one — the few dozen lines that wire up
authentication and the base URL — is never touched.

The Kiota version is pinned in [`scripts/config.sh`](scripts/config.sh). CI
re-runs the generation and fails if the result differs from what is committed,
so the checked-in code cannot silently drift from the spec.

## Contributing

Bug reports and pull requests are welcome — see
[CONTRIBUTING.md](CONTRIBUTING.md) for how to set up, run the tests and report
a bug against the right layer.

Two things worth knowing before you start: the `generated/` directories are not
editable by hand, because the next run overwrites them, and everything in this
repository is in English, including commit messages.

Released changes are listed in [CHANGELOG.md](CHANGELOG.md).

## License

MIT — see [LICENSE](LICENSE).

## Efficient synchronization

Version 0.22.0 adds the bounded Video baseline and Identification freshness
validation in all four SDKs. See [sync adoption](docs/sync-adoption.md) for the
shared contract, restart safety, older-server fallback and quota behavior.
