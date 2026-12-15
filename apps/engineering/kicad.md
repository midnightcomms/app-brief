---
title: KiCad
slug: kicad
category: engineering
summary: Electronic design automation suite for schematics, printed circuit boards,
  and fabrication outputs.
vendor: The KiCad Developers
website: https://www.kicad.org/
updated: '2026-12-15'
updated_utc: '2026-12-15T20:19:36Z'
supported_os:
- name: Windows
  scope: Official desktop release; Windows paths require separate validation.
  source: https://www.kicad.org/about/kicad/
  source_party: first-party
- name: macOS
  scope: Official Mac release; project-manager and task-triggered CLI paths are scoped below.
  source: https://www.kicad.org/about/kicad/
  source_party: first-party
- name: Linux
  scope: Reviewed Flathub desktop package.
  source: https://flathub.org/apps/org.kicad.KiCad
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: kicad
      role: Main Linux Flatpak process
      source: https://gitlab.com/kicad/code/kicad/-/issues/15022
      source_party: third-party
    paths:
    - value: /app/bin/kicad
      role: Main Linux Flatpak executable image
      source: https://gitlab.com/kicad/code/kicad/-/issues/15022
      source_party: third-party
  macOS:
    processes:
    - value: kicad
      role: KiCad Mac project manager image in a version 10 installation report
      source: https://forum.kicad.info/t/plugins-not-appearing-in-v10-on-macos/71939
      source_party: third-party
    - value: kicad-cli
      role: KiCad command-line export and automation tool; context only
      source: https://docs.kicad.org/10.0/en/cli/cli.html
      source_party: first-party
      detect: false
    paths:
    - value: /Applications/KiCad/KiCad.app/Contents/MacOS/kicad
      role: Mac project manager image reported for a KiCad 10 release build
      source: https://forum.kicad.info/t/plugins-not-appearing-in-v10-on-macos/71939
      source_party: third-party
    - value: /Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli
      role: Vendor-documented Mac CLI path; context only because it runs for explicit tasks
      source: https://docs.kicad.org/10.0/en/cli/cli.html
      source_party: first-party
      detect: false
recent_research:
- title: KiCad Project Archive File Handling Directory Traversal Remote Code Execution
    Vulnerability
  url: https://www.zerodayinitiative.com/advisories/ZDI-26-957/
  published_utc: '2026-11-13'
  scope_note: ZDI advisory for crafted project archive handling; check installed version
    and user interaction.
- title: KiCad Plugin Directory Traversal Remote Code Execution Vulnerability
  url: https://www.zerodayinitiative.com/advisories/ZDI-26-958/
  published_utc: '2026-11-13'
  scope_note: ZDI advisory for malicious plugin package handling; affected 10.0.5
    in the advisory.
---

# KiCad

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=kicad). An exact current NVD CPE for the KiCad Linux Flatpak build was not established in this review; do not match unrelated products or bundled components.

## Application brief

