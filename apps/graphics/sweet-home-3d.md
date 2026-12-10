---
title: Sweet Home 3D
slug: sweet-home-3d
category: graphics
summary: Desktop floor-plan and interior-design application with a 2D editor and 3D preview.
vendor: Space Mushrooms srl
website: https://www.sweethome3d.com/
chart_aliases:
- source_type: windows
  source_id: 9NBLGGH2SMTQ
  name: 'Sweet Home 3D: Interior Design & Home Planner'
  identity_source: https://www.microsoft.com/en-us/p/sweet-home-3d-interior-design-home-planner/9nblggh2smtq
  corroboration_source: https://www.sweethome3d.com/support/forum/viewthread_thread%2C10427_lastpage%2Cyes
  scope_note: Product creator links the exact Store ID and identifies SweetHome3D.exe inside eTeks.SweetHome3D_
    package. Conventional Windows installer and Mac/Linux editions have separate footprints.
- source_type: macos
  source_id: '669289700'
  name: Sweet Home 3D Haus Einrichten
  identity_source: https://apps.apple.com/at/app/sweet-home-3d-haus-einrichten/id669289700
  corroboration_source: https://www.sweethome3d.com/support/forum/viewtopic.php?t=11532
  scope_note: Mac App Store ID 669289700 appears in two historical crash reports alongside
    SweetHome3D process and bundle path; verify the current build after publisher change.
updated: '2026-12-10'
updated_utc: '2026-12-10T13:17:16Z'
supported_os:
- name: Windows
  scope: Microsoft Store package 9NBLGGH2SMTQ and separate direct installer; detections below cover Store/MSIX
    only.
  source: https://www.sweethome3d.com/download/
  source_party: first-party
- name: macOS
  scope: Mac App Store product 669289700 has a historically observed SweetHome3D process and bundle path; current build details require validation.
  source: https://www.sweethome3d.com/support/forum/viewtopic.php?t=11532
  source_party: third-party
- name: Linux
  scope: Native desktop application; no Linux executable or path was verified in this review.
  source: https://www.sweethome3d.com/download/
  source_party: first-party
indicators:
  binaries:
  - value: SweetHome3D.exe
    role: Main executable named by product creator inside the Store eTeks.SweetHome3D_ package.
    source: https://www.sweethome3d.com/support/forum/viewthread_thread%2C10427_lastpage%2Cyes
    source_party: first-party
  paths:
  - value: C:\Program Files\WindowsApps\eTeks.SweetHome3D_
    role: Version-independent Store package prefix, observed at versions 6.2.1 and 6.4.1.
    source: https://www.sweethome3d.com/support/forum/viewthread_thread%2C10427_lastpage%2Cyes
    source_party: first-party
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: SweetHome3D
      role: Mac App Store ID 669289700 native process observed in 2013 and 2022 crash reports; current executable should be checked
      source: https://www.sweethome3d.com/support/forum/viewtopic.php?t=11532
      source_party: third-party
    paths:
    - value: /Applications/Sweet Home 3D.app/Contents/MacOS/SweetHome3D
      role: Full Mac App Store executable path associated with exact item ID 669289700 in a 2022 crash report
      source: https://www.sweethome3d.com/support/forum/viewtopic.php?t=11532
      source_party: third-party
windows_process_path_guard: true
recent_research: []
---

# Sweet Home 3D

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Sweet%20Home%203D). No exact NVD CPE was established for the eTeks/Space Mushrooms Sweet Home 3D application and Store edition; Java or rendering-library CVEs are not attributed without an affected-build mapping.

## Application brief

