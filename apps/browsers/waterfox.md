---
title: Waterfox
slug: waterfox
category: browsers
summary: Firefox-derived desktop browser with configurable privacy defaults, content blocking, and extension support.
vendor: BrowserWorks Ltd
website: https://www.waterfox.com/
updated: '2026-12-10'
updated_utc: '2026-12-10T14:11:34Z'
supported_os:
- name: Windows
  scope: Vendor x64 and ARM64 installers; process and path for this channel await review.
  source: https://www.waterfox.com/download/
  source_party: first-party
- name: macOS
  scope: Vendor universal DMG; bundle executable and signer for this channel await review.
  source: https://www.waterfox.com/download/
  source_party: first-party
- name: Linux
  scope: Reviewed Flathub net.waterfox.waterfox package built from vendor 6.7.10 archive.
  source: https://github.com/flathub/net.waterfox.waterfox/blob/master/net.waterfox.waterfox.yaml
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains:
  - value: aus.waterfox.com
    role: Vendor update and system add-on endpoint; context only because domain traffic does not prove the browser process
    source: https://www.waterfox.com/docs/policies/privacy/
    source_party: first-party
    detect: false
  - value: dooh.waterfox.com
    role: Default Waterfox Oblivious HTTP DNS relay for new profiles; optional and configurable
    source: https://www.waterfox.com/docs/policies/privacy/
    source_party: first-party
    detect: false
  - value: search.waterfox.com
    role: Search-suggestion proxy when suggestions are enabled; contextual
    source: https://www.waterfox.com/docs/policies/privacy/
    source_party: first-party
    detect: false
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: waterfox
      role: Browser executable from the reviewed Flathub package
      source: https://github.com/flathub/net.waterfox.waterfox/blob/master/net.waterfox.waterfox.yaml
      source_party: third-party
    paths:
    - value: /app/opt/waterfox/waterfox
      role: Vendor browser binary copied by Flathub packaging
      source: https://github.com/flathub/net.waterfox.waterfox/blob/master/net.waterfox.waterfox.yaml
      source_party: third-party
    - value: /app/bin/waterfox
      role: Flathub symlink to the packaged browser binary
      source: https://github.com/flathub/net.waterfox.waterfox/blob/master/net.waterfox.waterfox.yaml
      source_party: third-party
      detect: false
recent_research:
- title: Waterfox 6.7.10 — Wait, I was reading that
  url: https://www.waterfox.com/releases/6.7.10/
  published_utc: '2026-12-06'
  scope_note: Vendor desktop release links Mozilla Gecko ESR security advisories; test the installed Waterfox version rather than equating every upstream CVE with this build.
- title: Waterfox 6.7.9 — Small but steady updates
  url: https://www.waterfox.com/releases/6.7.9/
  published_utc: '2026-11-22'
  scope_note: Vendor desktop release discusses memory-safety and content-blocker fixes alongside Mozilla advisory references.
---

# Waterfox

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Waterfox). No exact Waterfox CPE found on 2026-12-10; Mozilla Firefox engine CVEs require version and component mapping, not transfer to this product count.

## Application brief

