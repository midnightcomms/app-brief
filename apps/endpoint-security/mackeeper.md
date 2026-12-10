---
title: MacKeeper
slug: mackeeper
category: endpoint-security
summary: Mac-only security and maintenance application combining antivirus, cleanup, privacy and optional VPN features.
vendor: Clario Tech FZCO
website: https://mackeeper.com/
updated: '2026-12-10'
updated_utc: '2026-12-10T16:25:09Z'
supported_os:
- name: macOS
  scope: MacKeeper 7.8 supports macOS 10.15 and later; no Windows or Linux MacKeeper build.
  source: https://mackeeper.com/
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
windows_process_path_guard: false
recent_research:
- title: MacKeeper 7.8 hands-on review
  url: https://nektony.com/reviews/mackeeper
  published_utc: '2026-09-22'
  scope_note: Independent competing utility review; corroborates Mac 7.8 distribution but is not a security certification.
platform_indicators:
  macOS:
    processes:
    - value: com.mackeeper.MacKeeperPrivilegedHelper
      role: Product-specific privileged helper observed on deployed Macs in 2026; may persist after uninstall.
      source: https://rosettacheck.com/apps/jgydrqz8
      source_party: third-party
      detect: true
    paths:
    - value: /Library/PrivilegedHelperTools/com.mackeeper.MacKeeperPrivilegedHelper
      role: MacKeeper privileged-helper tool path; confirm package receipt and active app.
      source: https://discussions.apple.com/thread/256352193
      source_party: third-party
      detect: true
    - value: /Applications/MacKeeper.app
      role: Publisher-named app bundle; may survive as an orphan.
      source: https://mackeeper.com/
      source_party: first-party
      detect: false
---

# MacKeeper

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=MacKeeper). Historical MacKeeper records do not establish a current version 7.8 CPE or an exhaustive six-month CVE association.


## Application brief

[MacKeeper](https://mackeeper.com/) is a Mac-only application sold by Clario Tech FZCO. It combines on-demand and real-time malware scanning with cleanup, privacy, VPN and account features; the free tier has limited protection. The publisher lists version 7.8 in September 2026 and macOS 10.15 or later. Earlier MacKeeper marketing history has drawn scrutiny, so procurement should assess the current package and practices rather than transferring conclusions from legacy versions.

## Endpoint footprint

The [2026 community component census](https://rosettacheck.com/apps/jgydrqz8) tracks com.mackeeper.MacKeeperPrivilegedHelper as a MacKeeper component, first observed May 2026 and last verified September. A [Mac diagnostic report](https://discussions.apple.com/thread/256352193) locates the executable under /Library/PrivilegedHelperTools/. The helper is a product-specific presence lead, not proof of real-time antivirus operation; it can remain after uninstall, and one report labels a residual helper unsigned. Confirm /Applications/MacKeeper.app, package receipt, helper signature, app version and protection state.

## Operating system support

[MacKeeper’s current product page](https://mackeeper.com/) gives macOS 10.15+ and version 7.8. A similarly named web account or downloaded installer does not imply an installed Mac agent. No Windows or Linux MacKeeper edition was verified.

## Network telemetry

Activation, database updates, leak monitoring and optional VPN can produce outbound events. No stable destination was confirmed as a MacKeeper-only installation indicator. Correlate egress with the app bundle, privileged helper and selected modules; VPN endpoints are not interchangeable with antivirus update hosts.

## Signing certificates

The publisher identifies Clario Tech FZCO as developer. The [community helper inventory](https://rosettacheck.com/apps/jgydrqz8) confirms a current product-specific helper name but not its certificate chain. A separate report marks a residual copy unsigned, so no signer claim is promoted. Verify Developer ID, Team ID, notarization and exact helper hash on the target Mac.

## Company and iconography

[MacKeeper’s about page](https://mackeeper.com/about/) describes the product lineage from 2010 and the later Clario ownership. A [December 2019 Clario launch announcement](https://www.prnewswire.com/news-releases/clario-to-disrupt-digital-security-market-with-fusion-of-personalized-features-and-human-intelligence-300971769.html) describes the newly formed Clario Tech Limited as headquartered in London when it acquired MacKeeper. The [current MacKeeper license terms](https://mackeeper.com/eula/) identify Clario Tech FZCO in Dubai, UAE as the present operator. These are different founding-origin, product and legal-seat facts. Its current icon is a blue shield with a check mark.

## Analyst notes

The privileged helper can execute with elevated rights and may outlive the GUI. Check launchd state and whether the MacKeeper app and an active paid plan still exist before classifying a device as protected. Differentiate a true install from an old remnant.

## TPRM intake considerations

Potential risk includes Full Disk Access, a privileged helper, malware quarantine, cleanup/deletion, VPN traffic, and breach-monitoring identifiers. Request current Developer ID evidence, module and permission list, sample and VPN logging policy, processor locations, retention, billing entity, admin controls, update chain, vulnerability response and removal procedure.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T16:25:09Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [MacKeeper 7.8 hands-on review](https://nektony.com/reviews/mackeeper) — 2026-09-22; Independent competing utility review; corroborates Mac 7.8 distribution but is not a security certification.

## Sources

- [MacKeeper product and current version](https://mackeeper.com/) (First Party)
- [MacKeeper about](https://mackeeper.com/about/) (First Party)
- [Clario launch and original headquarters](https://www.prnewswire.com/news-releases/clario-to-disrupt-digital-security-market-with-fusion-of-personalized-features-and-human-intelligence-300971769.html) (First Party)
- [Current MacKeeper license operator](https://mackeeper.com/eula/) (First Party)
- [MacKeeper helper inventory](https://rosettacheck.com/apps/jgydrqz8) (Third Party)
- [Mac diagnostic helper path](https://discussions.apple.com/thread/256352193) (Third Party)
- [2026 MacKeeper review](https://nektony.com/reviews/mackeeper) (Third Party)
