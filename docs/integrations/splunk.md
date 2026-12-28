---
category: documentation
title: Splunk application presence lookups
---

# Splunk application presence lookups

AppBrief publishes reviewed application indicators as static Splunk CSV lookups. The package provides lookup definitions and SPL examples. Importing it is an operator action in your Splunk environment; the public site does not collect your events or contact your Splunk deployment.

| Lookup | Contents | Use |
| --- | --- | --- |
| [`appbrief_process_names.csv`](https://midnightcomms.github.io/app-brief/feeds/splunk/lookups/appbrief_process_names.csv) | Process name, OS, path or command guard, provenance | Candidate presence leads |
| [`appbrief_guarded_images.csv`](https://midnightcomms.github.io/app-brief/feeds/splunk/lookups/appbrief_guarded_images.csv) | Process plus image path pattern | Guarded endpoint leads |
| [`appbrief_guarded_commands.csv`](https://midnightcomms.github.io/app-brief/feeds/splunk/lookups/appbrief_guarded_commands.csv) | Process plus command-line substring pattern | Guarded endpoint leads |
| [`appbrief_domains.csv`](https://midnightcomms.github.io/app-brief/feeds/splunk/lookups/appbrief_domains.csv) | Reviewed exact or wildcard service domain | Network leads |
| [`appbrief_applications.csv`](https://midnightcomms.github.io/app-brief/feeds/splunk/lookups/appbrief_applications.csv) | Category, vendor, platform, company and CVE summary | Enrich a matched slug |
| [`appbrief_paths.csv`](https://midnightcomms.github.io/app-brief/feeds/splunk/lookups/appbrief_paths.csv) | OS-scoped path inventory and provenance | Analyst context; no path-only presence claim |
| [`appbrief_signers.csv`](https://midnightcomms.github.io/app-brief/feeds/splunk/lookups/appbrief_signers.csv) | Observed signer, process name, OS and guard | Same-image signature leads |

Download the seven CSV files into a Splunk app's `lookups/` directory and [`transforms.conf`](https://midnightcomms.github.io/app-brief/feeds/splunk/default/transforms.conf) into its `default/` directory. For Splunk Cloud, use the equivalent approved app deployment or Splunk Web CSV lookup and definition workflow. Give hunt users read access to the lookup definitions. Replace the files with each AppBrief release to refresh the local lookup; Splunk does not fetch the public CSV automatically. Splunk documents [CSV lookup uploads and definitions](https://help.splunk.com/en/splunk-enterprise/manage-knowledge-objects/knowledge-management-manual/10.6/use-lookups-in-splunk-web/define-a-csv-lookup-in-splunk-web) and the [`transforms.conf` lookup settings](https://help.splunk.com/en/splunk-enterprise/administer/admin-manual/10.6/configuration-file-reference/10.6.0-configuration-file-reference/transforms.conf).

Check the import with `| inputlookup appbrief_applications | stats count AS applications` and `| inputlookup appbrief_process_names | stats count AS process_rows`. The examples use the [`lookup` command](https://help.splunk.com/en/splunk-enterprise/search/spl-search-reference/10.6/search-commands/lookup) and [`inputlookup` command](https://help.splunk.com/en/splunk-enterprise/search/spl-search-reference/10.6/search-commands/inputlookup). Map the placeholder index, sourcetype and field names to your telemetry before running them:

| Example | Purpose |
| --- | --- |
| [`windows_image_presence.spl`](https://midnightcomms.github.io/app-brief/feeds/splunk/examples/windows_image_presence.spl) | Join Windows `FileName` and `FolderPath` to path-guarded rows |
| [`windows_command_presence.spl`](https://midnightcomms.github.io/app-brief/feeds/splunk/examples/windows_command_presence.spl) | Join Windows process name and command line |
| [`windows_process_leads.spl`](https://midnightcomms.github.io/app-brief/feeds/splunk/examples/windows_process_leads.spl) | Find process-name candidates and retain the original guard |
| [`network_domain_leads.spl`](https://midnightcomms.github.io/app-brief/feeds/splunk/examples/network_domain_leads.spl) | Normalize `RemoteUrl` to a hostname and find service contacts |
| [`application_enrichment.spl`](https://midnightcomms.github.io/app-brief/feeds/splunk/examples/application_enrichment.spl) | Enrich a process candidate with catalog metadata |
| [`path_inventory.spl`](https://midnightcomms.github.io/app-brief/feeds/splunk/examples/path_inventory.spl) | List a product's OS-scoped paths and sources |
| [`windows_same_image_signer.spl`](https://midnightcomms.github.io/app-brief/feeds/splunk/examples/windows_same_image_signer.spl) | Match process name, OS and observed signer for the same image |

The endpoint examples use Defender-like field names as placeholders. For macOS or Linux, map your process and path fields and set `appbrief_platform` to `Mac` or `Lin`; the published lookup contains all three OS values. A process-name result is a **name-only lead** unless its recorded guard is separately satisfied. Image-path wildcard lookup matching is approximate: Splunk's `*` can cover more characters than a source catalog glob, and a `?` in a source glob is widened to `*` for triage. Command-line contains rows use `*literal*` lookup patterns. Do not turn these into high-confidence alerts without checking the full path, package, signer and per-app detection.

The signer example requires a `Signer` value attached to the **same executable hash** as the observed process. Map that value from your endpoint or certificate telemetry before running the search; an initiating or parent process signer is the wrong field. The query also checks the process name and OS and returns the original guard for review. A signer string alone does not identify an installed product, and the example does not automatically apply a path or command guard.

One observed process or domain can match more than one catalog row. Each lookup row includes `match_json`; the examples expand that field before extracting the product and source. This preserves the association between a product, its guard and its provenance even for multiple matches. Splunk limits `max_matches` to 1,000 per event in these definitions; exceptionally broad matches should be investigated with the underlying CSV. Network contacts can come from browsers or other applications and do not prove installation. Paths inventory is context for a known slug, not an unconditional detection source.

Every matched row carries its brief URL, exact source URL, first-party or third-party label, and UTC review timestamp. The feed includes only active reviewed indicators. Analysts should open the brief to check version and package scope before interpreting a hit.

**Documentation review (2026-12-28 UTC):** [Splunk Enterprise `lookup`](https://help.splunk.com/en/splunk-enterprise/search/spl-search-reference/10.6/search-commands/lookup), [`inputlookup`](https://help.splunk.com/en/splunk-enterprise/search/spl-search-reference/10.6/search-commands/inputlookup), [CSV lookup definitions](https://help.splunk.com/en/splunk-enterprise/manage-knowledge-objects/knowledge-management-manual/10.6/use-lookups-in-splunk-web/define-a-csv-lookup-in-splunk-web), and [`transforms.conf`](https://help.splunk.com/en/splunk-enterprise/administer/admin-manual/10.6/configuration-file-reference/10.6.0-configuration-file-reference/transforms.conf). All are first-party Splunk documentation. The lookup package is statically validated at build time; no Splunk tenant was available for a live search test.