[Waterfox](https://www.waterfox.com/) is a Firefox-derived browser with a Gecko engine, WebExtensions, content blocking, configurable DNS privacy, custom interface features, and optional search integrations. The exact ranked identity is the [Flathub `net.waterfox.waterfox`](https://flathub.org/apps/net.waterfox.waterfox) package. The Flathub [manifest](https://github.com/flathub/net.waterfox.waterfox/blob/master/net.waterfox.waterfox.yaml) currently copies the vendor's 6.7.10 Linux archive into `/app/opt/waterfox`; other package channels can have different paths and update behavior.

## Operating system support

The [vendor download page](https://www.waterfox.com/download/) offers **Windows, macOS, and Linux** desktop distributions. This brief's process and path detection covers the **Linux Flathub** build. Windows and macOS executable paths and certificates remain research gaps and do not generate OS-specific selectors in this batch.

## Endpoint footprint

The [Flathub manifest](https://github.com/flathub/net.waterfox.waterfox/blob/master/net.waterfox.waterfox.yaml) declares `waterfox`, installs the vendor files at `/app/opt/waterfox`, and symlinks `/app/bin/waterfox` to `/app/opt/waterfox/waterfox`. Prefer the resolved browser path plus Flatpak ID, because `waterfox` alone may identify other installation channels. The manifest grants network access, document and download folders, printing, media devices, and read-only access to some other browser profiles for import. Browser profile contents, history, extensions, and cookies are sensitive investigation artifacts.
The vendor also distributes **macOS** builds, but this review did not verify their current bundle executable or signing identity. Inspect an installed Mac package before using macOS process or path selectors.

## Network telemetry

The vendor's [August 2026 privacy policy](https://www.waterfox.com/docs/policies/privacy/) lists `aus.waterfox.com` for update resources, `dooh.waterfox.com` for the default encrypted DNS relay on new profiles, and `search.waterfox.com/autocomplete` for enabled suggestions. It also describes Mozilla or third-party endpoints for region detection, content lists, certificates, media plugins, and the user's chosen websites. These destinations vary with settings and can be visited by other processes; they are shown for triage but are **not** stand-alone installation detections. Join network events to the Linux browser image and profile configuration.

## Signing certificates

No current executable leaf certificate subject, serial, or fingerprint was verified for the Windows or macOS installers. The vendor's Linux repository-signing key is a different artifact from a browser executable signing certificate, and the Flathub publisher label is not a leaf signer. Confirm the installed package's source and cryptographic trust chain during enforcement.

## Company and iconography

The vendor says **Alex Kontos founded Waterfox in 2011** and that **BrowserWorks Ltd** operates it after a 2023 return to independent ownership. [UK Companies House](https://find-and-update.company-information.service.gov.uk/company/14843353) records BrowserWorks Ltd as incorporated on **3 May 2023 in the United Kingdom**. These are distinct product and legal-entity dates. The [Waterfox site](https://www.waterfox.com/) displays its blue-purple fox/water icon; visual branding alone is not reliable identity evidence.

## Analyst notes

A browser process can contact arbitrary external hosts, so domain volume is not an app fingerprint. Check the process path, Flatpak identity, installed version, profile, and executable hash. The vendor's Mozilla advisory links describe upstream engine fixes; confirm whether and when each fix shipped in the Waterfox build under investigation.

## TPRM intake considerations

**Potential risk.** The browser may store credentials, cookies, history, extensions, downloaded files, and sensitive form content. Optional DNS relays, search-suggestion proxying, content lists, and partner search parameters have distinct privacy effects. A browser extension can add further data access.

**Questions and evidence to request.** Record approved package channel, version update lag versus Mozilla ESR, extension policy, managed settings, DNS and search defaults, proxy and certificate trust settings, profile retention, telemetry and partner arrangements, security advisory process, offboarding, and incident notification. Review the exact BrowserWorks legal entity and DPA terms where relevant.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T13:57:25Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [Waterfox 6.7.10 — Wait, I was reading that](https://www.waterfox.com/releases/6.7.10/) (6 December 2026). The vendor release links the Gecko 153.9 ESR security advisory and describes browser and blocker changes; check actual installed version.
- [Waterfox 6.7.9 — Small but steady updates](https://www.waterfox.com/releases/6.7.9/) (22 November 2026). The vendor reports memory-safety changes and an adblocking subdomain-match fix, with upstream advisory references.

## Sources

- [Waterfox product and operating systems](https://www.waterfox.com/) (First party; reviewed 2026-12-10 UTC)
- [Current Flathub manifest and paths](https://github.com/flathub/net.waterfox.waterfox/blob/master/net.waterfox.waterfox.yaml) (Third party; reviewed 2026-12-10 UTC)
- [Waterfox privacy and network connections](https://www.waterfox.com/docs/policies/privacy/) (First party; reviewed 2026-12-10 UTC)
- [BrowserWorks company registration](https://find-and-update.company-information.service.gov.uk/company/14843353) (Third party government record; reviewed 2026-12-10 UTC)
- [NVD exact product CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Waterfox) (Third party; reviewed 2026-12-10 UTC)
