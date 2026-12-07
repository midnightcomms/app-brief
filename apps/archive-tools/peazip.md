---
title: PeaZip
slug: peazip
category: archive-tools
summary: Cross-platform archive manager that creates, extracts, encrypts, previews, and tests
  archive files.
vendor: Giorgio Tani
website: https://peazip.github.io/
updated: '2026-12-07'
updated_utc: '2026-12-07T01:02:06Z'
supported_os:
- name: Windows
  scope: Official desktop availability; no executable path for this OS was reviewed here.
  source: https://peazip.github.io/
  source_party: first-party
- name: macOS
  scope: Official desktop availability; no executable path for this OS was reviewed here.
  source: https://peazip.github.io/
  source_party: first-party
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/io.github.peazip.PeaZip
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: zstd
      role: Bundled archive backend invoked by PeaZip; generic helper, context only
      source: https://sourceforge.net/p/peazip/tickets/875/
      source_party: third-party
      detect: false
    paths:
    - value: /Applications/peazip.app
      role: PeaZip macOS application bundle in the author's 9.2.0 manual; not an executable image
      source: https://ftp.iij.ad.jp/pub/sourceforge.jp/peazip/78691/peazip_help.pdf
      source_party: first-party
      detect: false
    - value: /Applications/peazip.app/Contents/MacOS/bin/zstd/zstd
      role: Bundled zstd helper path in a macOS support report; context only
      source: https://sourceforge.net/p/peazip/tickets/875/
      source_party: third-party
      detect: false
  Linux:
    processes:
    - value: peazip
      role: Reviewed Flathub launch process
      source: https://github.com/flathub/io.github.peazip.PeaZip/blob/master/io.github.peazip.PeaZip.yml
      source_party: third-party
    - source_party: third-party
      value: pea
      detect: false
      source: https://github.com/flathub/io.github.peazip.PeaZip/blob/master/io.github.peazip.PeaZip.yml
      role: Bundled first-party PEA backend; generic name, use with path or parent process.
    paths:
    - value: /app/peazip/peazip
      role: Reviewed Flathub launch executable image
      source: https://github.com/flathub/io.github.peazip.PeaZip/blob/master/io.github.peazip.PeaZip.yml
      source_party: third-party
    - source_party: third-party
      value: /app/peazip/pea
      detect: true
      source: https://github.com/flathub/io.github.peazip.PeaZip/blob/master/io.github.peazip.PeaZip.yml
      role: Bundled first-party PEA archive backend; full path distinguishes generic pea name.
    - source_party: third-party
      value: /app/bin/peazip
      detect: false
      source: https://github.com/flathub/io.github.peazip.PeaZip/blob/master/io.github.peazip.PeaZip.yml
      role: Generated shell launcher that execs /app/peazip/peazip.
    - value: ~/.var/app/io.github.peazip.PeaZip/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research:
- title: Out-of-bounds write in PeaZip PEA extractor allows code execution via a crafted .pea
    archive
  url: https://secur0.com/en/cna/cve-list/cve-2026-102514-out-of-bounds-write-in-peazip-pea-extractor
  published_utc: '2026-10-01'
  scope_note: CNA research confirms cross-platform PEA helper exposure in versions before 11.3.0;
    the reviewed Linux Flatpak manifest packages 11.5.0.
---

# PeaZip

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:peazip_project:peazip:*:*:*:*:*:*:*:*`, `cpe:2.3:a:peazip:peazip:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=PeaZip). NVD has the product family a:peazip_project:peazip, a:peazip:peazip; match affected versions to the installed Flathub build. NVD lists a:peazip_project:peazip and a:peazip:peazip. Recent records name PeaZip directly but lack these CPE links; maintain OS and version scope on each row.

## Application brief

