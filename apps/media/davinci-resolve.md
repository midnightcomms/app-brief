---
title: DaVinci Resolve
slug: davinci-resolve
category: media
summary: Video editing, color grading, visual effects, and audio post-production workstation.
vendor: Blackmagic Design
website: https://www.blackmagicdesign.com/products/davinciresolve
updated: '2026-12-07'
updated_utc: '2026-12-07T03:02:20Z'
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
      role: DaVinci Resolve desktop main process name; verify this against the free App Store build before package-level attribution
      source: https://github.com/Z1xus/resolvestudio-patcher/blob/main/examples/manual.rs
      source_party: third-party
    paths:
    - value: /Applications/DaVinci Resolve.app
      role: Observed free Resolve app bundle; the executable's exact path inside this App Store edition needs endpoint confirmation
      source: https://www.doinno.com/mac/app-library/davinci-resolve/
      source_party: third-party
recent_research: []
---

# DaVinci Resolve

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Blackmagic%20DaVinci%20Resolve). No verified NVD CPE maps to the free DaVinci Resolve Mac App Store bundle. Studio, direct-download builds, and other Blackmagic products remain separate.

## Application brief

[DaVinci Resolve](https://www.blackmagicdesign.com/products/davinciresolve) combines timeline video editing, color correction, Fusion visual effects, Fairlight audio post-production, and media export. Its project libraries, caches, render output, source footage, and optional collaboration workflow can hold large and sensitive media collections. This card focuses on the **free Mac App Store edition**, ID **571213070**. Blackmagic's direct-download free version and paid Studio editions are related products but have different installation and sandbox layouts.

## Endpoint footprint

A [macOS app inventory](https://www.doinno.com/mac/app-library/davinci-resolve/) reports `/Applications/DaVinci Resolve.app` and the sandbox container `~/Library/Containers/com.blackmagic-design.DaVinciResolveLite`. Independent [developer documentation](https://github.com/ezin-rev/resolve-jcut/blob/main/docs/developer/index.md) confirms that the **free App Store** build uses the `com.blackmagic-design.DaVinciResolveLite` container. The process name `Resolve` is observed for desktop Resolve in a [third-party executable-path example](https://github.com/Z1xus/resolvestudio-patcher/blob/main/examples/manual.rs), but that example is not an App Store package sample. Consequently, the generated macOS search is a **product-family lead**; inspect bundle ID, `_MASReceipt`, executable path, and signature before identifying the exact Store edition. The bundle and sandbox container are more specific than the process alone.

## Operating system support

Blackmagic provides Resolve for **macOS, Windows, and Linux** in its [download requirements](https://www.blackmagicdesign.com/event/davinciresolvedownload). The Mac App Store identity here is macOS-only. No Windows or Linux executable, signing, or folder selector is inferred from the App Store package.

## Network telemetry

No stable, free-App-Store-edition-specific domain was verified. Collaboration, activation, update, plugin, or media-storage traffic depends on edition and configuration. Correlate network events with the observed app process, project workflow, signed binaries, destination ownership, and user action rather than turning the product website into a detection domain.

## Signing certificates

The [App Store listing](https://apps.apple.com/us/app/davinci-resolve/id571213070) names **Blackmagic Design Inc.** as developer, but that is not a sampled macOS leaf certificate. No verified current Team ID, certificate subject, serial, or fingerprint is asserted for this free Store edition. Capture `codesign` output from a known-good installation.

## Company and iconography

Blackmagic Design was founded in **2001** in **Australia**, according to [Grant Petty's account](https://www.smartcompany.com.au/entrepreneurs/blackmagic-design-founder-grant-petty-on-how-a-burning-revelation-led-him-to-create-his-300-million-video-technology-company/) (third party); the vendor's [privacy notice](https://www.blackmagicdesign.com/privacy) identifies the Australian parent entity. The [official Resolve product page](https://www.blackmagicdesign.com/products/davinciresolve) and [Store listing](https://apps.apple.com/us/app/davinci-resolve/id571213070) are references for current icon and interface. Distinguish the App Store developer display name, Australian parent, and contracting subsidiary.

## Analyst notes

Compare app ID **571213070**, `com.blackmagic-design.DaVinciResolveLite`, `_MASReceipt`, actual executable, and project-library paths. The Studio Store app uses a different bundle/container; the vendor-download edition may use `/Applications/DaVinci Resolve/DaVinci Resolve.app`. Do not merge these paths or use their process name alone as edition proof.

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

No security or malware report specifically concerning the free Mac App Store edition was established in the reviewed six-month window. Reports about unrelated Blackmagic products or Studio builds are not assigned to this package.

## Sources

- [Blackmagic Resolve product](https://www.blackmagicdesign.com/products/davinciresolve) (First party)
- [Blackmagic OS download requirements](https://www.blackmagicdesign.com/event/davinciresolvedownload) (First party)
- [Mac App Store free Resolve listing](https://apps.apple.com/us/app/davinci-resolve/id571213070) (Third party; Store metadata)
- [Observed app bundle and sandbox paths](https://www.doinno.com/mac/app-library/davinci-resolve/) (Third party)
- [Free App Store sandbox bundle documentation](https://github.com/ezin-rev/resolve-jcut/blob/main/docs/developer/index.md) (Third party)
- [Desktop Resolve process path example](https://github.com/Z1xus/resolvestudio-patcher/blob/main/examples/manual.rs) (Third party; not Store scoped)
