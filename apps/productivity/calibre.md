---
title: calibre
slug: calibre
category: productivity
summary: Cross-platform e-book library manager, reader, converter, metadata editor, and optional content server.
vendor: Kovid Goyal and calibre contributors
website: https://calibre-ebook.com/
updated: '2026-12-10'
updated_utc: '2026-12-10T14:11:34Z'
supported_os:
- name: Linux
  scope: Reviewed Flathub com.calibre_ebook.calibre bundle; paths are derived from its package manifest and calibre post-install integration.
  source: https://flathub.org/api/v2/appstream/com.calibre_ebook.calibre
  source_party: third-party
- name: Windows
  scope: First-party Windows release; no Windows installer process/path pair reviewed in this card.
  source: https://calibre-ebook.com/download
  source_party: first-party
- name: macOS
  scope: First-party macOS release; no Mac bundle process/path pair reviewed in this card.
  source: https://calibre-ebook.com/download
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: calibre
      role: Flathub GUI launch command; require the Flatpak-installed symlink path marker to separate native builds.
      source: https://github.com/flathub/com.calibre_ebook.calibre/blob/master/com.calibre_ebook.calibre.yaml
      source_party: third-party
      command_line_marker: /app/bin/calibre
      require_marker: true
    paths:
    - value: /app/lib/calibre/calibre
      role: Bundled calibre executable; the manifest extracts the upstream distribution into /app/lib/calibre and runs its post-install symlink integration.
      source: https://github.com/flathub/com.calibre_ebook.calibre/blob/master/com.calibre_ebook.calibre.yaml
      source_party: third-party
      detect: false
    - value: /app/bin/calibre
      role: Flatpak command symlink created by calibre_postinstall from its packaged GUI executable; context for guarded process detection.
      source: https://github.com/kovidgoyal/calibre/blob/master/src/calibre/linux.py
      source_party: first-party
      detect: false
    - value: ~/.var/app/com.calibre_ebook.calibre/
      role: Flatpak-scoped configuration and data root; library files may be stored outside it.
      source: https://flathub.org/api/v2/appstream/com.calibre_ebook.calibre
      source_party: third-party
      detect: false
recent_research:
- title: calibre content server OPF cover traversal and XML injection
  url: https://github.com/kovidgoyal/calibre/security/advisories/GHSA-jcjq-mph4-hxr5
  published_utc: '2026-11-06'
  scope_note: Project advisory for authenticated content-server file disclosure and XML output integrity in versions through 9.17.0, fixed in 9.18.0; no CVE assigned in the reviewed record.
- title: calibre content server recipe conversion code execution
  url: https://github.com/kovidgoyal/calibre/security/advisories/GHSA-j83h-w5r3-c5gh
  published_utc: '2026-10-23'
  scope_note: Project advisory for a content-server recipe-format bypass; assess server exposure and installed version. No assigned CVE was verified here.
- title: calibre Python template execution through book metadata
  url: https://github.com/kovidgoyal/calibre/security/advisories/GHSA-2j4m-2q7x-2c47
  published_utc: '2026-06-26'
  scope_note: CVE-2026-53511 affects versions before 9.10.0 when malicious e-book metadata is imported.
---

# calibre

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:calibre-ebook:calibre:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=calibre). NVD dictionary has historical calibre-ebook calibre application CPE entries. Bounded CPE-family CVE queries returned no recent records, while NVD keyword results explicitly name three current calibre CVEs. Version mapping is required.

## Application brief

