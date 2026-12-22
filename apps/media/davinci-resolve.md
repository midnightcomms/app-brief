---
title: DaVinci Resolve
slug: davinci-resolve
category: media
summary: Video editing, color grading, visual effects, and audio post-production workstation.
vendor: Blackmagic Design
website: https://www.blackmagicdesign.com/products/davinciresolve
updated: '2026-12-22'
updated_utc: '2026-12-22T20:14:10Z'
supported_os:
- name: macOS
  scope: Free Mac App Store edition, app ID 571213070 and sandbox bundle com.blackmagic-design.DaVinciResolveLite; Studio and vendor-download editions differ.
  source: https://apps.apple.com/us/app/davinci-resolve/id571213070
  source_party: third-party
- name: Windows
  scope: Vendor-download desktop edition; this card does not assert its Windows endpoint indicators.
  source: https://www.blackmagicdesign.com/event/davinciresolvedownload
  source_party: first-party
- name: Linux
  scope: Vendor-download desktop edition; this card does not assert its Linux endpoint indicators.
  source: https://www.blackmagicdesign.com/event/davinciresolvedownload
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: Resolve
      role: Main Resolve image in the free Mac App Store bundle; exact path guard distinguishes it from Studio and vendor-download installs
      source: https://github.com/samuelgursky/davinci-resolve-mcp/blob/main/src/utils/resolve_runtime.py
      source_party: third-party
      image_path_guard: /Applications/DaVinci Resolve.app/Contents/MacOS/Resolve
    paths:
    - value: /Applications/DaVinci Resolve.app/Contents/MacOS/Resolve
      role: Free Mac App Store executable path observed by a third-party project that distinguishes free Store, Store Studio, and vendor-download layouts; context path used to guard the process hunt
      source: https://github.com/samuelgursky/davinci-resolve-mcp/blob/main/src/utils/resolve_runtime.py
      source_party: third-party
      detect: false
recent_research:
- title: 'DaVinci Resolve on macOS: Remote Root from a Project File — Two Chains'
  url: https://github.com/Idomin/Davinci-writeup/blob/main/README.md
  published_utc: '2026-10-06'
  scope_note: Independent researcher reports project-file script execution in macOS Resolve and installer-specific privilege-escalation chains through version 21.0.4. The reported installer layout is the vendor-download edition; exposure of the free Mac App Store package ID 571213070 is not established, and no CVE or vendor advisory was verified.
---

# DaVinci Resolve

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Blackmagic%20DaVinci%20Resolve). No verified NVD CPE maps to the free DaVinci Resolve Mac App Store bundle. Studio, direct-download builds, and other Blackmagic products remain separate.

## Application brief