KiCad is a multi-program electronic design automation suite. The project manager opens schematic and PCB editors, manages libraries, and produces Gerber and other manufacturing outputs. Third-party symbols, footprints, plugins, project archives, and design files can all enter an engineering workflow. [Official product](https://www.kicad.org/) (First party); [Flathub package](https://flathub.org/apps/org.kicad.KiCad) (Third party).

## Operating system support

- **Windows:** Official desktop release; Windows paths require separate validation. [Vendor source](https://www.kicad.org/about/kicad/) (first-party).
- **macOS:** Official desktop release; macOS paths require separate validation. [Vendor source](https://www.kicad.org/about/kicad/) (first-party).
- **Linux:** Reviewed Flathub desktop package. [Store source](https://flathub.org/apps/org.kicad.KiCad) (third-party).

## Endpoint footprint

A [KiCad 10 macOS report](https://forum.kicad.info/t/plugins-not-appearing-in-v10-on-macos/71939) identifies the running project manager at `/Applications/KiCad/KiCad.app/Contents/MacOS/kicad` (third-party product-scoped observation). The [KiCad 10 CLI manual](https://docs.kicad.org/10.0/en/cli/cli.html) places `kicad-cli` beside it (first-party; reviewed 2026-12-06T21:22:09Z). The CLI is task-triggered context, not a baseline process. KiCad is a suite and its PCB and schematic editors may have separate images; verify their current bundle paths before adding them to a Mac detection.

A user-submitted crash reproduction in KiCad’s own issue tracker shows `gdb /app/bin/kicad` inside the `org.kicad.KiCad` Flatpak. Another field report observes a separate `/app/bin/pcbnew` board-editor process; this profile only promotes the directly corroborated project-manager image. Validate the package version because project and plugin parsing behavior changes across releases. The reviewed Linux process is `kicad` and its executable path is `/app/bin/kicad`. [Endpoint evidence](https://gitlab.com/kicad/code/kicad/-/issues/15022) (Third party). No Windows or macOS process or path is inferred from this Linux package.

## Network telemetry

Local schematic and PCB editing is primarily file-based. Library downloads, plugin management, or update workflows may create traffic, but no invariant vendor-owned hostname was verified for the Flatpak. The process tree and opened project path are stronger evidence than a generic domain.

## Signing certificates

No product-specific code-signing certificate subject, serial, or fingerprint was established for this Linux Flatpak image. Verify the configured Flathub remote, installed app ID, build revision, and package provenance locally. Publisher display name is **The KiCad Developers** from the [store listing](https://flathub.org/apps/org.kicad.KiCad) (Third party); it is not a cryptographic signer assertion.

## Company and iconography

The KiCad project says its first release was in 1992 and names Jean-Pierre Charras as the original author. Current governance is a technical committee and development team, rather than a single verified commercial publisher. The project’s own site and Flathub listing show the official blue KiCad visual identity.

## Analyst notes

Two November 2026 CVEs concern crafted project archives and plugin packages, so check version and whether suspicious files were opened. A process hit proves the suite was launched, not which design file was parsed or whether an exploit succeeded. Generated KQL, Sigma, and LogScale hunts use only the sourced Linux executable identity. They are presence leads and require endpoint context.

## TPRM intake considerations

**Potential risk.** Engineering files may be confidential intellectual property, and malicious project or plugin packages can execute code in the user context. Ask for approved library and plugin sources, controlled project import, patch version, design export controls, vendor/project security contact, and backup of fabrication artifacts.

**Intake evidence to request.** Confirm the business owner, approved use, installation source and version, data classification, license, update owner, security contact, incident reporting route, and offboarding procedure. Record local Flatpak permissions and user overrides for the deployed build.

## CVEs published in the past six months

**Verified NVD product mentions: at least 3.** These CVEs were published from 2026-06-15 through 2026-12-15 UTC and mention this product explicitly; checked 2026-12-15T20:18:06Z. No current product CPE is mapped, so this is a minimum observed list, not an exhaustive product CVE count. Check the affected edition, OS, and version for each row.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-126972](https://nvd.nist.gov/vuln/detail/CVE-2026-126972) | 2026-11-18 | KiCad plugin package path traversal can execute code after user interaction with a malicious package. | 7.8 (v3.0, HIGH) |
| [CVE-2026-126971](https://nvd.nist.gov/vuln/detail/CVE-2026-126971) | 2026-11-18 | KiCad project archive path traversal can execute code when a user opens a crafted archive. | 7.8 (v3.0, HIGH) |
| [CVE-2026-126970](https://nvd.nist.gov/vuln/detail/CVE-2026-126970) | 2026-11-18 | A crafted Altium SCHLIB file can trigger an out-of-bounds write and code execution when opened in KiCad. | 7.8 (v3.0, HIGH) |

## Threat intelligence and security research

- [KiCad Project Archive File Handling Directory Traversal Remote Code Execution Vulnerability](https://www.zerodayinitiative.com/advisories/ZDI-26-957/) (2026-11-13 UTC; third-party): ZDI advisory for crafted project archive handling; check installed version and user interaction.
- [KiCad Plugin Directory Traversal Remote Code Execution Vulnerability](https://www.zerodayinitiative.com/advisories/ZDI-26-958/) (2026-11-13 UTC; third-party): ZDI advisory for malicious plugin package handling; affected 10.0.5 in the advisory.

## Sources

- [KiCad official site](https://www.kicad.org/) (First party)
- [Flathub product listing and icon](https://flathub.org/apps/org.kicad.KiCad) (Third party)
- [Product and executable evidence](https://gitlab.com/kicad/code/kicad/-/issues/15022) (Third party)
- [NVD CPE keyword search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=kicad) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
- [KiCad history and governance](https://www.kicad.org/about/kicad/) (First party)
