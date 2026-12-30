# Changelog

All four SDKs share this file and one version number, because they are
generated from the same OpenAPI document and released together.

`Prdb.Hashing` is not one of them and is versioned separately; its changes are
in [`csharp/src/Prdb.Hashing/CHANGELOG.md`](csharp/src/Prdb.Hashing/CHANGELOG.md).

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and the project follows [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

Entries describe what changed for someone *using* an SDK. A regeneration that
moves a thousand lines but no API surface is not worth an entry; a property that
changed type is, whichever language it landed in.

## [Unreleased]

## [0.32.0] - 2026-12-30

### Added

- Sites carry an optional `description`: prdb's own editorial text about the
  site, as plain text of at most 4,000 characters. It is on the sites returned
  by `GET /sites` and `GET /sites/changes`, and is null when there is no text
  or, in the change feed, when the site is deleted.

## [0.31.0] - 2026-12-24

### Added

- All four SDKs support Pacanido `catalog`, `search`, `sync` and `video`. Use
  them to browse or search a collection, keep a local copy current and fetch a
  complete video document.
- All Pacanido operations are also available under
  `/pacanido/profiles/net.prdb/v1/`. The SDK sends the key as a bearer token
  there, as it does under `/pacanido/v1/`.
- Pacanido documents carry `sources`, `categories`, `profileId` and
  `profileRevision`. People, studios, videos and capabilities have additional
  properties, and a version has an `id`.

### Changed

- **`PacanidoVersion.hashes` has the type `PacanidoVersionHashes`** instead of
  `PacanidoHashes`, and adds an optional `sha256`. Code that names the old type
  for this property must change. Lookup requests still use `PacanidoHashes`.
- The `status` of a Pacanido batch result can be `error`, in addition to
  `match` and `missing`.
- `POST /videos/identify` returns `Strong` for more files. A match by
  `SiteDateTitle` or `ReleaseName` is strong when site and release date agree,
  and so do at least two significant title words or the full name of a credited
  actor. Weaker agreement is `Probable`. A single matching title word now
  returns a `videoId`, where the API used to return only the site. The change is
  on the server and also affects earlier SDK versions.

## [0.30.0] - 2026-12-13

### Added

- All four SDKs support Pacanido v1 capabilities, single and batch OSHash
  lookups, and binary artwork downloads. Unknown or ambiguous hashes return
  HTTP 404 individually and a `missing` result in a batch.
- Pass the same PRDB key as before. The SDK sends it as a bearer token under
  `/pacanido/v1/` and in `X-Api-Key` on other routes. It selects the header
  again on same-origin redirects and refuses cross-origin redirects.

## [0.29.0] - 2026-11-28

### Added

- All four SDKs expose `POST /videos/identify/suggestions` for manual review.
  Send up to 16 perceptual hashes with unique file references. Each result
  lists the nearest candidate videos within two bits, including ties, or an
  empty list when there is no candidate.

## [0.28.0] - 2026-11-28

### Added

- Video list, detail, batch, baseline and change-feed responses expose the
  catalogue `orientation` enum with wire values `straight`, `trans`, `gay`
  and `unknown`. Videos without an assigned orientation and change-feed
  tombstones carry `unknown`. A site-wide orientation assignment advances the
  change timestamp of each affected video.

## [0.27.0] - 2026-11-27

### Added

- `GET /tags` returns the active video tag vocabulary in one response, with a
  stable key and a display name for each tag.
- Video detail, summary and change-feed models expose `alternativeTitle`,
  `durationSeconds` and `tags`. `durationSeconds` is the catalogue duration in
  whole seconds. `durationMs` still reports the consensus measured from files.
  Videos without active tags return an empty list. Change-feed tombstones
  return null for the alternative title and catalogue duration, and an empty
  list for tags.

### Documentation

- Explain the shared per-account API and MCP request budget, Fansly preview
  eligibility and the `logoUrl` field for classic studio Sites.

## [0.26.0] - 2026-11-13

### Added

- **Authenticated ratings.** All four SDKs expose 13 new operations: separate
  Actor/Video rating summaries, own-rating reads, star updates, immutable review
  submissions, review/rating deletions and the filtered `/ratings/mine`
  collection. Includes nullable owner models, safe review states, typed problem
  responses, accepted `202` receipts and bodyless `204` deletions. See
  [Ratings](docs/ratings.md) for idempotency, pagination and runtime details.
- Refresh the complete published spec, including `ExternalSite` value
  `Fansly` (6) and preview-enrichment eligibility version 3, which includes
  confirmed Fansly videos alongside OnlyFans videos.

### Compatibility notes

- **Actor builder rename.** The new `actorId` path parameters cause the pinned
  Kiota generator to rename Actor item access: Python `by_id` becomes
  `by_actor_id`, TypeScript `byId` becomes `byActorId`, and Go `ById` becomes
  `ByActorId`. This also applies to existing Actor detail/account calls. The
  concrete builder is now `ActorItemRequestBuilder` instead of
  `ActorsItemRequestBuilder`. C# keeps `client.Actors[id]`; Video access is
  unchanged. Update direct builder imports and explicit type annotations too.
- Ratings are separate from catalogue/list/batch/search/change-feed payloads.
  Existing HTTP routes and cursor contracts remain unchanged; no catalogue
  resync or downstream ratings adoption is required.
- TypeScript's pinned JSON runtime reads null object fields as empty objects:
  check `rating?.id` and `review?.id` for absence. Go callers must use `WithUrl`
  for `/ratings/mine`, because the pinned runtime cannot handle its typed date
  query parameters, even when unset. Both cases are covered by contract tests.

## [0.25.0] - 2026-11-01

### Added

- **Site logo URLs.** `SiteSummaryDto` (`GET /sites`) and `SiteChangeSiteDto`
  (`GET /sites/changes`, `items[].site`) gain `logoUrl`: an absolute CDN URL of
  the studio's logo, or null. It is set for classic studio sites whose logo is
  known; creator accounts carry none, and a deleted site in the change feed
  always reports null. It is a plain nullable string in all four SDKs.

### Compatibility notes

- Additive only. No route, request body, status code or change-feed cursor
  changed, so existing callers keep working without updating.

## [0.24.0] - 2026-10-25

### Added

- **Stable Actor and Site public IDs.** Actor and Site list/detail models,
  nested Video Actor/Site models, favourites, ignored sites and their change
  payloads expose `publicId`. Video summaries expose `sitePublicId` alongside
  `siteId`. Actor IDs use `A` followed by at least eight decimal digits (for
  example, `A00000043`); Site IDs use `S` followed by at least six (for example,
  `S000002`). Larger numbers grow without truncation. These are strings; retain
  their prefix and leading zeroes.
- Actor and Site list `search` parameters accept exact public IDs. Retained
  merged Actor IDs resolve to the active canonical Actor. Existing Actor/Site
  rows are stamped by the migration so their IDs reach change-feed consumers.

### Compatibility notes

- Existing GUID identities, routes, request bodies and status codes remain
  unchanged. Public IDs supplement the GUIDs.
- `SiteChangeSiteDto.publicId` is required but nullable: a Site deleted before
  numbering was introduced has no assigned public ID. Other catalogue public
  IDs are non-null in the API contract. The generated SDKs retain Kiota's
  optional model properties, so an older server omitting a field can still be
  read.

## [0.23.0] - 2026-10-24

### Added

- **A sixth identification rung.** `IdentifyMatchKind` (`matchedBy` on
  `IdentifyVideoResultDto`) gains `SiteDateTitle` (6): the file name carries the
  site, the release date and the whole title of exactly one of that site's
  videos released that day. It comes with `confidence` `Probable` (2), or
  `Ambiguous` (5) with candidates when several videos of that day match.
  `matchedBy` stays a plain integer in all four SDKs, so only its documentation
  changes; code that handles unknown values keeps working. No field, route or
  status code changed.
- Refresh the complete published spec, including clarified descriptions of how
  a preview image submitted for a video counts as a filehash submission of its
  uploader, and of `filesize` and `submissionCount` on filehash records.

## [0.22.0] - 2026-10-22

### Added

- **Bounded Video baseline.** `GET /videos/baseline` returns full documents in a
  fixed creation window, an opaque continuation and the changes-feed start
  watermark. The typed 413 error carries the exceptional Video ID and resume
  cursor. See [sync adoption](docs/sync-adoption.md) for durable checkpoints,
  catch-up, tombstones and quota costs.
- **Identification freshness.** Opt in with `includeFreshness`, retain the
  original tuple and proof, then validate batches of up to 200. Typed results
  distinguish `unchanged`, `identified` and `reidentify`. Missing/expired proofs
  remain normal; older servers remain compatible with ordinary Identify.
- Refresh the complete published spec, including image-upload idempotency and
  typed conflict codes, and clarified shared rolling-quota descriptions.

### Compatibility notes

- Go callers must use the documented `WithUrl` baseline form for date query
  parameters: the pinned Kiota runtime panics on typed date parameters, and
  newer versions still drop them. The tested raw-URL form retains typed
  responses and errors. Runtime floors and the generator remain unchanged.
- TypeScript materializes a null model result as an empty object. Switch on the
  freshness status and only read `result` for `identified`.

## [0.21.0] - 2026-10-17

### Added

- **Preview-enrichment eligibility.** `VideoDetailDto` (`GET /videos/{id}`,
  `POST /videos/batch`) and `VideoChangeVideoDto` (`GET /videos/changes`) carry
  `previewEnrichmentEligible`: whether prdb would welcome a preview image for the
  video from a client that already holds one of its files. It is a selection hint,
  not a download instruction or proof of file identity. Eligibility can disappear
  after an image is published, a mapping is withdrawn or the video is deleted;
  every change reaches the feed and tombstones carry `false`. The property is
  nullable in all four SDKs, so an older server that omits it reads as unknown
  rather than `false`. The server rule was widened after the field first shipped
  (version 2 also counts confirmed creator-handle releases) and flipped existing
  videos without feed events, so take a full `/videos/changes` baseline when
  adopting the field. No other schema or operation changed.

## [0.20.1] - 2026-10-13

### Fixed

- **TypeScript authentication with custom ports.** Newer Kiota dependency
  resolutions validate hostnames without ports, while older ones validate the
  complete host. Bind both representations so fresh installations retain API-key
  authentication on supported loopback/staging URLs. Cross-origin redirects remain
  refused. All SDK versions stay aligned; API and generated models are unchanged.

## [0.20.0] - 2026-10-13

### Added

- **Release metadata resolution.** All four SDKs expose `POST /releases/resolve`
  for read-only batches of 1–200 release titles and optional origin-bound source
  identities, byte sizes, UTC posting dates and category hints. Ordered results
  distinguish confirmed single videos from candidates, ambiguous/conflicting
  evidence, misses, invalid fields, unsupported packs and temporary deferrals.
- **Automatic selection and rechecks.** Confirmed results include Site/Actor IDs,
  credit completeness, nullable dates, opaque equality versions and recommended
  recheck times. Eligibility establishes identity only; ownership, quality,
  rights and availability remain client decisions. No release guess confirms a
  file hash or writes catalogue/user data.
- **Typed refusal bodies.** The new operation maps 400/413/415/500 problems and
  401/403/429/503 gate problems, with retry/quota metadata preserved by the
  existing wrappers. Existing operations and file-identification confidences are
  unchanged. See [Release resolution](docs/release-resolution.md).

### Fixed

- **Go JSON POST compatibility.** The wrapper now disables Kiota's automatic gzip
  request compression, matching the plain JSON the API and other three SDKs use.
  Redirect protection, retries and caller-owned transports are unchanged.

## [0.18.0] - 2026-10-11

### Added

- **Retained actor identities.** Actor reads resolve retained merge IDs to the
  active canonical actor with HTTP 200 and no redirect. Batch reads still
  return an array, with each canonical actor once and nullable `requestedIds`
  identifying the supplied IDs that resolved to it. Unknown IDs, ordinary
  deletions and deleted targets retain their existing 404/omission behavior.
  Favorite add/remove operations also resolve retained IDs to the active actor.
- **Actor merge feed metadata.** Actor and favorite-actor change payloads gain
  optional nullable `mergedIntoActorId`. Source tombstones keep their old ID;
  target updates can arrive before or after them, on different pages. A merge
  mapping alone does not imply an active favorite. Existing operation IDs,
  required fields and feed cursors are unchanged. See
  [Catalogue synchronization](docs/catalog-sync.md#actor-merges).

## [0.17.0] - 2026-10-10

### Added

- **Creator platforms and confirmed account relationships.** All four SDKs
  now expose `GET /platforms`, `GET /actors/{id}/accounts` and
  `GET /sites/{id}/owners`. Publishing platforms have stable UUIDs, keys and
  titles and are separate from studio-group Networks. Account/owner reads
  return up to 200 confirmed catalogue relationships in deterministic order;
  guest credits do not imply ownership, and private source identities and
  evidence are excluded.
- **Platform metadata throughout the catalogue.** Site and Video payloads,
  including nested sites, favorite/ignored sites and current-state change
  feeds, gain nullable `platformId`, `platformKey`, `platformTitle` and
  `accountHandle`. Classic sites carry null platform metadata. Platform and
  owner changes advance the affected Site, Actor and Video feeds so consumers
  can update existing IDs with their current cursors.
- **Platform filters for Sites and Videos.** `GET /sites` and `GET /videos`
  accept `PlatformId` or `ClassicOnly=true`; combining them returns the
  existing validation problem response. Existing routes, operation IDs,
  response status declarations and change-feed cursor shapes are preserved.

### Known limitations

- **Go filtered Video requests require a raw URL.** The existing Kiota
  timestamp-query bug also visits unset `CreatedAfter` and `CreatedBefore`
  fields, so a typed Video query configuration panics even when only a
  platform filter is set. Use `Videos().WithUrl(url).Get(ctx, nil)` with
  `net/url`-encoded filters. The [Go README](go/README.md#platform-filters)
  includes a compiled example and a regression test covers both filters
  through the authenticated wrapper.

## [0.16.1] - 2026-10-07

A regeneration that changes no type, field, method or status code. The API's
change feeds behave differently, and the doc comments in all four languages now
say how.

### Documented

- **Every change feed reads two minutes behind the server clock.** A page only
  contains rows whose `updatedAtUtc` is at least two minutes old, and
  `serverTimeUtc` is the server clock minus that delay, never older than a row
  on the page. The server stamps a row before it commits it, so a feed reading
  up to the present could hand out a cursor beyond a row that was not visible
  yet, and that row was never returned. Changes now reach a consumer up to two
  minutes later; persisting `serverTimeUtc` as the next `since` after an empty
  page stays correct. A stored cursor newer than the bound gets empty pages
  until the bound passes it. This applies to all ten `/…/changes` feeds; see
  [Catalogue synchronization](docs/catalog-sync.md).

- **`GET /video-user-images/changes` no longer exposes hidden images.** An image
  that is deleted, or hidden, denied or removed in moderation, is reported with
  `eventType: "deleted"`, an empty `url` and a null `vttUrl`; a restored image
  reappears as `updated` with its URLs. `url` remains a non-nullable string, so
  the generated types are unchanged; treat `""` as "no image".

## [0.16.0] - 2026-10-01

### Added

- **Video and Site catalogue change feeds.** `GET /videos/changes`
  (`GetVideoChanges`) and `GET /sites/changes` (`GetSiteChanges`) expose current
  catalogue content and minimal deletion tombstones in all four SDKs. Video
  items include the current detail payload and `mergedIntoId` for merge
  deletions; Site items include current network and link content. Both feeds
  support a full baseline with `Since=0001-01-01T00:00:00Z`, accept `SinceId`
  and `PageSize` (1–1000), and return `hasMore`, `serverTimeUtc` and a nullable
  `nextCursor`. Tombstones are retained indefinitely, with a guaranteed minimum
  of 90 days. See [Catalogue synchronization](docs/catalog-sync.md) for paging
  and deletion handling.

### Known limitations

- **Go timestamp query configurations require a raw URL.** The pinned Kiota
  runtime panics when serializing a typed `Since`. Call the generated change
  builder's `WithUrl` method with a query encoded using `net/url`, then
  `Get(ctx, nil)`. This retains typed responses, authentication and redirect
  protection. The [Go README](go/README.md#catalogue-change-feeds) gives a
  baseline example; a regression test covers baselines and resumed UUID cursors
  with fractional seconds. Go remains supported from version 1.23.

## [0.15.0] - 2026-09-26

### Added

- **Sites can now be ignored.** The new `IgnoredSites` resource keeps a
  per-user ignore list: `ListIgnoredSites` (`GET /ignored-sites`, paged and
  sortable by `ignoredAtUtc` or `title`), `GetIgnoredSiteChanges`
  (`GET /ignored-sites/changes`, a cursor feed shaped like the other change
  feeds), `IgnoreSite` (`POST /ignored-sites/{siteId}`) and `UnignoreSite`
  (`DELETE /ignored-sites/{siteId}`, idempotent). Ignoring a site also removes
  it from the user's favorite sites and removes every wanted-list entry for its
  videos, fulfilled ones included; `IgnoreSiteResponse` reports what went
  (`favoriteRemoved`, `wantedRemovedCount`). Unignoring restores none of it.

- **Favorite and wanted-list writes can be refused for an ignored site.**
  `AddFavoriteSite` now declares a `409` with the new `SiteIgnoredProblemDetails`
  (`code: "site_ignored"`). `AddWantedVideo` can return the same `409`, but its
  declared schema stays `WantedVideoLimitProblemDetails`, so branch on `code` to
  tell `site_ignored` from `wanted_video_limit_exceeded`.

- **`AddWantedVideosBatchResponse` gains a required `ignoredSite` count.** Videos
  of an ignored site are skipped by the batch endpoint rather than failing it,
  and are counted there.

### Fixed

- **Python: `ResponseStatusOption` and `RateLimitOption` stay empty with
  kiota-http 1.14.** That release moved a request's options from
  `request.options` into `request.extensions`, so the SDK's middleware no longer
  found them and `status_code`, `hour` and `month` were left `None`. It now reads
  both places, and works with every kiota-http the package accepts.

## [0.14.0] - 2026-09-04

### Added

- **A file can now be identified by its MD5.** `IdentifyVideoFileDto` gains a
  nullable `md5`, and `IdentifyMatchKind` gains `Md5` (5) to report it as the
  rung that matched. MD5 is the *first* rung of the identification ladder, ahead
  of `osHash`, so a file the catalogue knows by content hash is now resolved
  before any of the weaker rungs are tried. Sending one is optional and nothing
  else changes: a request without `md5` walks exactly the ladder it walked
  before. Unlike `osHash` and `pHash` it needs no specification of its own —
  it is MD5 over the whole file, 32 hexadecimal characters.

- **Videos now carry a description and a StashDB scene id.** `VideoDetailDto`
  and `VideoSummaryDto` both gain a nullable `description` and a nullable
  `stashdbSceneId`, typed as a UUID in all four languages. The scene id is an
  external identity and nothing more: prdb neither exposes what made the match
  nor proxies StashDB, so a client that wants the scene behind the id resolves
  it with its own StashDB credentials.

- **Sites now carry additional links.** `SiteSummaryDto` gains a required
  `links` array of the new `SiteLinkDto`, each an absolute `url` with an
  optional human-readable `label`. It sits alongside the existing `url` rather
  than replacing it, and it is a list the catalogue curates — where a link came
  from is deliberately not part of the contract.

## [0.13.0] - 2026-08-30

### Added

- **A loopback base URL may now use plain `http`.** The authenticated
  constructors accept `http://localhost`, `http://127.0.0.1` and
  `http://[::1]` alongside any `https` URL. A request to one of those never
  leaves the machine, so there is no wire the API key could be observed on —
  the same exemption browsers make when they treat `localhost` as a secure
  context. Testing a client against a local stand-in for the API therefore no
  longer needs a TLS certificate for a server that only ever answers itself.
  Every other host still requires `https`, and the exemption is those three
  names literally: not the rest of `127.0.0.0/8`, and not a name that merely
  resolves to one of them.

## [0.12.0] - 2026-08-28

### Added

- **Adding wanted videos beyond the account limit is now a typed error.**
  `AddWantedVideo` and `AddWantedVideosBatch` declare an HTTP 409 response
  mapped to the new `WantedVideoLimitProblemDetails`, so the capacity conflict
  arrives as a typed error rather than an untyped failure. Besides the usual
  problem-details members it always carries `code`, `used`, `limit` and
  `remaining`, which is enough to tell the caller how much room is left. The
  batch operation is rejected in full and adds nothing when it would exceed the
  limit.

## [0.11.0] - 2026-08-23

### Added

- **The technical profile submitted for a file is now returned by the API.**
  `VideoFilehashDto` and `VideoFilehashChangeFilehashDto` gain the same nine
  independently nullable fields accepted by `SubmitVideoFilehashItem`:
  `durationMs`, `containerFormat`, `bitRate`, `videoCodec`, `width`, `height`,
  `frameRate`, `audioCodec` and `audioChannels`. They are available through all
  filehash reads and the change feed. `frameRate` remains the exact rational
  reported by the probe, and width and height remain in stored orientation.

- **Videos now carry an aggregated duration and quality overview.**
  `VideoSummaryDto` gains nullable `durationMs`, `durationSpreadMs` and
  `durationFileCount`; `VideoDetailDto` gains those fields plus the required
  `qualityOverview`. The duration is a median across known files, accompanied
  by its median absolute deviation and contributing file count. The overview's
  always-present `resolutions` and `videoCodecs` lists count known files by
  stored dimensions and codec and may be empty.

## [0.10.0] - 2026-08-23

### Added

- **`SubmitVideoFilehashItem` can carry an optional technical profile.** The
  nine new fields are `durationMs`, `containerFormat`, `bitRate`, `videoCodec`,
  `width`, `height`, `frameRate`, `audioCodec` and `audioChannels`. Each may be
  omitted independently when it was not measured; non-positive numeric values
  are not substitutes for missing measurements. `frameRate` remains the exact
  rational reported by the probe, such as `24000/1001`, rather than a rounded
  number, and stored width and height are not reordered for portrait video.

  These fields are additive and do not change any existing operation or
  property. The API stores them for future duration and quality aggregation but
  does not read them back yet. Container tag data such as `encoder`, `comment`
  and `title` is deliberately not accepted.

## [0.9.0] - 2026-08-20

### Added

- **`SubmitVideoFilehashItem.releaseName`** — an optional scene release name,
  limited to 2000 characters. It is distinct from the optional file name and
  may be omitted independently.

### Removed

- **BREAKING — the public indexer surface.** Nine operations under
  `IndexerFilehashes` and `DownloadedFromIndexers`, their two request-builder
  groups, their request and response models, and the `IndexerSlug` enum are no
  longer generated because the API no longer publishes them. This makes the
  next C# package release breaking. The change-feed count drops from eight to
  seven.

  Submit hash-to-video assignments through
  `POST /videos/filehash-submissions`, then read the aggregated set through
  `GET /videos/filehashes/latest` or follow
  `GET /videos/filehashes/changes`. No indexer is named in this path.
  The only known consumer of the removed operations must migrate to that path.

### Changed

- **Filehash submissions now document their aggregation behaviour and client
  controls.** Every non-conflicted submission can contribute to the aggregated
  hash set, with `UserConfirmed` and `ClientDetected` weighted alike. A
  `UserConfirmed` submission must be opt-in and off by default;
  `ClientDetected` may be on by default but must be switchable off.

## [0.8.0] - 2026-08-19

### Added

- **`GET /videos/images/changes`** — a delta feed for the images a site supplies
  for a video, the eighth of them. Images are attached days after the video row
  itself, and the video row is not touched when it happens, so a consumer paging
  `/videos` by `createdAtUtc` meets each video exactly once — while it still has
  no images — and had no way to find them afterwards. This feed closes that gap.

  ```python
  page = await client.videos.images.changes.get()
  ```

  The builder follows the route, as everywhere else here, so it sits on `videos`
  next to `filehashes`: `client.Videos.Images.Changes` in C#,
  `client.Videos().Images().Changes()` in Go. It is **not**
  `/video-user-images/changes`, which carries user submissions with their
  moderation state — different table, different lifecycle, different builder.
  Query parameters are the usual `since`, `sinceId` and `pageSize`, plus
  `videoId` and `siteId` to narrow the feed to one video or one site. Each item
  carries the image's `id`, `videoId`, `url`, `createdAtUtc` and `updatedAtUtc`;
  `url` is nullable and, when present, a complete URL ready to request as-is.

  The cursor is shaped like the other seven feeds', so an existing generic
  paging loop drives this one unchanged.

- New models `GetVideoImageChangesResponse`, `VideoImageChangeDto`,
  `VideoImageChangeImageDto` and `VideoImageChangesCursorDto`. No existing
  model, operation or status code changed.

### Known limitations

- **This feed's `eventType` is only ever `created` or `updated`.** Video image
  rows are hard deleted rather than soft deleted, so a removed image stops being
  returned instead of arriving as a `deleted` tombstone the way removals do on
  the other seven feeds. An exhaustive switch over event types will never reach
  its third branch here, and a consumer that has to notice removals must
  reconcile against the images it already holds. `eventType` is a plain string
  in all four SDKs, as on every feed, so nothing in the generated code says so.

## [0.7.0] - 2026-08-19

### Added

- **Image URLs now use names that describe the values they carry.**
  `VideoDetailImageDto` and `VideoDetailActorImageDto` gain `url`; favorite
  actor summaries and changes gain `profileImageUrl`; wanted-video summaries
  and changes gain `imageUrl`. All six properties are nullable complete URLs,
  ready to request without prepending a CDN base.

### Deprecated

- **The six misleading path-named image properties remain as compatibility
  aliases.** `cdnPath`, `profileImageCdnPath`, and `imageCdnPath` carry the same
  values as their replacements and are deprecated for removal in the next
  major API version.

## [0.6.2] - 2026-08-19

### Documented

- **What every API model represents and what nearly every property means.** The
  API now publishes the XML documentation that already accompanied its source
  models, taking the generated SDKs from 15 documented properties to 310. In
  particular, `VideoDetailImageDto.cdnPath` and
  `VideoDetailActorImageDto.cdnPath` are complete absolute URLs ready to request
  as-is, despite their names, and the image collections in a video detail now
  document their stable ordering. This regeneration changes documentation only:
  no field, type, method, operation, or status code changed.

## [0.6.1] - 2026-08-09

A regeneration that changes no type, field, method or status code. Both entries
below are doc comments, in all four languages, so upgrading changes what your
editor tells you and nothing else.

### Documented

- **What an integer enum's values mean, at all 42 use sites instead of 29.** An
  enum reaches the SDK as a plain `int`, so the schema description — `Known
  values: Sabnzbd (0), Nzbget (1), Filesystem (2), Other (3), Ordeno (4).` — is
  the only place a caller learns what `4` stands for. Kiota picks that up
  through a bare `$ref` but not through the `allOf: [$ref]` plus `nullable`
  wrapper a nullable property gets, so 13 properties said `The fulfillmentByApp
  property` and nothing else. `FulfillmentApp` gained `Ordeno = 4` in 0.5.0 and
  not one of its five use sites mentioned it. `BirthdayType`, `VideoQuality`,
  `FulfillmentApp` and `IdentifyMatchKind` are the enums affected.

- **That a `pHash` is only comparable if it was computed the one right way**, on
  the five endpoints that accept one and the two `filenames` routes underneath
  them. A value from any other procedure is not wrong in a way the value itself
  reveals: `POST /videos/identify` skips that rung silently, the two lookups
  match nothing, and the submission paths store it where it can never be
  matched. The procedure is specified in
  [`docs/video-hashing.md`](docs/video-hashing.md), and `Prdb.Hashing`
  implements it for .NET.

## [0.6.0] - 2026-08-09

Two things the 0.5.0 regeneration surfaced but could not fix, because neither
lives in generated code. Both are about the API telling you something the typed
layer was dropping on the floor.

### Added

- **A typed call can now report the rate limit it was counted against.** Every
  metered response carries the six `X-RateLimit-*` headers, so a client can pace
  itself off the answers it is already getting rather than spending a request on
  `GET /rate-limit` to ask. `RateLimitOption` (C#, Python, TypeScript) and
  `prdb.NewRateLimitOption()` (Go) follow `ResponseStatusOption`: the call
  returns its model as usual, and the reading is on the option afterwards.

  ```python
  limits = RateLimitOption()

  sites = await client.sites.get(
      request_configuration=RequestConfiguration(options=[limits])
  )

  if limits.hour and limits.hour.remaining < 50:
      ...  # slow down; limits.hour.reset_in_seconds until a slot frees up
  ```

  `hour` and `month` are each a window of `limit`, `remaining` and
  `reset_in_seconds`, or absent. Absent is an answer rather than a gap: `401`,
  `403`, `503` and `GET /rate-limit` itself are not metered and carry no
  headers, and a `429` carries only the window that refused the request, so
  exactly one of the two being set is normal. A refused call records too. A
  malformed header reports "no reading" rather than failing a call that
  otherwise succeeded.

  **Go callers who supply their own `*http.Client` should prefer this over
  Kiota's `HeadersInspectionOptions`**, which reads nothing at all on that path
  — silently. Kiota's is a middleware, and middleware lives in the `Transport`
  that a supplied client owns; this option is a `RoundTripper` on the client the
  SDK sends through, so it works either way. Measured, not assumed.

### Fixed

- **C#: a `304 Not Modified` no longer arrives as an exception.** `GET /sites`
  answers `304` when you send back the `ETag` it gave you — the request working,
  not failing. Python, TypeScript and Go all return null from that call, but the
  C# request adapter treats any unmapped non-2xx status as a failure and raised
  `ApiException`, so conditional requests were the one thing in this SDK that
  needed a `try`/`catch` around the *successful* path. C# now returns null like
  the other three:

  ```csharp
  var status = new ResponseStatusOption();

  var sites = await client.Sites.GetAsync(config =>
  {
      config.Headers.Add("If-None-Match", etag);
      config.Options.Add(status);
  });

  if (status.StatusCode == HttpStatusCode.NotModified) { /* keep your copy */ }
  ```

  Kiota generates no handling for a declared 3xx in any of the four languages,
  so what each SDK did with a `304` was its adapter's fallback rather than
  anything generated. That is now pinned by a test in all four, so a generator
  upgrade that moved any of them has to fail the build rather than the caller.

  This is the one place the SDK reshapes a response: C# presents the `304` to
  the adapter as a `204`, after the real status has been recorded and with the
  headers left intact. `ResponseStatusOption` still reports `304`, and remains
  how you tell "not modified" from "no rows" — null alone cannot. The
  substitution is visible only to Kiota's `NativeResponseHandler`, which sits
  above it.

### Documented

- **Conditional requests, in all four READMEs**, including how to read the
  `ETag` in the first place — and the API-side wrinkle that a request served
  from the shared read-only cache comes back `200` with a body even when your
  validator still matches, because that cache does not vary by `If-None-Match`.
- **How to read response headers, in the three READMEs that did not say.** Kiota
  ships a headers-inspection option and every wrapper here already installs it,
  so response headers have been reachable *alongside* the typed model all along —
  the C# README was alone in mentioning it.

  This corrects 0.5.0's release notes, which claimed the opposite: that reaching
  response headers cost you the deserialised model. It does not, on the `200` or
  on the `304`. Only the C# `304` throw was real, and it is fixed above.

## [0.5.0] - 2026-08-08

Three new endpoints from one API change. Everything here is additive: no
existing call site changes, and nothing was renamed, retyped or removed.

### Added

- **`POST /videos/identify`** — hand the API a batch of video files and let it
  match them against the catalogue server-side. Matching a file name to a site
  happens here and nowhere else; sites carry no alias names a client could match
  against itself. Each result reports how it was matched (`matchKind`: os hash,
  perceptual hash, file name, release name, or site) and how sure the API is
  (`confidence`, from none through exact, plus ambiguous). Ask for
  `includeVideoDetails` and the full `VideoDetailDto` comes back with the match
  instead of just an id.

  ```python
  result = await client.videos.identify.post(request)
  ```

- **`POST /wanted-videos/fulfillments`** — mark wanted videos as fulfilled in
  one request instead of one call each. Each item reports its own outcome
  (`Updated`, `Unchanged`, `NotWanted`, `NotFound`), so a partial success is
  readable rather than an all-or-nothing failure.

  ```python
  result = await client.wanted_videos.fulfillments.post(request)
  ```

- **`POST /videos/filehash-submissions`** — submit hash-to-video assignments
  from a client. Submissions are stored apart from the aggregated hash set and
  change no read result, so this is a write-only path: it is deliberately not
  the inverse of `GET /videos/{id}/filehashes`. Each item says whether it was
  `Recorded`, `Updated`, `Conflicted`, or whether the video was not found, and
  carries the source of the assignment (`UserConfirmed` or `ClientDetected`).

  ```python
  result = await client.videos.filehash_submissions.post(request)
  ```

  It sits next to `filehashes` on the `videos` builder — `filehashes` reads the
  aggregated set, `filehashSubmissions` writes a submission. Naming follows the
  route, as everywhere else in these SDKs.

- **`SiteSummaryDto` now carries `createdAtUtc` and `updatedAtUtc`**, so a
  cached copy of the site list can be reconciled without refetching each site.

### Changed

- **`GET /sites` accepts `pageSize` up to 1000**, up from 100. The whole site
  list fits in one request at that size.
- **`FulfillmentApp` gained a fifth member, `Ordeno` (`4`).** The four existing
  members keep their numbers. Note that the API document spells its integer
  enums as a bare list of numbers with the member names in the description, so
  none of them are generated as named types in any of the four SDKs —
  `fulfillmentByApp` is an `int`, and `4` is now a value it can carry.

### Known limitations

- **`GET /sites` answers `304 Not Modified` when you send back the `ETag` it
  gave you, and the four SDKs surface that differently.** Python and TypeScript
  return `None`/`undefined` from the typed call, with `ResponseStatusOption`
  reporting `304`. **C# throws `ApiException`** instead — Kiota generates no
  handling for a 3xx response, and its C# adapter treats anything outside 2xx
  with no registered error factory as a failure. So in C# the conditional
  request works, but only through a `try`/`catch`. Tracked separately.

  Reading the `ETag` off the `200` in the first place needs Kiota's native
  response handler, which returns the raw response *instead of* the deserialised
  model, in every language. A typed way to reach response headers is separate
  work and is tracked with the rate-limit headers below.

- **The API now returns six rate-limit headers**
  (`X-RateLimit-{Limit,Remaining,Reset}-{Hour,Month}`) on every metered
  response. `Reset` is a number of seconds until a slot frees up, not a
  timestamp. They pass through untouched but have no typed representation in any
  SDK yet.

## [0.4.0] - 2026-08-08

Shaped by an integrator's third adoption review, which ran against 0.3.0.
Neither finding blocked the migration; one of them cost a workaround.

### Added

- **A typed call can now report which status the API answered with.** `POST
  /downloaded-from-indexers` answers `201` when it created the entry and `200`
  when an equivalent one already existed, and that distinction is behaviour, not
  logging — the 200 path means adopting what the API already has. A generated
  method returns the deserialised body alone, and Kiota's `NativeResponseHandler`
  surfaces the raw response only by suppressing deserialisation, so the typed
  model and the status were mutually exclusive: reading the status meant keeping
  that one call on a raw HTTP client, outside the SDK's typed layer. Pass a
  per-request option instead and get both:

  ```csharp
  var status = new ResponseStatusOption();
  var entry = await client.DownloadedFromIndexers.PostAsync(
      body, config => config.Options.Add(status));

  if (status.StatusCode == HttpStatusCode.OK) { /* it already existed */ }
  ```

  `ResponseStatusOption` (C#, Python, TypeScript) and
  `prdb.NewResponseStatusOption()` (Go). The status recorded is the one the
  result was built from — after a followed redirect and after the last retry,
  the SDK's own or an application's inside the pipeline — and a call that fails
  records too, so a `403`'s `ProblemDetails` arrives with its status alongside.

### Changed

- **C#: how to upload an image, and that `MultipartBody.RequestAdapter` is not
  yours to set.** `POST /video-user-images` takes a `MultipartBody` whose public
  `RequestAdapter` property is documented as needed for serialisation — and a
  consumer cannot obtain one, because the adapter behind `PrdbClient` is
  `protected` on `BaseRequestBuilder`. The endpoint therefore reads as
  uncallable from outside the SDK, which it is not: the request adapter fills the
  property in while sending. The C# README now shows the call, and a test pins
  the behaviour down so a Kiota upgrade that changed it would fail the build
  rather than the caller.
- **TypeScript: the README said Node 20 where `package.json` has required 22
  since 0.2.0.**

## [0.3.1] - 2026-08-08

A Python fix. The other three packages are identical to 0.3.0 apart from their
version number, because the four are released together.

### Fixed

- **Python: a caller-supplied `httpx.AsyncClient` is no longer modified.** The
  SDK installed its middleware the way Kiota does — by replacing the client's
  transport in place — which reconfigured an object the application goes on
  using. Every unrelated request through that client then ran prdb's
  middleware, including the cross-origin redirect rule, so a redirect that had
  nothing to do with prdb was refused with a `CrossOriginRedirectError`. Each
  call wrapped the transport again, so a client shared across several SDK
  clients accumulated one pipeline per client built from it. The middleware now
  goes onto a shallow copy: it keeps the caller's timeouts, headers, auth and
  event hooks, and shares their transport, so their connection pool, TLS
  settings and proxies are still the ones used — but their client object is
  left exactly as it was. This is the same stance the C# wrapper took in 0.3.0,
  from the other end: neither SDK reconfigures what the caller owns.

## [0.3.0] - 2026-08-08

Shaped by an integrator's second adoption review, which ran against the
published 0.2.0 package. Both findings are C#, and both were blockers: between
them they ruled out every way of pointing the SDK at an application's own
connection pool.

### Added

- **C#: `AddPrdbClient` can read its settings on every resolution.** The
  existing overload captures the options at registration, which freezes the API
  key and base URL for the lifetime of the process — so an application that
  keeps its prdb credentials in a database, and lets a user edit them, kept
  sending the old key until it was restarted. The new overload also receives the
  `IServiceProvider` and runs per resolution:

  ```csharp
  services.AddPrdbClient((serviceProvider, options) =>
  {
      options.ApiKey = serviceProvider.GetRequiredService<ISettingsSnapshot>().PrdbApiKey;
  });
  ```

  The client is transient, so each injected client gets the current values. The
  registration-time overload is unchanged and remains the right default: it
  validates while the application is still starting, which the dynamic one
  cannot.

### Changed

- **BREAKING — C#: a `transport` that follows redirects is now refused, not
  corrected.** 0.2.0 closed the redirect leak by turning `AllowAutoRedirect`
  off on the supplied handler. That write is not the SDK's to make: a
  `SocketsHttpHandler` rejects every property write once it has served a
  request, and a handler from `IHttpMessageHandlerFactory` is pooled for the
  whole handler lifetime — so the first client built from a pooled handler
  worked and every later one threw `InvalidOperationException`, and even the
  first one reconfigured a transport shared with the rest of the process. The
  SDK now reads the property instead, and throws an `ArgumentException` naming
  it when the transport would follow redirects. Pass a handler with
  `AllowAutoRedirect = false`, or `KiotaClientFactory.GetDefaultHttpMessageHandler()`;
  `AddPrdbClient` already installs one and is unaffected.
- **C#: the README now documents that retrying costs you the error body.** Once
  Kiota's .NET retry handler has spent its attempts it throws an
  `AggregateException` of bare `ApiException`s rather than passing the last
  response on, so the error mapping never runs and the `ProblemDetails` that
  0.2.0 added is lost — in precisely the cases it was added for, a refusal the
  API repeats. Disabling the SDK's retry keeps the typed error. Behaviour is
  unchanged; only the documentation is new. The Python, TypeScript and Go
  handlers return the last response and are not affected.

## [0.2.0] - 2026-08-08

The first release with a breaking change, and the first shaped by someone
integrating the SDK rather than by us: an integrator's adoption review
produced both the contract changes below and the retry control. Reading actor
changes needs a code change; nothing else does.

### Changed

- **BREAKING — the actor change feed now matches the other six.** `GET
  /actors/changes` was the odd one out on three axes at once, which forced a
  generic change-feed reader to special-case actors forever. The query
  parameter `sinceUtc` is now `since`; the flat `nextCursorUtc` and
  `nextCursorId` are one nested `nextCursor` object, like every other feed; and
  the discriminator on a change is `eventType`, not `changeType`. Code that
  reads actor changes has to be updated. Everything else is unaffected
  (prdb#24).

### Added

- **403, 429 and 503 now deserialise into `ProblemDetails`.** The API returns
  all three on any authenticated endpoint — no API plan, quota spent, and rate
  limit enforcement unavailable respectively — but declared none of them, so
  the generated error mapping could not parse the body and a caller got a bare
  transport exception with a status code and nothing else. All three are now
  declared on all 48 authenticated operations, so the `detail` explaining *why*
  the request was refused reaches the caller. `429` also documents its
  `Retry-After` header (prdb#23).
- **Every change feed response carries `serverTimeUtc`.** An empty page used to
  leave a caller with no cursor to persist, so incremental syncs either
  re-read from the same point forever or invented a timestamp from the client
  clock or the HTTP `Date` header. `serverTimeUtc` is the server's own clock
  read when the page was produced, and is safe to store as the next `since`
  (prdb#25).

- **Retrying is now configurable, and can be turned off.** All four SDKs install
  Kiota's retry handler, which retries `429`, `503` and `504` honouring
  `Retry-After`. An application that already retries prdb calls had no way to
  opt out, so the two policies multiplied: one logical call became up to *n×m*
  requests against an API that rate limits, and an outer circuit breaker never
  saw a stable failure to open on. Pass `PrdbRetryOptions.Disabled` (C#),
  `RetryOptions.disabled()` (Python), `RETRY_DISABLED` (TypeScript) or
  `prdb.RetryDisabled()` (Go), or supply your own attempt count and delay.
  In Go, `Retry` and `HTTPClient` are mutually exclusive and setting both is an
  error, because Kiota's middleware lives in the `Transport` a supplied client
  owns.
- **C#: `services.AddPrdbClient(...)`**, which wires the client through
  `IHttpClientFactory` so handler lifetime and connection pooling are managed
  the way the rest of an ASP.NET application expects. It returns the
  `IHttpClientBuilder`, so an application can attach its own resilience
  handler — that runs inside the SDK's middleware, seeing the individual HTTP
  attempts. Configuration is validated at registration, so a bad base URL stops
  startup rather than the first request.
- **C#: a `timeout` parameter on `Create` and `CreateAnonymous`.** The request
  deadline lives on the `HttpClient` the factory builds, which is deliberately
  never exposed, so it could not be reached through `transport` at all — the
  README claimed otherwise. It now has its own parameter, defaulting to the
  same 100 seconds as before.

### Fixed

- **C#: a caller-supplied `transport` could follow a cross-origin redirect
  before the SDK refused it, leaking the API key.** Kiota's own transport
  disables redirect following, but a plain `SocketsHttpHandler` or
  `HttpClientHandler` does not, and neither does the handler chain from
  `IHttpMessageHandlerFactory`. Such a transport followed the redirect itself,
  so the SDK's rule never ran and `X-Api-Key` reached the other origin.
  Redirect following is now turned off on a supplied transport, and the DI
  registration installs a primary handler that does not redirect.
- **Go: a caller-supplied `*http.Client` with its own `CheckRedirect` could
  follow a cross-origin redirect, leaking the API key.** The wrapper installed
  its rule only when `CheckRedirect` was unset. It is now always installed and
  runs first; a caller's policy still runs afterwards and can refuse more, but
  cannot re-enable a redirect off the API host.
- **C#: the SDK no longer lets its `HttpClient` own a caller-supplied
  transport.** Disposing the client would have disposed the transport with it,
  which matters because a handler from `IHttpMessageHandlerFactory` is pooled
  and shared across the process. Backed by a test.

### Changed

- **TypeScript: the minimum supported Node version is now 22.** Node 20 reached
  end of life in April 2026, and continuing to advertise support for a release
  line that no longer receives security fixes would be misleading. Nothing in
  the SDK requires 22; installing on 20 warns rather than fails, and the code
  still runs. Consider it a statement about what is tested and supported.

## [0.1.1] - 2026-08-07

No functional change. The four packages are identical to 0.1.0 apart from
their version number.

Released to exercise the automated publishing path end to end. The npm package
in 0.1.0 was published by hand, because npm will only accept a trusted
publisher for a package that already exists, so the workflow's npm job had
never actually run.

First release.

### Added

- Python, TypeScript, Go and C# clients for the prdb Public API, covering all
  49 operations. Generated with Kiota 1.34.1 from
  <https://apidocs.prdb.net/openapi/openapi.json>.
- An API-key constructor per language (`create_client`, `createClient`,
  `NewClient`, `PrdbClientFactory.Create`), sending the key in the `X-Api-Key`
  header.
- An anonymous constructor per language, because `GET /health` is the only
  endpoint reachable without a key.
- A redirect that leaves the API's origin is refused rather than followed, so
  the key cannot travel off-site. The HTTP stacks strip only `Authorization`
  across origins, and `X-Api-Key` is a custom header, so each wrapper enforces
  this itself.
- The authenticated constructors require an `https` base URL, so the key is
  never sent in cleartext. The anonymous ones still accept `http`.
