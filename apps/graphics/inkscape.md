---
title: Inkscape
slug: inkscape
category: graphics
summary: Open-source vector graphics editor for SVG artwork, diagrams, typography, and print-ready exports.
vendor: Inkscape Project
website: https://inkscape.org/
updated: '2026-12-10'
updated_utc: '2026-12-10T14:11:34Z'
windows_process_path_guard: true
supported_os:
- name: Windows
  scope: Microsoft Store ID 9PD9BHGLFC7H and separately distributed MSI, EXE, and portable builds; Store package path is a versioned prefix.
  source: https://wiki.inkscape.org/wiki/Installing_Inkscape
  source_party: first-party
- name: macOS
  scope: Vendor DMG application; historical launcher path is a lead, not a verified current build path.
  source: https://wiki.inkscape.org/wiki/Installing_Inkscape
  source_party: first-party
- name: Linux
  scope: Distribution packages, vendor PPA, and AppImage builds; path varies by distribution channel.
  source: https://wiki.inkscape.org/wiki/Installing_Inkscape
  source_party: first-party
indicators:
  binaries:
  - value: inkscape.exe
    role: Main Windows vector editor executable observed inside the exact Microsoft Store package
    source: https://github.com/OpenShot/openshot-qt/issues/3136
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\25415Inkscape.Inkscape_
    role: Versioned Microsoft Store package family prefix observed with Store ID 9PD9BHGLFC7H
    source: https://github.com/OpenShot/openshot-qt/issues/3136
    source_party: third-party
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: Inkscape
      role: Mac app launcher executable named in vendor debugging documentation; current build not sampled
      source: https://wiki.inkscape.org/wiki/Debugging_Inkscape
      source_party: first-party
      detect: false
    paths:
    - value: /Applications/Inkscape.app/Contents/MacOS/Inkscape
      role: Historical vendor Mac bundle path; check current DMG layout before use as a detector
      source: https://wiki.inkscape.org/wiki/Debugging_Inkscape
      source_party: first-party
      detect: false
  Linux:
    processes:
    - value: inkscape
      role: Inkscape command named in current vendor command-line documentation
      source: https://wiki.inkscape.org/wiki/Using_the_Command_Line
      source_party: first-party
    paths:
    - value: /usr/bin/inkscape
      role: Distribution-package launcher observed in community instructions; AppImage path differs
      source: https://lists.inkscape.org/hyperkitty/list/inkscape-devel%40lists.inkscape.org/thread/IZ5XEG6HBOHJCIGA442AMSAOC5X6OMZE/
      source_party: first-party
      detect: false
recent_research: []
---

# Inkscape

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:inkscape:inkscape:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Inkscape). NVD maps the Inkscape vector editor family. The two bounded virtualMatchString queries returned no CVEs published from 2026-06-10 through 2026-12-10 UTC. Extension and library issues are separate scopes.

## Application brief