PeaZip is a Lazarus/Free Pascal file and archive manager that opens many archive formats, previews entries, creates encrypted archives, and invokes bundled archive backends. The reviewed Linux Flatpak builds the native GUI /app/peazip/peazip and the first-party PEA archive helper /app/peazip/pea. The manifest command /app/bin/peazip is a generated shell wrapper that execs the native GUI. Archive parsing, helper execution, and extraction to user-selected locations are the main endpoint behaviors. [Official product](https://peazip.github.io/) (First party); [exact Flathub listing](https://flathub.org/apps/io.github.peazip.PeaZip) (Third party).

## Operating system support

- **Windows:** Official desktop availability; no executable path for this OS was reviewed here. [Source](https://peazip.github.io/) (first-party).
- **macOS:** Official desktop availability; the bundle and optional archive helper below are context only. [Source](https://peazip.github.io/) (first-party).
- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/io.github.peazip.PeaZip) (third-party).

## Endpoint footprint

The reviewed [Flatpak manifest](https://github.com/flathub/io.github.peazip.PeaZip/blob/master/io.github.peazip.PeaZip.yml) declares `peazip` as its launch command. The Linux process inventory includes `peazip`, with executable path `/app/peazip/peazip`. The Flatpak per-app data and configuration root is `~/.var/app/io.github.peazip.PeaZip/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

The author’s [PeaZip 9.2.0 manual](https://ftp.iij.ad.jp/pub/sourceforge.jp/peazip/78691/peazip_help.pdf) (First party) gives `/Applications/peazip.app` as the usual Mac bundle. A [macOS support report](https://sourceforge.net/p/peazip/tickets/875/) (Third party) records a bundled `zstd` helper under `/Applications/peazip.app/Contents/MacOS/bin/zstd/zstd`. That generic backend process is context only; no current main PeaZip Mac executable path has been verified for a detector.

## Network telemetry

The reviewed Flatpak manifest lacks --share=network, so direct sandboxed network access is not expected for its GUI under default permissions. The application’s optional online hash lookup or update links may involve an external browser, portal, or changed permissions; investigate those separately. Presence should be based on the native image and Flatpak identity, not PeaZip site traffic.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **Giorgio Tani** [on the package listing](https://flathub.org/apps/io.github.peazip.PeaZip) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

PeaZip is developed by Giorgio Tani and distributed as an open-source project rather than a verified incorporated vendor. The author dates the project to 2006, and the official legal page places it in Italy. The product logo and pea icon are displayed on the official site and exact Flathub package; they do not independently establish binary provenance. [History source](https://giorgio-tani-software.medium.com/peazips-git-sources-repository-72269bf56234) (First Party). [Flathub package and icon](https://flathub.org/apps/io.github.peazip.PeaZip) (Third party).

## Analyst notes

The project began in 2006 according to the author; the official privacy and terms page identifies Italy. The Flatpak manifest currently packages PeaZip 11.5.0, while all five NVD product-mentioned six-month CVEs describe versions before 11.3.0 or through 11.2.0. Three reported issues are Windows-specific and should not be assigned to the reviewed Linux Flatpak; one PEA extractor issue is cross-platform. CPE-only NVD matching returned zero but missed product-mentioned records. No verified code-signing certificate was established for this Flatpak. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Review exposure to untrusted archives, file extraction and preview behavior, archive password handling, embedded executables, and launch of external helpers. The Flatpak grants host filesystem access, so archive extraction can write outside a narrow application directory. Establish patch cadence for PeaZip and bundled backends, assess whether users may open untrusted .pea files, and record whether non-default scripting settings are enabled.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**Verified NVD product mentions: at least 5.** These CVEs were published from 2026-06-06 through 2026-12-06 UTC and mention this product explicitly; checked 2026-12-06T19:54:41Z. Product mentions were reviewed alongside the mapped CPE family, so this is a minimum observed list, not an exhaustive product CVE count. Check the affected edition, OS, and version for each row.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-140025](https://nvd.nist.gov/vuln/detail/CVE-2026-140025) | 2026-11-30 | Windows PeaZip 10.5.0 before 11.3.0: an archive entry with a trailing dot or space can bypass active-content confirmation; not applicable to the reviewed Linux 11.5.0 Flatpak. | 4.6 (v4.0, MEDIUM) |
| [CVE-2026-104025](https://nvd.nist.gov/vuln/detail/CVE-2026-104025) | 2026-10-15 | Windows PeaZip through 11.2.0: archive preview path traversal can launch an existing local program without warning; not applicable to the reviewed Linux 11.5.0 Flatpak. | 8.4 (v4.0, HIGH) |
| [CVE-2026-104024](https://nvd.nist.gov/vuln/detail/CVE-2026-104024) | 2026-10-15 | Windows PeaZip 10.5.0 through 11.2.0: an incomplete dangerous-extension list lets archive entries open executable content without the expected prompt; not applicable to the reviewed Linux 11.5.0 Flatpak. | 4.6 (v4.0, MEDIUM) |
| [CVE-2026-105050](https://nvd.nist.gov/vuln/detail/CVE-2026-105050) | 2026-10-02 | PeaZip before 11.3.0 with a non-default setting: a crafted archive filename can cause OS command injection; OS scope is unconfirmed and reviewed Flatpak is 11.5.0. | 7.1 (v4.0, HIGH) |
| [CVE-2026-102514](https://nvd.nist.gov/vuln/detail/CVE-2026-102514) | 2026-10-01 | Cross-platform PeaZip through 11.2.0: first-party PEA extractor can write beyond fixed buffers while opening a crafted .pea archive; reviewed Linux Flatpak is 11.5.0. | 8.4 (v4.0, HIGH) |

## Threat intelligence and security research

- [Out-of-bounds write in PeaZip PEA extractor allows code execution via a crafted .pea archive](https://secur0.com/en/cna/cve-list/cve-2026-102514-out-of-bounds-write-in-peazip-pea-extractor) (2026-10-01 UTC): CNA research confirms cross-platform PEA helper exposure in versions before 11.3.0; the reviewed Linux Flatpak manifest packages 11.5.0.

## Sources

- [PeaZip Flathub package and icon](https://flathub.org/apps/io.github.peazip.PeaZip) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/io.github.peazip.PeaZip/blob/master/io.github.peazip.PeaZip.yml) (Third party)
- [Product-specific executable mapping](https://github.com/flathub/io.github.peazip.PeaZip/blob/master/io.github.peazip.PeaZip.yml) (Third Party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Platform availability](https://peazip.github.io/) (First party)
- [Publisher or project history](https://giorgio-tani-software.medium.com/peazips-git-sources-repository-72269bf56234) (First Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=PeaZip) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
