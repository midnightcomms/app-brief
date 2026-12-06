---
title: Krita
slug: krita
category: graphics
summary: Digital painting and illustration studio with layered projects, brushes, plug-ins, and
  importers.
vendor: Krita Foundation
website: https://krita.org/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:19:34Z'
supported_os:
- name: Windows
  scope: Official desktop availability; no executable path for this OS was reviewed here.
  source: https://krita.org/en/download/
  source_party: first-party
- name: macOS
  scope: Official macOS GUI executable path; bundle capitalization and install location can vary by distribution.
  source: https://krita.org/en/download/
  source_party: first-party
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/org.kde.krita
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: krita
      role: Krita macOS GUI executable shown in the official troubleshooting guide
      source: https://docs.krita.org/en/reference_manual/sharing_krita_logs.html
      source_party: first-party
    paths:
    - value: /Applications/krita.app/Contents/MacOS/krita
      role: Krita macOS GUI executable shown in the official troubleshooting guide
      source: https://docs.krita.org/en/reference_manual/sharing_krita_logs.html
      source_party: first-party
  Linux:
    processes:
    - value: krita
      role: Reviewed Flathub launch process
      source: https://github.com/flathub/org.kde.krita/blob/master/org.kde.krita.yaml
      source_party: third-party
    paths:
    - value: /app/bin/krita
      role: Reviewed Flathub launch executable image
      source: https://github.com/flathub/org.kde.krita/blob/master/org.kde.krita.yaml
      source_party: third-party
    - value: ~/.var/app/org.kde.krita/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research:
- title: (0Day) Krita TIF File Parsing Heap-based Buffer Overflow Remote Code Execution Vulnerability
  url: https://www.zerodayinitiative.com/advisories/ZDI-26-1018/
  published_utc: '2026-11-18'
  scope_note: ZDI advisory on crafted TIF input; review installed version and format-handling
    path.
---

# Krita

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Krita). No exact current NVD CPE was returned for the reviewed Krita product search; similar names and dependencies are excluded.

## Application brief