[Inkscape](https://inkscape.org/) is a desktop SVG editor used to draw paths, shapes, diagrams, typography, logos, icons, and illustrations. It imports and exports several graphics formats, renders filters and effects, and supports extensions and command-line conversion. The [Inkscape project](https://wiki.inkscape.org/wiki/InkscapeHistory) has been community-developed since 2003 after a fork of Sodipodi. Its Store listing is a distribution of this editor, whereas separate MSI/EXE, portable, AppImage, distro, and Mac DMG builds have different install paths and update mechanics. A process hit does not say what document was opened or whether an extension ran.

## Operating system support

- **Windows:** The vendor [installation guide](https://wiki.inkscape.org/wiki/Installing_Inkscape) describes MSI/EXE and portable builds, and the vendor's [Store discussion](https://gitlab.com/inkscape/vectors/general/-/issues/55) links exact Microsoft Store ID **9PD9BHGLFC7H**. This chart identity is the Store package, not every Inkscape installation.
- **macOS:** The vendor offers Intel and Apple silicon DMG builds. The historical app launcher path below must be rechecked on current builds. [Vendor guide](https://wiki.inkscape.org/wiki/Installing_Inkscape) (First party).
- **Linux:** The vendor supports distribution packages, a PPA, and AppImage builds. The `inkscape` command is current; `/usr/bin/inkscape` applies to a distro package, not all distributions. [Vendor guide](https://wiki.inkscape.org/wiki/Installing_Inkscape) (First party).

## Endpoint footprint

An [OpenShot issue about this exact Store ID](https://github.com/OpenShot/openshot-qt/issues/3136) records `C:\Program Files\WindowsApps\25415Inkscape.Inkscape_0.92.4.0_x64__9waqn51p1ttv2\VFS\ProgramFilesX64\Inkscape\inkscape.exe`. The Windows hunt requires `inkscape.exe` **and** the stable `25415Inkscape.Inkscape_` Store package prefix. The recorded build is old; validate the current Store package's family, version, nested VFS layout, and signature. The [vendor installation guide](https://wiki.inkscape.org/wiki/Installing_Inkscape) also explicitly names `inkscape.exe` for portable Windows builds, but the guarded Store hunt is narrower.

The [vendor's Mac debugging guide](https://wiki.inkscape.org/wiki/Debugging_Inkscape) names `/Applications/Inkscape.app/Contents/MacOS/Inkscape` in a historical build. Because packaging has evolved, it is displayed as context and excluded from detections. The [current command-line guide](https://wiki.inkscape.org/wiki/Using_the_Command_Line) names Linux `inkscape`; a historical [project list discussion](https://lists.inkscape.org/hyperkitty/list/inkscape-devel%40lists.inkscape.org/thread/IZ5XEG6HBOHJCIGA442AMSAOC5X6OMZE/) observes `/usr/bin/inkscape` for distro packages. AppImage and custom installations can use other paths. Verify a process with the package manager, binary hash, and version.

## Network telemetry

Core editing is local. Extension downloads, help pages, update checks, and user-opened linked content can create network activity, but no fixed destination exclusive to the desktop executable was verified. Visits to inkscape.org, GitLab, or graphics asset sites do not prove installation. The generated detections contain no standalone network hostname search.

## Signing certificates

A [2026 Inkscape packaging discussion](https://gitlab.com/inkscape/inkscape/-/merge_requests/7213) says Windows installer signing initially uses a self-signed certificate. A [third-party inventory of a 1.4.4 MSI](https://addremoveprograms.com/application/inkscape/) reports signer name **inkscape.org**, but it is a separate installer channel. No current Microsoft Store package leaf subject, fingerprint, serial, or chain was verified, so no signer detector is generated. The Store publisher label **Inkscape** is not itself a cryptographic observation.

## Company and iconography

The [project history](https://wiki.inkscape.org/wiki/InkscapeHistory) dates Inkscape's formation to **2003** by four Sodipodi contributors. It is a distributed open-source project rather than a conventional company with one national incorporation; no single country of origin was established. The project has used [Software Freedom Conservancy](https://alpha.inkscape.org/board/policies/old/InkscapeSponsorshipAgreement.pdf#page=1) for organizational support, which is not the software publisher or code signer. The familiar mountain-and-inkdrop logo and current app icon are available from the [project site](https://inkscape.org/) and Store listing; verify package and signature to distinguish lookalikes.

## Analyst notes

An `inkscape.exe` process under the observed Store package prefix is a strong Windows presence lead for Store ID 9PD9BHGLFC7H, subject to local package verification. The same filename without a path guard can reflect a vendor installer, portable copy, or renamed binary. Mac and Linux inventories are useful for triage, with distribution-specific caveats. SVG documents may embed external references or trigger extension workflows; inspect the process tree and opened file before inferring behavior.

## TPRM intake considerations

**Potential risk.** The editor handles untrusted SVG and imported graphics, and extensions or scripts can execute code with user privileges. Documents may contain proprietary designs, unreleased product imagery, or personal data. Package provenance and update ownership matter because the Store, vendor installer, AppImage, and distro channels can release on different schedules.

**Questions and evidence to request.** Identify the approved distribution and version, patch owner, source of extensions, allowed scripting, file classifications, external asset usage, license obligations for redistributed work, endpoint controls, signer/hash verification, vulnerability response, and process for removing obsolete installs. Confirm whether network access or cloud collaboration tools are enabled outside the base editor.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-10 through 2026-12-10 UTC and associated with the mapped CPE family; checked 2026-12-10T13:14:34Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

No six-month report was verified as describing exploitation or malware abuse of this exact Inkscape desktop product. Generic SVG malware stories do not establish an Inkscape vulnerability.

## Sources

- [Vendor installation options and supported systems](https://wiki.inkscape.org/wiki/Installing_Inkscape) (First party)
- [Vendor-linked exact Microsoft Store ID](https://gitlab.com/inkscape/vectors/general/-/issues/55) (First party)
- [Observed Store package path and executable tied to exact Store ID](https://github.com/OpenShot/openshot-qt/issues/3136) (Third party; older build)
- [Vendor Mac launcher path](https://wiki.inkscape.org/wiki/Debugging_Inkscape) (First party; historical)
- [Current vendor command-line syntax](https://wiki.inkscape.org/wiki/Using_the_Command_Line) (First party)
- [Linux distro launcher path observation](https://lists.inkscape.org/hyperkitty/list/inkscape-devel%40lists.inkscape.org/thread/IZ5XEG6HBOHJCIGA442AMSAOC5X6OMZE/) (First party; older distro context)
- [Inkscape project founding history](https://wiki.inkscape.org/wiki/InkscapeHistory) (First party)
- [Project Windows installer signing discussion](https://gitlab.com/inkscape/inkscape/-/merge_requests/7213) (First party; separate channel)
- [Independent Windows MSI signer name](https://addremoveprograms.com/application/inkscape/) (Third party; separate channel)
- [NVD CPE family search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Inkscape) (Third party)
