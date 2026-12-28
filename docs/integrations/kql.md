---
category: documentation
title: Defender XDR advanced hunting feed
---

# Defender XDR advanced hunting feed

AppBrief publishes three reviewed CSV feeds and matching Defender XDR KQL downloads. The queries use Microsoft's [`externaldata` operator](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-best-practices#ingest-data-from-external-sources) to read the current public feed when a hunt runs. They do not create a persistent Defender table or upload endpoint telemetry to AppBrief. Microsoft documents CSV parsing with `ignoreFirstRecord=true` and a [100 MB reference-data limit](https://learn.microsoft.com/en-us/kusto/query/externaldata-operator#supported-properties); the AppBrief feeds are intended to stay small.

| Hunt | Feed | Query |
| --- | --- | --- |
| Process and path leads | [`processes.csv`](https://midnightcomms.github.io/app-brief/feeds/processes.csv) | [`process_lookup.kql`](https://midnightcomms.github.io/app-brief/feeds/defender/process_lookup.kql) |
| Exact-host network leads | [`domains.csv`](https://midnightcomms.github.io/app-brief/feeds/domains.csv) | [`domain_lookup.kql`](https://midnightcomms.github.io/app-brief/feeds/defender/domain_lookup.kql) |
| Observed signer and process leads | [`signers.csv`](https://midnightcomms.github.io/app-brief/feeds/signers.csv) | [`signer_lookup.kql`](https://midnightcomms.github.io/app-brief/feeds/defender/signer_lookup.kql) |

Download a query, open **Hunting → Advanced hunting** in Microsoft Defender, paste it into a new query tab, and set the search window for your investigation. Each query defaults to seven days. The referenced CSV URL is public and contains no credential. If your tenant restricts external reference fetches, host an unchanged copy of the reviewed CSV at an approved HTTPS location and replace only the URL literal; Microsoft recommends keeping credentials out of query text.

The process hunt joins lowercased feed process names to `DeviceProcessEvents.FileName` and applies the feed's path or command-line guard when supplied. `image_path_glob` rows use only the fixed prefix before the first `*`; results are labeled **partial glob: fixed-prefix lead**. `none` rows are **name-only leads**. Use the individual application's downloadable KQL for its complete product-specific guard before creating an alert or making a policy decision. The result's `candidate_platform` describes the researched application build; it does not assert the observed device's OS.

The network hunt normalizes `DeviceNetworkEvents.RemoteUrl` to a host and joins exact hostnames. A contact can be a browser visit or another application's traffic, so it is not installation proof. The signer hunt joins a created process's `DeviceId` and `SHA1` to the latest matching `DeviceFileCertificateInfo` row from the past 30 days, then matches the observed signer and process name in the reviewed feed. Microsoft's [process table guidance](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-deviceprocessevents-table#retrieve-signature-information-for-created-processes) calls for a hash join because initiating-process signature fields describe a different process. `IsSigned` and `IsTrusted` are returned for analyst review; the query does not assume every matched signature is trusted.

The feeds contain only active, sourced indicators from completed briefs. The CSV `source_url`, `source_party`, `updated_utc`, and `brief_url` fields travel with every result so an analyst can inspect the evidence, version, distribution channel, and caveats. A query result is an application-presence lead. Check the installed package, full image path, current signature, user and business context before drawing a conclusion.

**Source review (2026-12-28 UTC):** [Microsoft Defender XDR external-data example](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-best-practices#ingest-data-from-external-sources), [Kusto `externaldata` CSV properties and limit](https://learn.microsoft.com/en-us/kusto/query/externaldata-operator#supported-properties), [Defender process and certificate join](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-deviceprocessevents-table#retrieve-signature-information-for-created-processes), and [advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables). All are first-party Microsoft documentation. No Defender tenant was available for an execution test; publication parses the queries with Microsoft's Kusto parser and checks the referenced table columns against the live schema.
