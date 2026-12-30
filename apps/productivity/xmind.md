---
title: Xmind
slug: xmind
category: productivity
summary: Cross-platform mind-mapping client with local files, cloud collaboration, and optional AI-assisted planning.
vendor: Xmind Ltd.
website: https://xmind.com/
updated: '2026-12-30'
updated_utc: '2026-12-30T00:16:00Z'
supported_os:
- name: macOS
  scope: Current direct-download Xmind desktop app from xmind.com; the reviewed endpoint footprint comes from a version 26.05 direct-download installation, not Mac App Store ID 1327661892.
  source: https://mole.fit/tested-apps/xmind
  source_party: third-party
- name: Windows
  scope: Vendor-supported Xmind desktop app; Windows process and install-path evidence were not verified for this profile.
  source: https://xmind.com/download
  source_party: first-party
- name: Linux
  scope: Vendor-supported Xmind desktop app; Linux process and install-path evidence were not verified for this profile.
  source: https://xmind.com/download
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: Xmind
      role: macOS process name used in a third-party direct-download version 26.05 removal test; confirm exact image and bundle ID on the endpoint
      source: https://mole.fit/tested-apps/xmind
      source_party: third-party
    paths:
    - value: /Applications/Xmind.app
      role: System-wide app bundle observed when direct-download version 26.05 was installed; descendant image paths are distribution-dependent
      source: https://mole.fit/tested-apps/xmind
      source_party: third-party
recent_research: []
---

# Xmind

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:xmind:xmind:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Xmind). The Xmind product family CPE appears in CVE-2026-0777's affected-software references. That disclosure predates the six-month window and the vendor reports mitigation in version 26.02. The NVD CPE API was unavailable at review; npm packages and legacy edition-specific vulnerabilities are not attributed to the current direct-download macOS build without version checks.

## Application brief