Krita creates raster paintings and illustrations using layered KRA documents, brush engines, filters, animation tools, and import/export plug-ins. User-supplied image files reach multiple format parsers; the reviewed community Flatpak requests host filesystem and network access. [Official product](https://krita.org/) (First party); [exact Flathub listing](https://flathub.org/apps/org.kde.krita) (Third party).

## Operating system support

- **Windows:** Official desktop availability; no executable path for this OS was reviewed here. [Source](https://krita.org/en/download/) (first-party).
- **macOS:** Official macOS GUI executable path; bundle capitalization and install location can vary by distribution. [Source](https://docs.krita.org/en/reference_manual/sharing_krita_logs.html) (First party).
- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/org.kde.krita) (third-party).

## Endpoint footprint

The [Krita manual](https://docs.krita.org/en/reference_manual/sharing_krita_logs.html) tells macOS users to run `krita` at `/Applications/krita.app/Contents/MacOS/krita` for logs and backtraces. Homebrew currently places the same upstream bundle under `/Applications/Krita.app`; case and installation root should be checked on the host rather than assumed identical in telemetry. [Homebrew cask](https://formulae.brew.sh/cask/krita) (Third party).

The reviewed [Flatpak manifest](https://github.com/flathub/org.kde.krita/blob/master/org.kde.krita.yaml) declares `krita` as its launch command. The Linux process inventory includes `krita`, with executable path `/app/bin/krita`. The Flatpak per-app data and configuration root is `~/.var/app/org.kde.krita/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

Painting is primarily local. The Flatpak permits network access, but no product-specific runtime domain was verified for a reliable presence hunt. Correlate connections with process path and user workflow.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **Krita Foundation** [on the package listing](https://flathub.org/apps/org.kde.krita) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

Krita Foundation is the entity used for this brief's founding or project history. The sourced organization year is 2012; country of origin is Netherlands. [History source](https://krita.org/en/about/krita-foundation/) (First party). The [Flathub package page](https://flathub.org/apps/org.kde.krita) (Third party) displays the current application icon; confirm its version and branding against the installed package before using icon appearance as evidence.

## Analyst notes

NVD has recent Krita product mentions but no exact current CPE from the reviewed search. The CVE list is therefore a verified minimum, not a complete count. The reviewed Linux and macOS executable inventories provide presence leads; confirm package provenance, version, and local context before attribution. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Limit untrusted artwork and plug-ins, record asset licensing, protect confidential designs, and verify fixed versions for the November 2026 parser advisories. Review the community-maintained Flatpak supply chain.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**Verified NVD product mentions: at least 9.** These CVEs were published from 2026-06-06 through 2026-12-06 UTC and mention this product explicitly; checked 2026-12-06T18:55:02Z. No current product CPE is mapped, so this is a minimum observed list, not an exhaustive product CVE count. Check the affected edition, OS, and version for each row.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-134043](https://nvd.nist.gov/vuln/detail/CVE-2026-134043) | 2026-11-20 | Krita TIF File Parsing Heap-based Buffer Overflow Remote Code Execution Vulnerability. This vulnerability allows remote attackers to execute arbitrary code on affected installations of Krita. User interaction is required to exploit this vulnerability in that the target must visit a malicious page or open a malicious file. The specific flaw exists within… | 7.8 (v3.0, HIGH) |
| [CVE-2026-134042](https://nvd.nist.gov/vuln/detail/CVE-2026-134042) | 2026-11-20 | Krita HEIC File Parsing Out-Of-Bounds Write Remote Code Execution Vulnerability. This vulnerability allows remote attackers to execute arbitrary code on affected installations of Krita. User interaction is required to exploit this vulnerability in that the target must visit a malicious page or open a malicious file. The issue results from the use of a… | 7.8 (v3.0, HIGH) |
| [CVE-2026-134041](https://nvd.nist.gov/vuln/detail/CVE-2026-134041) | 2026-11-20 | Krita EXR File Parsing Integer Overflow Remote Code Execution Vulnerability. This vulnerability allows remote attackers to execute arbitrary code on affected installations of Krita. User interaction is required to exploit this vulnerability in that the target must visit a malicious page or open a malicious file. The specific flaw exists within the… | 7.8 (v3.0, HIGH) |
| [CVE-2026-134040](https://nvd.nist.gov/vuln/detail/CVE-2026-134040) | 2026-11-20 | Krita HEIC File Parsing Heap-based Buffer Overflow Remote Code Execution Vulnerability. This vulnerability allows remote attackers to execute arbitrary code on affected installations of Krita. User interaction is required to exploit this vulnerability in that the target must visit a malicious page or open a malicious file. The issue results from the use… | 7.8 (v3.0, HIGH) |
| [CVE-2026-134039](https://nvd.nist.gov/vuln/detail/CVE-2026-134039) | 2026-11-20 | Krita TIFF File Parsing Out-Of-Bounds Write Remote Code Execution Vulnerability. This vulnerability allows remote attackers to execute arbitrary code on affected installations of Krita. User interaction is required to exploit this vulnerability in that the target must visit a malicious page or open a malicious file. The specific flaw exists within the… | 7.8 (v3.0, HIGH) |
| [CVE-2026-134038](https://nvd.nist.gov/vuln/detail/CVE-2026-134038) | 2026-11-20 | Krita PSB File Parsing Integer Overflow Remote Code Execution Vulnerability. This vulnerability allows remote attackers to execute arbitrary code on affected installations of Krita. User interaction is required to exploit this vulnerability in that the target must visit a malicious page or open a malicious file. The specific flaw exists within the… | 7.8 (v3.0, HIGH) |
| [CVE-2026-134037](https://nvd.nist.gov/vuln/detail/CVE-2026-134037) | 2026-11-20 | Krita ASL File Parsing Integer Overflow Remote Code Execution Vulnerability. This vulnerability allows remote attackers to execute arbitrary code on affected installations of Krita. User interaction is required to exploit this vulnerability in that the target must visit a malicious page or open a malicious file. The specific flaw exists within the… | 7.8 (v3.0, HIGH) |
| [CVE-2026-134036](https://nvd.nist.gov/vuln/detail/CVE-2026-134036) | 2026-11-20 | Krita ABR File Parsing Heap-based Buffer Overflow Remote Code Execution Vulnerability. This vulnerability allows remote attackers to execute arbitrary code on affected installations of Krita. User interaction is required to exploit this vulnerability in that the target must visit a malicious page or open a malicious file. The specific flaw exists within… | 7.8 (v3.0, HIGH) |
| [CVE-2026-134035](https://nvd.nist.gov/vuln/detail/CVE-2026-134035) | 2026-11-20 | Krita JC2 File Parsing Heap-based Buffer Overflow Remote Code Execution Vulnerability. This vulnerability allows remote attackers to execute arbitrary code on affected installations of Krita. User interaction is required to exploit this vulnerability in that the target must visit a malicious page or open a malicious file. The issue results from the use… | 7.8 (v3.0, HIGH) |

## Threat intelligence and security research

- [(0Day) Krita TIF File Parsing Heap-based Buffer Overflow Remote Code Execution Vulnerability](https://www.zerodayinitiative.com/advisories/ZDI-26-1018/) (2026-11-18 UTC): ZDI advisory on crafted TIF input; review installed version and format-handling path.

## Sources

- [Krita Flathub package and icon](https://flathub.org/apps/org.kde.krita) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/org.kde.krita/blob/master/org.kde.krita.yaml) (Third party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Official platform downloads](https://krita.org/en/download/) (First party)
- [Publisher or project history](https://krita.org/en/about/krita-foundation/) (First party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Krita) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