[calibre](https://calibre-ebook.com/) manages e-book libraries, metadata, conversion, reading, editing, device transfer, and optional network serving. It reads a wide range of e-book and document formats, runs conversion and metadata parsers, and can expose a browser-accessible content server. The [Flathub listing](https://flathub.org/api/v2/appstream/com.calibre_ebook.calibre) identifies the reviewed Linux desktop package **`com.calibre_ebook.calibre`**. File parsers and conversion templates are materially different from a simple document viewer: they have access to local library files and, depending on format and configuration, may execute code or external helpers.

## Operating system support

The [publisher offers Windows, macOS, and Linux](https://calibre-ebook.com/download) builds. This card's endpoint pair covers only the Flathub Linux build. The [Flatpak manifest](https://github.com/flathub/com.calibre_ebook.calibre/blob/master/com.calibre_ebook.calibre.yaml) declares `command: calibre`, places the official distribution under `/app/lib/calibre`, and invokes `calibre_postinstall` against the Flatpak prefix. Native Linux installs, macOS application bundles, and Windows installers have different process paths and are not included in the generated detection.

## Endpoint footprint

The product GUI command is **`calibre`**. The manifest extracts the vendor binary set into **`/app/lib/calibre/`**, while [calibre's own post-install code](https://github.com/kovidgoyal/calibre/blob/master/src/calibre/linux.py) makes `/app/bin/` symlinks for packaged executables, including **`/app/bin/calibre`**. The generated hunt requires the `calibre` process plus the Flatpak command path marker. This path is derived from the package build and symlink logic; confirm argv and image path on a live current revision before relying on a negative result. The Flatpak data root is **`~/.var/app/com.calibre_ebook.calibre/`**, but user libraries can reside elsewhere. Other bundled tools include `calibredb`, `ebook-convert`, `ebook-edit`, `ebook-viewer`, and `calibre-server`; their paths follow the same package layout but this card does not assert they ran from a particular host.


The publisher also distributes **macOS** calibre, but a current Mac bundle process and path were not reviewed. The Linux Flatpak symlink and command marker do not apply to that channel.

## Network telemetry

The optional [content server](https://manual.calibre-ebook.com/server.html) can make libraries available over HTTP to browsers or e-readers; exposure, bind address, authentication, and port depend on configuration. calibre can also fetch metadata, news, plug-ins and updates, and connect to user-selected services. No universal destination establishes product presence. For an exposed server, correlate a `calibre-server` process with listening socket and access logs; for desktop use, correlate the reviewed GUI package with the actual library and network event.

## Signing certificates

The reviewed Flathub publisher label names **Kovid Goyal**, but neither a Linux package certificate leaf nor installed Windows/macOS signer and fingerprint were sampled. The [publisher documents](https://calibre-ebook.com/download) distinct distribution channels. Do not treat the author name as a code-signing subject or create signer-only detections without a local signature sample. Verify Flatpak remote/revision and archive hashes on the deployed endpoint.

## Company and iconography

The [project's about page](https://calibre-ebook.com/about) says calibre began on **31 October 2006** and is developed primarily by **Kovid Goyal**, based in **Mumbai, India**, with many contributors. This is a project origin, not evidence of an incorporated vendor. The Flathub and publisher pages show the familiar stacked-books icon; package ID and developer site are better identity evidence than an icon, because library tools often use book imagery.

## Analyst notes

Treat e-books and metadata as untrusted input. [CVE-2026-53511](https://services.nvd.nist.gov/rest/json/cves/2.0?cveId=CVE-2026-53511) and [CVE-2026-73248](https://services.nvd.nist.gov/rest/json/cves/2.0?cveId=CVE-2026-73248) demonstrate Python template execution paths from crafted files; the content-server disclosures show separate remote authorization and file access risks. A desktop `calibre` process does not prove the content server was enabled. Collect installed version, import history, plugins, library path, server settings, and exposed listeners before attributing a finding.

## TPRM intake considerations

**Potential risk.** The application can ingest third-party publications, run format conversions and plug-ins, and optionally serve collections to the network. Libraries may contain licensed or confidential documents. The risk changes substantially if the content server is enabled, internet-accessible, or configured without authentication.

**Questions and evidence to request.** Identify the business owner, approved e-book sources and licenses, data classification and library locations, content-server need and exposure, authentication and TLS architecture, plug-in allowance, version/patch owner, Flatpak sandbox overrides, content ingestion scanning, backup and retention, and security-contact/advisory response. Inspect exact installed version against both CVEs and unassigned project GHSAs.

## CVEs published in the past six months

**Verified NVD product mentions: at least 3.** These CVEs were published from 2026-06-10 through 2026-12-10 UTC and mention this product explicitly; checked 2026-12-10T14:05:14Z. Product mentions were reviewed alongside the mapped CPE family, so this is a minimum observed list, not an exhaustive product CVE count. Check the affected edition, OS, and version for each row.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-73249](https://nvd.nist.gov/vuln/detail/CVE-2026-73249) | 2026-08-11 | calibre Content Server annotation updates omit a write authorization check before version 9.12.0. | 7.5 (v3.1, HIGH) |
| [CVE-2026-73248](https://nvd.nist.gov/vuln/detail/CVE-2026-73248) | 2026-08-11 | Nested template processing can bypass Python-template restrictions from malicious e-book metadata before version 9.12.0. | 8.5 (v4.0, HIGH) |
| [CVE-2026-53511](https://nvd.nist.gov/vuln/detail/CVE-2026-53511) | 2026-07-07 | Crafted EPUB, OPF or PDF metadata can execute arbitrary Python code through calibre custom-column templates before version 9.10.0. | 8.5 (v4.0, HIGH) |

## Threat intelligence and security research

Recent first-party research includes [“Path traversal in OPF cover resolution enables authenticated remote file disclosure”](https://github.com/kovidgoyal/calibre/security/advisories/GHSA-jcjq-mph4-hxr5) (2026-11-06), [“Authenticated RCE via downloaded_recipe format whitelist bypass”](https://github.com/kovidgoyal/calibre/security/advisories/GHSA-j83h-w5r3-c5gh) (2026-10-23), and [“Arbitrary Code Execution in Template Formatter via Book Metadata”](https://github.com/kovidgoyal/calibre/security/advisories/GHSA-2j4m-2q7x-2c47) (2026-06-26). These are vulnerability disclosures, not proof of exploit activity in this environment. The [full publisher advisory index](https://github.com/kovidgoyal/calibre/security/advisories) has additional content-server and parser findings; assess each against the deployed version and role.

## Sources

- [calibre project history, developer and origin](https://calibre-ebook.com/about) (First party)
- [calibre Windows, macOS and Linux downloads](https://calibre-ebook.com/download) (First party)
- [calibre content server documentation](https://manual.calibre-ebook.com/server.html) (First party)
- [calibre post-install symlink implementation](https://github.com/kovidgoyal/calibre/blob/master/src/calibre/linux.py) (First party)
- [Exact Flathub desktop package, publisher and icon](https://flathub.org/api/v2/appstream/com.calibre_ebook.calibre) (Third party)
- [Flathub manifest and packaged executable layout](https://github.com/flathub/com.calibre_ebook.calibre/blob/master/com.calibre_ebook.calibre.yaml) (Third party)
- [calibre project security advisory index](https://github.com/kovidgoyal/calibre/security/advisories) (First party)
- [NVD calibre CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=calibre) (Third party)