[Xmind](https://xmind.com/) is a cross-platform desktop and web tool for creating mind maps, outlines, and visual plans. Users build topic hierarchies, change map structures, attach files or links, present maps, and export work to share with others. Current paid plans can add cloud storage, real-time collaboration, and AI-assisted generation from text, files, links, and other material. The [vendor's Mac AI guide](https://xmind.com/user-guide/create-with-ai/macos) distinguishes saving to the cloud from saving on the current device. Those choices matter for sensitive project maps; a local `.xmind` file does not by itself prove cloud sharing.

## Operating system support

The [vendor download page](https://xmind.com/download) offers desktop builds for **macOS, Windows, and Linux**, as well as web and mobile editions. This profile's reviewed executable evidence is limited to the **macOS direct-download** build. Apple also lists [Mac App Store ID 1327661892](https://apps.apple.com/us/app/xmind-ai-mind-map/id1327661892) as Xmind, but its package-specific main executable was not established; that ranked Store identity remains **in progress**. XMind 8, XMind ZEN, Setapp distributions, and newer direct builds have different versions and may have different signatures or paths.

## Endpoint footprint

An independent [September 2026 installation/removal test](https://mole.fit/tested-apps/xmind) installed official direct-download Xmind **26.05** into `/Applications/Xmind.app`, directs analysts to look for `Xmind` in Activity Monitor, and records current preference, cache, saved-state, Quick Look extension, and `~/Library/Application Support/Xmind` data locations. The generated Mac process and path hunts use only the `Xmind` process name and the observed direct-build app bundle. The exact `Contents/MacOS` image name, Store receipt, and cryptographic signature were not collected in that test, so corroborate the hit with the bundle ID `net.xmind.vana.app`, source channel, and a local file inventory. [Xmind's file-recovery guide](https://xmind.com/help/recover-deleted-corrupted-local-files-macos) explicitly separates website-download data under `~/Library/Application Support/XMind/Electron v3/vana` from the App Store container under `~/Library/Containers/net.xmind.vana.app/Data/Library/Application Support/XMind/Electron v3/vana`. Those are data-path context, not generated process-image rules. The Mole test also distinguishes legacy `org.xmind.cathy.application` paths, which are excluded from current detections. Windows and Linux executable inventories remain unreviewed and are not inferred from the macOS build.

## Network telemetry

Xmind's [pricing description](https://xmind.com/pricing) advertises cloud maps, collaboration, and AI features, while its [Mac guide](https://xmind.com/user-guide/create-with-ai/macos) permits saving AI-created maps to cloud storage or the current device. The vendor's [privacy policy](https://xmind.com/legal/privacy) discusses account data and online services. No fixed hostname unique to an installed Xmind desktop process was verified, so no domain-based presence rule is generated. A browser visit to `xmind.com` or `xmind.app` does not establish a desktop install or map upload.

## Signing certificates

Xmind Ltd. is the product publisher in the [vendor's company white paper](https://assets.xmind.net/static/whitepaper/xmind_whitepaper_2024_en.pdf). No current direct-download macOS executable certificate subject, Team ID, issuer, serial, expiry, or fingerprint was independently sampled. Store and direct builds may have different signing and update channels. Validate the installed app's signature and origin before making signer-specific rules or allowlists.

## Company and iconography

The [Xmind company white paper](https://assets.xmind.net/static/whitepaper/xmind_whitepaper_2024_en.pdf) says the company was founded in **2006**, with a first product in 2007. A [third-party software marketplace](https://platform.softwareone.com/vendor/xmind/VND-0603-9495) locates Xmind Ltd. in **Hong Kong**; that is a company-location signal, and the exact original development location was not separately documented. The [vendor's logo history](https://xmind.com/blog/the-evolution-of-xmind-logo) traces the changing X-shaped icon, including the slimmer branch-inspired X introduced with XMind: ZEN. An icon match is weaker than a bundle, version, and signature check.

## Analyst notes

The direct-build Mac process and app path provide an application-presence lead, not proof of cloud use, AI use, or data sharing. The vendor's 2026 [attachment handling advisory](https://www.zerodayinitiative.com/advisories/ZDI-26-069/) involved user interaction with malicious content and was reportedly mitigated in 26.02; verify the local version before assessing exposure. An npm package also named `xmind` is a separate SDK and must not be counted as a desktop-app CVE or presence indicator.

## TPRM intake considerations

**Potential risk.** Maps may contain strategic plans, credentials pasted into notes, customer data, or sensitive diagrams. Cloud synchronization, collaborators, external links, attachments, and AI generation can move that content outside managed storage. Imported map files and attachment handling create an input-safety consideration, particularly on older versions.

**Questions and evidence to request.** Record the business owner and approved distribution channel, desktop version and update owner, map classification, local versus cloud storage policy, collaboration and public-link controls, AI input retention, identity and SSO options, regional hosting, account deprovisioning, export and deletion process, vulnerability notification contact, and installed code signature. Check whether any legacy XMind 8 or ZEN builds remain and whether 26.02 or later is deployed where the February 2026 advisory applies.

## CVEs published in the past six months

**NVD count for mapped CPE: not established.** The review window was 2026-06-30 through 2026-12-30 UTC; checked 2026-12-30T00:15:00Z. The NVD CVE API was unreachable during this review, so a complete six-month count for the mapped Xmind CPE could not be verified. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific security or malware story for the Xmind desktop app was verified in the six-month review window. Reports about an unrelated `xmind` npm SDK or “mindmap” browser extensions are excluded.

## Sources

- [Xmind desktop download channels](https://xmind.com/download) (First party)
- [Xmind product and planning features](https://xmind.com/) (First party)
- [Mac AI creation and save locations](https://xmind.com/user-guide/create-with-ai/macos) (First party)
- [Xmind cloud, collaboration and AI plan features](https://xmind.com/pricing) (First party)
- [Independent direct-download Mac 26.05 process, bundle, and data-path test](https://mole.fit/tested-apps/xmind) (Third party)
- [Vendor file-recovery guide distinguishing direct and App Store containers](https://xmind.com/help/recover-deleted-corrupted-local-files-macos) (First party)
- [Mac App Store identity 1327661892; package image unverified](https://apps.apple.com/us/app/xmind-ai-mind-map/id1327661892) (Third party)
- [Xmind company history and 2006 founding](https://assets.xmind.net/static/whitepaper/xmind_whitepaper_2024_en.pdf) (First party)
- [Third-party Hong Kong company location](https://platform.softwareone.com/vendor/xmind/VND-0603-9495) (Third party)
- [Vendor logo evolution](https://xmind.com/blog/the-evolution-of-xmind-logo) (First party)
- [Vendor privacy policy](https://xmind.com/legal/privacy) (First party)
- [ZDI attachment advisory and reported 26.02 mitigation](https://www.zerodayinitiative.com/advisories/ZDI-26-069/) (Third party)
- [Xmind product-family CPE reference](https://www.tenable.com/cve/CVE-2026-0777/cpes) (Third party)
- [NVD CPE search endpoint; unavailable at review](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Xmind) (Third party; no API result asserted)