[DaVinci Resolve](https://www.blackmagicdesign.com/products/davinciresolve) combines timeline video editing, color correction, Fusion visual effects, Fairlight audio post-production, and media export. Its project libraries, caches, render output, source footage, and optional collaboration workflow can hold large and sensitive media collections. This card focuses on the **free Mac App Store edition**, ID **571213070**. Blackmagic's direct-download free version and paid Studio editions are related products but have different installation and sandbox layouts.

## Endpoint footprint

A [third-party Mac inventory](https://www.doinno.com/mac/app-library/davinci-resolve/) reports `/Applications/DaVinci Resolve.app` and the sandbox container `~/Library/Containers/com.blackmagic-design.DaVinciResolveLite`. Independent [developer documentation](https://github.com/ezin-rev/resolve-jcut/blob/main/docs/developer/index.md) confirms that the **free Mac App Store** build uses the `com.blackmagic-design.DaVinciResolveLite` container. A separate [Resolve integration project](https://github.com/samuelgursky/davinci-resolve-mcp/blob/main/src/utils/resolve_runtime.py) distinguishes the free App Store, App Store Studio, and vendor-download bundle locations and records the free Store process image as `/Applications/DaVinci Resolve.app/Contents/MacOS/Resolve`. Its installation and process observations were reviewed **2026-12-22T20:11:57Z** (third party; edition-specific, current project code). The generated macOS hunt now requires that full image path; a copied binary, renamed app, custom installation location, or changed future Store layout can affect results. Corroborate with bundle ID, `_MASReceipt`, version, and signature before attributing a hit to Store ID `571213070`.

## Operating system support

Blackmagic provides Resolve for **macOS, Windows, and Linux** in its [download requirements](https://www.blackmagicdesign.com/event/davinciresolvedownload). The Mac App Store identity here is macOS-only. No Windows or Linux executable, signing, or folder selector is inferred from the App Store package.

## Network telemetry

No stable, free-App-Store-edition-specific domain was verified. Collaboration, activation, update, plugin, or media-storage traffic depends on edition and configuration. Correlate network events with the observed app process, project workflow, signed binaries, destination ownership, and user action rather than turning the product website into a detection domain.

## Signing certificates

The [App Store listing](https://apps.apple.com/us/app/davinci-resolve/id571213070) names **Blackmagic Design Inc.** as developer, but that is not a sampled macOS leaf certificate. No verified current Team ID, certificate subject, serial, or fingerprint is asserted for this free Store edition. Capture `codesign` output from a known-good installation.

## Company and iconography

Blackmagic Design was founded in **2001** in **Australia**, according to [Grant Petty's account](https://www.smartcompany.com.au/entrepreneurs/blackmagic-design-founder-grant-petty-on-how-a-burning-revelation-led-him-to-create-his-300-million-video-technology-company/) (third party); the vendor's [privacy notice](https://www.blackmagicdesign.com/privacy) identifies the Australian parent entity. The [official Resolve product page](https://www.blackmagicdesign.com/products/davinciresolve) and [Store listing](https://apps.apple.com/us/app/davinci-resolve/id571213070) are references for current icon and interface. Distinguish the App Store developer display name, Australian parent, and contracting subsidiary.

## Analyst notes

Compare app ID **571213070**, `com.blackmagic-design.DaVinciResolveLite`, `_MASReceipt`, actual executable, and project-library paths. The Studio Store app uses `/Applications/DaVinci Resolve Studio.app` and the vendor-download edition may use `/Applications/DaVinci Resolve/DaVinci Resolve.app`; neither matches the guarded free-Store image path. Do not use the `Resolve` process name alone as edition proof.

## TPRM intake considerations

**Potential risk.** Raw footage, unreleased video, client assets, audio, project metadata, and exports may contain confidential or regulated material. Optional collaboration, plugins, codecs, and shared project libraries expand the supply-chain and data-sharing surface.

**Questions and evidence to request.**

- Identify the exact free or Studio edition, App Store or vendor-download channel, project-library owner, cloud collaboration use, plugins, and storage locations.
- Define access to raw media, retention, backups, encryption, export restrictions, third-party media services, and deletion on contract exit.
- Confirm package signature, update cadence, codec/plugin governance, vulnerability disclosure, and incident response commitments.
- Test recovery of project databases and media references after an app update, device replacement, or removal.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T02:49:19Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

An [independent researcher reports project-file script execution and two privilege-escalation chains in DaVinci Resolve for macOS](https://github.com/Idomin/Davinci-writeup/blob/main/README.md), publicly disclosed **2026-10-06** after testing versions 21.0.2 and 21.0.4. The escalation paths use a vendor-download installation under `/Applications/DaVinci Resolve/` and its uninstaller. The report does **not** establish that the free Mac App Store package ID **571213070** is affected, and no CVE or vendor advisory for this report was verified. Treat untrusted `.drp` projects as a review concern; do not map the reported installer behavior to this Store edition without package-specific testing.

## Sources

- [Blackmagic Resolve product](https://www.blackmagicdesign.com/products/davinciresolve) (First party)
- [Blackmagic OS download requirements](https://www.blackmagicdesign.com/event/davinciresolvedownload) (First party)
- [Mac App Store free Resolve listing](https://apps.apple.com/us/app/davinci-resolve/id571213070) (Third party; Store metadata)
- [Observed app bundle and sandbox paths](https://www.doinno.com/mac/app-library/davinci-resolve/) (Third party)
- [Free App Store sandbox bundle documentation](https://github.com/ezin-rev/resolve-jcut/blob/main/docs/developer/index.md) (Third party)
- [Free Mac App Store Resolve process and bundle paths](https://github.com/samuelgursky/davinci-resolve-mcp/blob/main/src/utils/resolve_runtime.py) (Third party; edition-specific source and runtime checks reviewed 2026-12-22T20:11:57Z)
- [Mac Resolve project-file and installer security research](https://github.com/Idomin/Davinci-writeup/blob/main/README.md) (Third party; publicly disclosed 2026-10-06; vendor-download installer scope, free Mac App Store impact unverified; reviewed 2026-12-22T20:14:10Z)
