---
title: Commander One
slug: commander-one
category: utilities
summary: Dual-pane macOS file manager with local file, archive and optional remote storage workflows.
vendor: Electronic Team, Inc.
website: https://ftp-mac.com/
chart_aliases:
- source_type: macos
  source_id: '1035236694'
  name: 'Commander One: File Manager'
  identity_source: https://apps.apple.com/cz/app/commander-one-file-manager/id1035236694
  corroboration_source: https://ftp-mac.com/faq/commander-one-pro-mas-differences/
  scope_note: Exact Mac App Store Commander One bundle com.eltima.cmd1.mas; vendor direct-download PRO edition has
    different entitlements and must not inherit App Store feature claims.
updated: '2026-12-28'
updated_utc: '2026-12-28T16:47:27Z'
supported_os:
- name: macOS
  scope: Mac App Store bundle com.eltima.cmd1.mas; version and capabilities differ from direct-download PRO edition.
  source: https://itunes.apple.com/lookup?id=1035236694&country=us
  source_party: third-party
platform_indicators:
  macOS:
    processes:
    - value: Commander One
      role: Vendor-documented native executable basename; match bundle image path for App Store presence
      image_path_guard: /Applications/Commander One.app/Contents/MacOS/Commander One
      source: https://help.electronic.us/support/solutions/articles/44001820323-restart-as-root-doesn-t-work-correctly
      source_party: first-party
    paths:
    - value: /Applications/Commander One.app/Contents/MacOS/Commander One
      role: Vendor-documented executable path; third-party bundle observation maps this application to Mac App Store
        identity
      detect: false
      source: https://help.electronic.us/support/solutions/articles/44001820323-restart-as-root-doesn-t-work-correctly
      source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
recent_research: []
---

# Commander One

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Commander+One). NVD search did not establish an exact CPE for the reviewed Commander One product. Similar names and other editions are excluded.

## Application brief

[Electronic Team's guide](https://help.electronic.us/support/solutions/articles/44001741442-general-info-commander-one) describes Commander One as a dual-pane Finder alternative for copy, delete, archive, search and file preview. Depending on edition, it can connect to FTP/SFTP and cloud services. The [publisher's edition comparison](https://ftp-mac.com/faq/commander-one-pro-mas-differences/) explicitly limits several capabilities in the Mac App Store build because of sandbox restrictions, including process termination, root restart, terminal emulation and iOS device mounting. Those direct-download features should not be attributed to this ranked App Store identity.

## Operating system support

The reviewed native endpoint is **macOS**. There is no Windows or Linux Commander One package identity established by these sources.

## Endpoint footprint

Apple's [lookup record](https://itunes.apple.com/lookup?id=1035236694&country=us) classifies the exact ID as `mac-software` and gives bundle `com.eltima.cmd1.mas`. A [third-party macOS observation](https://networm.me/2022/02/20/mouse-forward-backward-on-macos/) reads this same bundle identifier from `/Applications/Commander One.app`. The [vendor help article](https://help.electronic.us/support/solutions/articles/44001820323-restart-as-root-doesn-t-work-correctly) names the native executable at `/Applications/Commander One.app/Contents/MacOS/Commander One`; that article describes a restart-as-root workaround for the website edition, a feature the App Store edition lacks. The bundle and app directory are independently linked to the Store identity, but verify the executable leaf in an installed App Store copy before using this guard for exclusions. The MAS sandbox container `~/Library/Containers/com.eltima.cmd1.mas` is context-only.

## Network telemetry

Remote-server connections depend on the user's configured FTP/SFTP and cloud accounts, not a fixed publisher hostname. No static destination is a safe product-presence selector. Correlate outbound transfers with the guarded app image, account/host allowlist, protocol and file-access activity.

## Signing certificates

The Apple catalog identifies **Electronic Team, Inc.** as seller, but a current Mach-O signing identity, Team ID and certificate fingerprint have not been independently verified. Record those from an installed App Store bundle. The app name and icon are weak proof if the bundle identifier and code signature do not match.

## Company and iconography

The [publisher's history](https://www.electronic.us/about-us/) dates its first product to **2001** and identifies founders Roman Kropachek and Serge Sementsov. It describes Eltima as a related brand and lists Electronic Team, Inc. at a **United States** address in Virginia; Roman Kropachek is identified as Ukrainian. The exact incorporation year and jurisdiction of the present US entity are not established by this source, so 2001 is a product-history date rather than a verified legal founding date. Commander One uses its branded file-manager icon; the bundle identifier is the stronger asset-inventory anchor.

## Analyst notes

An installed package is a presence lead. Review file operations, mounted volumes, saved server accounts, macOS file permissions and network logs for actual data movement. Do not equate the App Store sandboxed build with the broader direct-download PRO edition.

## TPRM intake considerations

**Potential risk.** File-manager permissions can expose local documents, removable media, network shares and connected cloud storage. Saved remote credentials and transfer workflows may introduce data-exfiltration routes.

**Questions and evidence to request.** Ask which MAS features connect to third-party storage, where credentials are stored, whether transfer logs are retained, and how sandbox permissions are scoped. Request code-signing identity, update channel, security assurance, incident reporting, vulnerability-response terms, privacy statement and subprocessors for any cloud integration. Review website/PRO distribution separately if licensed.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T16:32:20Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month story was established as a compromise of this exact Mac App Store bundle. General FTP or cloud-account incidents do not establish application compromise.

## Sources

- [Exact App Store listing](https://apps.apple.com/cz/app/commander-one-file-manager/id1035236694) (Store platform; ranked identity and icon; reviewed 2026-12-28T16:31:21Z)
- [Apple lookup](https://itunes.apple.com/lookup?id=1035236694&country=us) (Store platform; mac-software and exact bundle ID; reviewed 2026-12-28T16:31:21Z)
- [Electronic Team edition comparison](https://ftp-mac.com/faq/commander-one-pro-mas-differences/) (First party; MAS versus website/PRO limits; reviewed 2026-12-28T16:31:21Z)
- [Electronic Team executable path guide](https://help.electronic.us/support/solutions/articles/44001820323-restart-as-root-doesn-t-work-correctly) (First party; native image basename and path, website-edition context; reviewed 2026-12-28T16:31:21Z)
- [Independent macOS bundle observation](https://networm.me/2022/02/20/mouse-forward-backward-on-macos/) (Third party; exact MAS bundle at application path; reviewed 2026-12-28T16:31:21Z)
- [Electronic Team product guide](https://help.electronic.us/support/solutions/articles/44001741442-general-info-commander-one) (First party; product function; reviewed 2026-12-28T16:31:21Z)
- [Electronic Team history](https://www.electronic.us/about-us/) (First party; 2001 product history, founders and US address; reviewed 2026-12-28T16:31:21Z)
