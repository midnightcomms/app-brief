---
title: ClamUI
slug: clamui
category: endpoint-security
summary: Linux ClamAV desktop interface for scans, definition updates, quarantine, and security
  audit.
vendor: Linx Systems / ClamUI Contributors
website: https://clamui.com/
updated: '2026-12-06'
updated_utc: '2026-12-06T20:20:13Z'
supported_os:
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/io.github.linx_systems.ClamUI
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: clamui
      role: Reviewed Flathub launch process
      source: https://github.com/flathub/io.github.linx_systems.ClamUI/blob/master/io.github.linx_systems.ClamUI.yml
      source_party: third-party
    - source_party: third-party
      value: clamui-scheduled-scan
      detect: true
      source: https://github.com/flathub/io.github.linx_systems.ClamUI/blob/master/io.github.linx_systems.ClamUI.yml
      role: Distinct native scheduled-scan binary installed in the reviewed Flatpak.
    - source_party: third-party
      value: clamscan
      detect: false
      source: https://clamui.com/docs/installation/
      role: Host ClamAV scanner dependency; generic and not proof of ClamUI.
    - source_party: third-party
      value: freshclam
      detect: false
      source: https://clamui.com/docs/installation/
      role: Host ClamAV definition updater dependency; generic and not proof of ClamUI.
    - source_party: third-party
      value: clamdscan
      detect: false
      source: https://clamui.com/docs/installation/
      role: Optional host ClamAV daemon scanner; generic and not proof of ClamUI.
    paths:
    - value: /app/bin/clamui
      role: Reviewed Flathub launch executable image
      source: https://github.com/flathub/io.github.linx_systems.ClamUI/blob/master/io.github.linx_systems.ClamUI.yml
      source_party: third-party
    - source_party: third-party
      value: /app/bin/clamui-scheduled-scan
      detect: true
      source: https://github.com/flathub/io.github.linx_systems.ClamUI/blob/master/io.github.linx_systems.ClamUI.yml
      role: Native scheduled-scan helper in this exact Flatpak.
    - value: ~/.var/app/io.github.linx_systems.ClamUI/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# ClamUI

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ClamUI). No exact current NVD CPE was returned for the reviewed ClamUI product search; similar names and dependencies are excluded. NVD exact ClamUI product searches returned no CPE/CVE. ClamAV engine, VirusTotal, Rust/Tauri, and WebKitGTK vulnerabilities belong to separate components unless their impact on this build is established.

## Application brief

ClamUI is a Rust/Tauri and WebKitGTK desktop front end for host-installed ClamAV. It orchestrates file, folder, scheduled, and daemon scans; exposes signature-database status, quarantine, a system security audit, and optional VirusTotal checks. The exact io.github.linx_systems.ClamUI Flathub manifest builds the native /app/bin/clamui GUI/CLI and a separate /app/bin/clamui-scheduled-scan image from pinned source commit ffb1444dc51535361ed82a93006824d291f0b7e3. The reviewed store release is 0.6.2. ClamUI does not bundle ClamAV or virus definitions: host clamscan, freshclam, clamd, and clamdscan are independent binaries, not ClamUI installation evidence. [Official product](https://clamui.com/) (First party); [exact Flathub listing](https://flathub.org/apps/io.github.linx_systems.ClamUI) (Third party).

## Operating system support

- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/io.github.linx_systems.ClamUI) (third-party).

## Endpoint footprint

The reviewed [Flatpak manifest](https://github.com/flathub/io.github.linx_systems.ClamUI/blob/master/io.github.linx_systems.ClamUI.yml) declares `clamui` as its launch command. The Linux process inventory includes `clamui`, with executable path `/app/bin/clamui`. The Flatpak per-app data and configuration root is `~/.var/app/io.github.linx_systems.ClamUI/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

Additional sourced paths (context only; excluded from detections):

- **Linux context path:** `~/.var/app/io.github.linx_systems.ClamUI/data/clamui/quarantine/` — Per-user quarantine directory; context only and may contain sensitive files. [Source](https://clamui.com/docs/guides/quarantine/) (First party).

## Network telemetry

The Flatpak grants network access. VirusTotal lookups or uploads are opt-in and can send hashes or files to VirusTotal, with the API key held in a keyring when available. Definition updates use host freshclam and ClamAV update infrastructure; daemon scans can talk to host clamd. Classify those host processes and destinations separately from the ClamUI GUI. Correlate /app/bin/clamui or /app/bin/clamui-scheduled-scan, the exact Flatpak ID, a scan or update action, and host-tool invocation; generic ClamAV network events do not establish this UI.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **ClamUI Contributors** [on the package listing](https://flathub.org/apps/io.github.linx_systems.ClamUI) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

ClamUI is an open-source Linux desktop project published by Linx Systems contributors. Its public repository dates to December 2025, and its GitHub publisher profile self-lists Germany; a registered corporation and incorporation date were not established. The first-party site and exact Flathub listing use a shield icon, while the ClamAV engine belongs to a separate project. The publisher display and icon do not prove code signing. [History source](https://api.github.com/repos/linx-systems/clamui) (Third Party). [Flathub package and icon](https://flathub.org/apps/io.github.linx_systems.ClamUI) (Third party).

## Analyst notes

The public ClamUI repository was created in December 2025. The Linx Systems GitHub profile lists Germany as a current location, but no incorporation record or historical founding-country proof was verified; treat the country as project-attributed, not a legal domicile. The current reviewed manifest compiles Rust/Tauri 0.6.2, whereas older search snippets describe Python 0.4.x or GitHub release 0.5.x; do not mix their process mappings. No verified signing certificate for the Linux Flatpak was established. NVD keyword CPE/CVE searches for ClamUI returned zero product records in the review window. The May 21 GHSA is outside six months and has no CVE. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Confirm the role of host ClamAV and who maintains engine and signature versions; the UI alone provides no scanning engine. Define scan targets, exclusions, quarantine retention, restore approval, and how sensitive files or hashes may be sent to VirusTotal. Inspect the version-matched optional privileged helper and Polkit boundary before allowing protected ClamAV configuration changes. The Flatpak has host filesystem access, a Flatpak host-command interface, secret storage access, and network; assess whether quarantine or logs could expose data. A May 2026 advisory described a quarantine race in old 0.1.7/0.1.8 Python builds; it predates this six-month research window and does not establish exposure in the reviewed 0.6.2 Rust build.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-06 through 2026-12-06 UTC; checked 2026-12-06T20:20:13Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence, security, or malware research story from the reviewed six-month window was verified. This is a research disposition, not a safety verdict.

## Sources

- [ClamUI Flathub package and icon](https://flathub.org/apps/io.github.linx_systems.ClamUI) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/io.github.linx_systems.ClamUI/blob/master/io.github.linx_systems.ClamUI.yml) (Third party)
- [Product-specific executable mapping](https://github.com/flathub/io.github.linx_systems.ClamUI/blob/master/io.github.linx_systems.ClamUI.yml) (Third Party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Platform availability](https://clamui.com/docs/installation/) (First party)
- [Publisher or project history](https://api.github.com/repos/linx-systems/clamui) (Third Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ClamUI) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