[Sweet Home 3D](https://www.sweethome3d.com/) is a desktop interior-design tool for drawing scaled floor plans, placing furniture, and rendering or exporting 3D views. [Publisher download guidance](https://www.sweethome3d.com/download/) covers Windows, macOS, and Linux and separates direct downloads from Store editions with bundled content. This card tracks Microsoft Store product **9NBLGGH2SMTQ** and Mac App Store product **669289700** with separate OS-specific process hunts.

## Endpoint footprint

On a [first-party support thread](https://www.sweethome3d.com/support/forum/viewthread_thread%2C10427_lastpage%2Cyes), product creator Emmanuel Puybaret directs a Store customer to `C:\Program Files\WindowsApps\eTeks.SweetHome3D_6.4.1.0_x64__y7v7etvrysvmm\Sweet Home 3D\SweetHome3D.exe` and links Store ID **9NBLGGH2SMTQ**. An earlier [support thread](https://www.sweethome3d.com/support/forum/viewthread_thread%2C9854) independently records the `eTeks.SweetHome3D_` package prefix at version 6.2.1. The versioned path may change; use the package prefix and executable together.

For macOS, [2013](https://www.sweethome3d.com/support/forum/viewtopic.php?t=4332) and [2022](https://www.sweethome3d.com/support/forum/viewtopic.php?t=11532) crash reports on the product forum independently pair **App Item ID 669289700** with process `SweetHome3D` and `/Applications/Sweet Home 3D.app/Contents/MacOS/SweetHome3D`. The [current Apple listing](https://apps.apple.com/at/app/sweet-home-3d-haus-einrichten/id669289700) retains that ID but displays **AI Photo Editor Lab SRL** rather than the older eTeks identity. Verify the current installed bundle identifier, executable path, and publisher before applying policy. Linux is supported but lacks a verified executable path in this review.

## Operating system support

**Windows, macOS, and Linux** desktop editions are confirmed by the [publisher's download page](https://www.sweethome3d.com/download/). Store-specific Windows and historical Mac endpoint paths are documented above; direct installers and Linux have different footprints.

## Network telemetry

The app can use downloaded furniture libraries, textures, plug-ins, and online features, but the reviewed sources do not establish a fixed hostname unique to this Store package. A `sweethome3d.com` lookup may be documentation or download activity from a browser, so it is not a standalone installation indicator.

## Signing certificates

The historical Windows Store package is named `eTeks.SweetHome3D_`; the [current legal notice](https://www.sweethome3d.com/fr/mentions-legales/) identifies **Space Mushrooms srl** as publisher of the software and site, while [Apple currently lists AI Photo Editor Lab SRL](https://apps.apple.com/at/app/sweet-home-3d-haus-einrichten/id669289700) for the Mac item. These names do not provide a current installed executable's leaf signer, serial, or fingerprint. Verify each package's signature before signer policy.

## Company and iconography

The [publisher's legal notice](https://www.sweethome3d.com/fr/mentions-legales/) says **Space Mushrooms srl was founded in 2021** and is based in **France**. The [version history](https://www.sweethome3d.com/history/) dates Sweet Home 3D's first public release to **16 November 2006**, before that company. The current [Mac listing names AI Photo Editor Lab SRL](https://apps.apple.com/at/app/sweet-home-3d-haus-einrichten/id669289700); its legal relationship to Space Mushrooms was not established here. Keep the legal entity, project origin, and historical eTeks package label distinct. Use the [official product site](https://www.sweethome3d.com/) for current iconography.

## Analyst notes

The guarded `SweetHome3D.exe` rule indicates Store-package presence only. A `.sh3d` document or a generic Java process does not prove this edition. The vendor's [FAQ](https://www.sweethome3d.com/faq/) describes user-level furniture, texture, plug-in, and preference storage on Linux, but those paths are not executable proof for the chart record.

## TPRM intake considerations

**Potential risk.** Floor plans may expose site layout, dimensions, and security-sensitive physical details. Furniture and texture imports and third-party plug-ins expand the file-parsing and code-execution surface. **Intake evidence.** Request the publisher entity and support contract; plug-in trust and update policy; file-format and import hardening; local versus online storage behavior; data retention; signed package verification; vulnerability response; and handling of confidential building plans.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T03:42:04Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence, malware, or vulnerability report published in the reviewed six-month window was verified. Java or graphics dependency coverage is excluded unless a Sweet Home 3D build is explicitly affected.

## Sources

- [Microsoft Store product 9NBLGGH2SMTQ](https://apps.microsoft.com/detail/9nblggh2smtq) (Third Party; exact Store identity)
- [Creator's Store package and executable guidance](https://www.sweethome3d.com/support/forum/viewthread_thread%2C10427_lastpage%2Cyes) (First Party)
- [Earlier Store package observation](https://www.sweethome3d.com/support/forum/viewthread_thread%2C9854) (Third Party)
- [Mac App Store crash report with exact item ID and executable](https://www.sweethome3d.com/support/forum/viewtopic.php?t=11532) (Third Party; 2022)
- [Earlier Mac App Store crash report with exact item ID and executable](https://www.sweethome3d.com/support/forum/viewtopic.php?t=4332) (Third Party; 2013)
- [Current Mac App Store product 669289700](https://apps.apple.com/at/app/sweet-home-3d-haus-einrichten/id669289700) (First Party store metadata)
- [Publisher download and OS support](https://www.sweethome3d.com/download/) (First Party)
- [Publisher legal notice](https://www.sweethome3d.com/fr/mentions-legales/) (First Party)
- [Product version history](https://www.sweethome3d.com/history/) (First Party)
