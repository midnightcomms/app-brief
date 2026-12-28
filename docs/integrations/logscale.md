---
category: documentation
title: Use AppBrief with CrowdStrike Falcon LogScale
---

# CrowdStrike Falcon LogScale lookup

AppBrief publishes [process indicators](../../feeds/processes.csv), [exact DNS hostnames](../../feeds/domains.csv), [application metadata](../../feeds/applications.csv), [reviewed paths](../../feeds/paths.csv), and two ready to run searches in [`feeds/logscale/`](../../feeds/logscale/). The CSV files are **lookup data**, not Falcon events. Upload them to the LogScale repository or view that contains your parsed Falcon FDR or FLTR events. No AppBrief job connects to your tenant.

## Install the lookup files

1. Download `feeds/processes.csv` and `feeds/domains.csv` from the same AppBrief release. Keep their filenames and column headers unchanged.
2. In LogScale, open the target repository or view, then **Resources → Lookup files**. Upload both CSV files. The repository should also be the one in which you run the searches. Check your local access controls before replacing an existing lookup with the same name.
3. Run [`processes.logscale`](../../feeds/logscale/processes.logscale) or [`domains.logscale`](../../feeds/logscale/domains.logscale) in that repository. Set the query time window in the LogScale UI, then review the linked brief and its per-app `.logscale` detections for each hit.
4. Repeat the CSV upload when you want the lookup to reflect a newly published catalog version. The searches themselves need changing only when the feed schema or Falcon field mapping changes.

This uses CrowdStrike's documented [Lookup files UI](https://library.humio.com/data-analysis/repositories-files-ui.html) and [`match()`](https://library.humio.com/crowdstrike-query-language/functions-match.html) function. The [lookup API](https://library.humio.com/logscale-api/api-lookup.html) also supports repository-scoped CSV uploads if your organization later chooses to automate this tenant-side step; it requires a bearer token and upload permission. AppBrief does not hold or request that token.

## What the searches do

The process search uses `ProcessRollup2` records. It extracts a basename from `ImageFileName` and joins it to `process_name` **and** `event_platform` to `platform_code` in `processes.csv`. `Win`, `Mac`, and `Lin` remain separate. It returns the application slug, category, provenance, review time, guard fields, and brief link alongside the Falcon event. `match(nrows=max)` keeps multiple candidate applications for a shared executable name; LogScale caps the number of rows returned per event. The basename extraction follows CrowdStrike's [`regex()` escaping guidance](https://library.humio.com/crowdstrike-query-language/functions-regex.html).

The DNS search uses `DnsRequest.DomainName` and an exact, case-insensitive join to `domains.csv`. The feed contains only reviewed exact hostnames. Wildcard destinations stay in the individual app brief and its generated DNS template. A DNS event can come from a browser, another application, or a background component, so it does not establish an installed client.

Both searches are presence **leads**. A `guard_kind` other than `none` means the process basename alone is not product-specific. Apply `guard_value` against the event path or command line and use the linked per-app template before attributing the event. A matching basename, hostname, or package family does not establish authorization, usage, or maliciousness. The generated queries show only the first 1,000 rows in `table()`; narrow the time range or add a product filter when investigating high-volume results.

The lookup columns include the exact `source_url`, `source_party`, and `updated_utc` for each reviewed indicator. `brief_url` opens the fuller application record, including OS scope, paths, signer review, and source context. Signer information is not joined to these two Falcon event types because they do not provide a universal signer field. Use your own trusted signing telemetry and the relevant per-app detection when making a signer claim.

If you also upload `applications.csv`, add `| match(file="applications.csv", field=slug, column=slug, strict=false, include=[vendor, website, presence_mode, supported_os, publisher_year, publisher_country, cpe_status, cve_count, signing_status])` after the first `match()` and add the desired fields to `table()`. This enriches a matched slug with catalog context; it does not corroborate the event. `paths.csv` is available for analyst reference. Its values may be directories or patterns, so a plain string join to `ImageFileName` would misrepresent path evidence. Use the path condition in the per-app detection template instead.

## Field and query limits

The searches target the parsed Falcon FDR/FLTR fields used by AppBrief's existing per-app LogScale templates: `#event_simpleName`, `event_platform`, `ImageFileName`, `CommandLine`, `SHA256HashData`, `DomainName`, and `ContextProcessId`. Map these fields if your parser uses different names. LogScale `match()` defaults to exact string matching and supports `ignoreCase=true`; `nrows=max` returns multiple matching lookup rows, subject to its documented maximum of 500 per event. Exact DNS matching does not normalize a terminal dot in a DNS name. Test the queries in your tenant with representative events, especially if your parser changes path or DNS formatting. AppBrief's local linter checks its generated per-app templates but cannot validate a tenant's parser or uploaded lookup state.

CrowdStrike documentation reviewed 2026-12-28 19:14 UTC: [Lookup files](https://library.humio.com/data-analysis/repositories-files-ui.html), [`match()`](https://library.humio.com/crowdstrike-query-language/functions-match.html), [`regex()`](https://library.humio.com/crowdstrike-query-language/functions-regex.html), and [Lookup File API](https://library.humio.com/logscale-api/api-lookup.html). These are first-party CrowdStrike product docs for LogScale syntax and tenant-side upload behavior. They are not evidence for any particular application indicator.
