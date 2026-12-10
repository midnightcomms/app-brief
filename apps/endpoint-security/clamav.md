---
title: ClamAV Antivirus Engine
slug: clamav
category: endpoint-security
summary: Open-source malware scanning engine, daemon, and signature updater on Windows, macOS, and Linux.
vendor: ClamAV Project
website: https://www.clamav.net/
updated: '2026-12-10'
updated_utc: '2026-12-10T16:02:42Z'
windows_process_path_guard: true
supported_os:
- name: Windows
  scope: Official Windows installer and portable ZIP provide command-line scanning and updater tools; Linux-only
    on-access monitor is unavailable.
  source: https://docs.clamav.net/faq/faq-win32.html
  source_party: first-party
- name: macOS
  scope: Official universal macOS PKG places the command-line engine under /usr/local/clamav; third-party package
    layouts differ.
  source: https://docs.clamav.net/manual/Installing.html
  source_party: first-party
- name: Linux
  scope: Official DEB/RPM packages and distribution packages offer scanner and updater; clamonacc on-access monitor
    is Linux-only.
  source: https://docs.clamav.net/manual/Installing.html
  source_party: first-party
indicators:
  binaries:
  - value: clamd.exe
    role: Windows ClamAV scanning daemon; requires the installer directory guard.
    source: https://docs.clamav.net/appendix/Terminology.html
    source_party: first-party
  - value: clamscan.exe
    role: Windows standalone scanner; may run briefly during scheduled or manual scans.
    source: https://docs.clamav.net/appendix/Terminology.html
    source_party: first-party
  - value: freshclam.exe
    role: Windows signature updater; distinguish from bundled copies by path.
    source: https://docs.clamav.net/appendix/Terminology.html
    source_party: first-party
  - value: clamdscan.exe
    role: Windows client that submits scan requests to clamd; may run briefly.
    source: https://docs.clamav.net/appendix/Terminology.html
    source_party: first-party
  paths:
  - value: C:\Program Files\ClamAV\
    role: Publisher-documented default Windows installation root; path guard excludes unrelated copies.
    source: https://docs.clamav.net/manual/Usage/Configuration.html
    source_party: first-party
  - value: C:\Program Files\ClamAV\database
    role: Typical signature database directory, context only.
    source: https://docs.clamav.net/manual/Usage/Configuration.html
    source_party: first-party
    detect: false
  - value: C:\ClamAV\db
    role: Alternative documented Windows database search directory; not executable installation proof.
    source: https://docs.clamav.net/manual/Usage/Configuration.html
    source_party: first-party
    detect: false
  domains:
  - value: current.cvd.clamav.net
    role: FreshClam TXT lookup for signature database version; shared by products using ClamAV.
    source: https://docs.clamav.net/faq/faq-troubleshoot.html
    source_party: first-party
  - value: database.clamav.net
    role: FreshClam signature database mirror over HTTPS; shared by ClamAV-based products.
    source: https://docs.clamav.net/faq/faq-troubleshoot.html
    source_party: first-party
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: clamd
      role: Optional long-running scanner daemon; correlate to the official PKG directory.
      source: https://docs.clamav.net/appendix/Terminology.html
      source_party: first-party
    - value: clamscan
      role: On-demand standalone scan process.
      source: https://docs.clamav.net/appendix/Terminology.html
      source_party: first-party
    - value: freshclam
      role: Definition updater process.
      source: https://docs.clamav.net/appendix/Terminology.html
      source_party: first-party
    - value: clamdscan
      role: Client that requests scans from clamd.
      source: https://docs.clamav.net/appendix/Terminology.html
      source_party: first-party
      detect: false
    paths:
    - value: /usr/local/clamav/
      role: Official macOS PKG installation root; use with the listed process names.
      source: https://docs.clamav.net/manual/Installing.html
      source_party: first-party
    - value: /usr/local/clamav/bin/
      role: Official macOS PKG command-line tool directory.
      source: https://docs.clamav.net/manual/Installing.html
      source_party: first-party
      detect: false
    - value: /usr/local/clamav/sbin/
      role: Official macOS PKG service tool directory.
      source: https://docs.clamav.net/manual/Installing.html
      source_party: first-party
      detect: false
    - value: /opt/local/
      role: MacPorts alternative root; package version and installed file list must be checked.
      source: https://docs.clamav.net/manual/Installing/Packages.html
      source_party: first-party
      detect: false
  Linux:
    processes:
    - value: clamd
      role: Optional daemon scanner, not a guarantee of enabled on-access scanning.
      source: https://docs.clamav.net/appendix/Terminology.html
      source_party: first-party
    - value: clamscan
      role: On-demand scanner that may run only during a job.
      source: https://docs.clamav.net/appendix/Terminology.html
      source_party: first-party
    - value: freshclam
      role: Definition update process that may run as a daemon or scheduled job.
      source: https://docs.clamav.net/appendix/Terminology.html
      source_party: first-party
    - value: clamonacc
      role: Linux-only on-access scan monitor; requires clamd and configuration.
      source: https://docs.clamav.net/appendix/Terminology.html
      source_party: first-party
    - value: clamdscan
      role: Client for scanning through clamd.
      source: https://docs.clamav.net/appendix/Terminology.html
      source_party: first-party
      detect: false
    paths:
    - value: /usr/local/
      role: Official ClamAV DEB/RPM installation prefix; verify exact image and package owner.
      source: https://docs.clamav.net/manual/Installing.html
      source_party: first-party
      detect: false
    - value: /usr/local/bin/freshclam
      role: Publisher configuration example names the updater under this prefix.
      source: https://docs.clamav.net/manual/Usage/Configuration.html
      source_party: first-party
    - value: /usr/local/share/clamav/
      role: Common signature database root, not an executable or active protection proof.
      source: https://docs.clamav.net/manual/Signatures.html
      source_party: first-party
      detect: false
recent_research:
- title: ClamAV 1.5.5 & 1.4.7 security patch release
  url: https://blog.clamav.net/2026/11/clamav-155-147-security-patch-release.html
  published_utc: '2026-11-18'
  scope_note: Ten scanner CVE fixes; affected versions and fixed branches are identified per flaw.
- title: ClamAV 1.5.4 and 1.4.6 security patch versions published
  url: https://blog.clamav.net/2026/08/clamav-154-and-146-security-patch.html
  published_utc: '2026-08-07'
  scope_note: Seven ClamAV scanner CVE fixes; the separately mentioned UnRAR CVE was originally published outside
    this six-month window.
- title: ClamAV 1.5.3 and 1.4.5 security patch versions published
  url: https://blog.clamav.net/2026/07/clamav-153-and-145-security-patch.html
  published_utc: '2026-07-01'
  scope_note: Seven scanner CVE fixes, including crafted archive and executable parser failures.
---

# ClamAV Antivirus Engine

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:clamav:clamav:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ClamAV). The ClamAV engine has versioned NVD CPE entries. This family covers the standalone scanner engine, not ClamWin, ClamXAV, ClamUI, or Cisco Secure Endpoint as installed products; those can bundle the engine. The CVE table uses publisher-confirmed advisories because many recent NVD records lack complete CPE configurations.

## Application brief

[ClamAV](https://www.clamav.net/) is an open-source malware inspection engine used directly for command-line scanning and as a component in mail gateways, file servers, and other security products. `clamscan` loads signatures for a standalone scan, `clamd` keeps a multi-threaded scanner available through a local or TCP socket, `clamdscan` sends work to that daemon, and `freshclam` updates signature databases. The [publisher terminology](https://docs.clamav.net/appendix/Terminology.html) distinguishes these components from an endpoint security suite: an installed engine alone does not prove continuous protection, central policy, or alert delivery.

## Operating system support

The [official installation guide](https://docs.clamav.net/manual/Installing.html) covers Windows executable and ZIP distributions, a universal macOS PKG, and Linux DEB/RPM packages. The [Windows FAQ](https://docs.clamav.net/faq/faq-win32.html) says Windows scanning has the engine features of macOS and Linux but excludes the Linux-only `clamonacc` on-access monitor. A Docker image, third-party package, or embedded library is a different installation scope. Confirm the OS-specific package and running configuration rather than inferring an endpoint agent from a downloaded signature file.

## Endpoint footprint

On **Windows**, the publisher documents `C:\Program Files\ClamAV\` as the installer directory and a standard signature database location. The portable ZIP can be extracted elsewhere, so the generated Windows process hunt deliberately covers the documented installer root and can miss portable deployments. On **macOS**, the official PKG uses `/usr/local/clamav/` with `bin` and `sbin` subdirectories; Homebrew and MacPorts use different layouts. On **Linux**, official DEB/RPM builds use `/usr/local/`, while distribution packages may use `/usr` paths. The process list includes `clamd`, `clamscan`, `freshclam`, `clamdscan`, and Linux-only `clamonacc`; not all run continuously. Match an image to its package owner, version, configuration, database freshness, and scan mode. [Installation guide](https://docs.clamav.net/manual/Installing.html) (First party); [component glossary](https://docs.clamav.net/appendix/Terminology.html) (First party).

## Network telemetry

The publisher's [FreshClam troubleshooting guide](https://docs.clamav.net/faq/faq-troubleshoot.html) documents DNS TXT lookups of `current.cvd.clamav.net` and database retrieval from `database.clamav.net`. Those destinations appear in many products that bundle or call ClamAV, so network matches are **shared-component leads**, not proof of a standalone ClamAV installation. `clamd` can listen on a Unix local socket or TCP socket; publisher [scanning guidance](https://docs.clamav.net/manual/Usage/Scanning.html) warns to restrict access because the protocol has no authentication. Determine whether the daemon is locally bound, whether a firewall limits it, and which process initiated signature downloads.

## Signing certificates

The [installation guide](https://docs.clamav.net/manual/Installing.html) describes Cisco Talos GPG signatures for official release archives and a rotating public key. That distribution signature is not a current Windows Authenticode subject, Apple Developer ID, or Linux package signing certificate for every installed build. A full leaf certificate with issuer, serial, fingerprint, and expiry was not established from the reviewed public material. Validate the exact downloaded package signature and local binary provenance; do not use a guessed signer in a detection.

## Company and iconography

The [ClamAV project history](https://blog.clamav.net/2022/05/celebrating-20-years-of-clamav.html) records a first public release by Tomasz Kojm in **2002** and Polish origin. It describes the later Sourcefire stewardship and eventual Cisco Talos ownership. This is an open-source project, not a separately verified incorporated vendor; current product ownership and contracting entity should be confirmed in procurement. The ClamAV clam-shell wordmark and download-page artwork are visual identifiers, not package identity or code-signing evidence. [Official website](https://www.clamav.net/) (First party).

## Analyst notes

Use process and path evidence for presence, then independently test whether `freshclam` successfully updates signatures and whether `clamd` or scheduled scans actually cover the intended files. A package can be installed without active scanning. ClamAV components embedded in ClamWin, ClamXAV, ClamUI, Cisco Secure Endpoint, NAS firmware, or a mail gateway may produce overlapping filenames and traffic. Verify package provenance and the parent product before attribution. The generated Windows path guard prioritizes direct official installer installations; investigate portable copies separately.

## TPRM intake considerations

**Potential risk.** Scanning opens attacker-controlled files in complex archive, document, and executable parsers, and 24 publisher-confirmed CVEs were published during this review window. A network-exposed `clamd` socket has no built-in authentication. Signature-update failure, missed coverage, permissive quarantine paths, and stale engine branches can undermine protection. Mail-gateway or file-server deployment can inspect sensitive customer data and affect service availability.

**Questions and evidence to request.** Record deployed version and package provenance by OS; scan mode and scheduling; `clamd` bind address and access controls; `freshclam` update health and mirror allowlist; signature age; file exclusions and quarantine permissions; parser limit settings; logging, retention, and alert handoff; patch ownership; regression tests for archive handling; and whether another product embeds this engine. Obtain an installed-file list and a version-matched scan-health record, not just a DNS event.

## CVEs published in the past six months

**Publisher advisory CVEs: at least 24.** The publisher's linked advisories assign these CVE IDs in the 2026-06-10 through 2026-12-10 UTC publication window; checked 2026-12-10T16:02:42Z. This list comes from product-scoped publisher advisories rather than a complete NVD CPE association; scores and affected versions come from the advisory when available. Verify the installed version before treating an endpoint as vulnerable. This is a minimum observed list.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-76516](https://blog.clamav.net/2026/11/clamav-155-147-security-patch-release.html) | 2026-11-18 | Crafted XAR archives could exceed configured file-count or scan-size limits. [Vendor confirmation](https://blog.clamav.net/2026/11/clamav-155-147-security-patch-release.html) | 7.5 (v3.1, HIGH) |
| [CVE-2026-76515](https://blog.clamav.net/2026/11/clamav-155-147-security-patch-release.html) | 2026-11-18 | Malformed OLE2 directory chains could exceed the configured scan-time limit. [Vendor confirmation](https://blog.clamav.net/2026/11/clamav-155-147-security-patch-release.html) | 7.5 (v3.1, HIGH) |
| [CVE-2026-76430](https://blog.clamav.net/2026/11/clamav-155-147-security-patch-release.html) | 2026-11-18 | Malformed UPX-packed PE input could cause an out-of-bounds heap write. [Vendor confirmation](https://blog.clamav.net/2026/11/clamav-155-147-security-patch-release.html) | 7.5 (v3.1, HIGH) |
| [CVE-2026-76422](https://blog.clamav.net/2026/11/clamav-155-147-security-patch-release.html) | 2026-11-18 | Crafted debug-log text could be interpreted as a format string, causing memory corruption. [Vendor confirmation](https://blog.clamav.net/2026/11/clamav-155-147-security-patch-release.html) | 7.5 (v3.1, HIGH) |
| [CVE-2026-76421](https://blog.clamav.net/2026/11/clamav-155-147-security-patch-release.html) | 2026-11-18 | Malformed CHM LZX offsets could cause an out-of-bounds heap write. [Vendor confirmation](https://blog.clamav.net/2026/11/clamav-155-147-security-patch-release.html) | 7.5 (v3.1, HIGH) |
| [CVE-2026-76417](https://blog.clamav.net/2026/11/clamav-155-147-security-patch-release.html) | 2026-11-18 | Deep OLE2 property traversal could exhaust the process stack. [Vendor confirmation](https://blog.clamav.net/2026/11/clamav-155-147-security-patch-release.html) | 7.5 (v3.1, HIGH) |
| [CVE-2026-76416](https://blog.clamav.net/2026/11/clamav-155-147-security-patch-release.html) | 2026-11-18 | Malformed InstallShield file tables could pin a scan worker. [Vendor confirmation](https://blog.clamav.net/2026/11/clamav-155-147-security-patch-release.html) | 7.5 (v3.1, HIGH) |
| [CVE-2026-76415](https://blog.clamav.net/2026/11/clamav-155-147-security-patch-release.html) | 2026-11-18 | Malformed yC-packed PE input could read beyond a heap buffer. [Vendor confirmation](https://blog.clamav.net/2026/11/clamav-155-147-security-patch-release.html) | 7.5 (v3.1, HIGH) |
| [CVE-2026-76414](https://blog.clamav.net/2026/11/clamav-155-147-security-patch-release.html) | 2026-11-18 | Cyclic CHM directory data could cause an infinite scan loop. [Vendor confirmation](https://blog.clamav.net/2026/11/clamav-155-147-security-patch-release.html) | 7.5 (v3.1, HIGH) |
| [CVE-2026-76411](https://blog.clamav.net/2026/11/clamav-155-147-security-patch-release.html) | 2026-11-18 | Phishing URL canonicalization could write beyond a stack buffer. [Vendor confirmation](https://blog.clamav.net/2026/11/clamav-155-147-security-patch-release.html) | 7.5 (v3.1, HIGH) |
| [CVE-2026-20348](https://blog.clamav.net/2026/08/clamav-154-and-146-security-patch.html) | 2026-08-07 | XAR table-of-contents size handling could cause excessive allocation or exceed scan limits. [Vendor confirmation](https://blog.clamav.net/2026/08/clamav-154-and-146-security-patch.html) | 7.5 (v3.1, HIGH) |
| [CVE-2026-20347](https://blog.clamav.net/2026/08/clamav-154-and-146-security-patch.html) | 2026-08-07 | Mach-O parser integer overflow and undefined behavior could crash a scanner. [Vendor confirmation](https://blog.clamav.net/2026/08/clamav-154-and-146-security-patch.html) | 7.5 (v3.1, HIGH) |
| [CVE-2026-20346](https://blog.clamav.net/2026/08/clamav-154-and-146-security-patch.html) | 2026-08-07 | PDF hex-string parser underflow could crash a scanner. [Vendor confirmation](https://blog.clamav.net/2026/08/clamav-154-and-146-security-patch.html) | 7.5 (v3.1, HIGH) |
| [CVE-2026-20345](https://blog.clamav.net/2026/08/clamav-154-and-146-security-patch.html) | 2026-08-07 | GPT partition-name indexing could access beyond a stack-allocated entry. [Vendor confirmation](https://blog.clamav.net/2026/08/clamav-154-and-146-security-patch.html) | 7.5 (v3.1, HIGH) |
| [CVE-2026-20339](https://blog.clamav.net/2026/08/clamav-154-and-146-security-patch.html) | 2026-08-07 | PESpin unpacker integer overflow could write beyond an undersized PE rebuild buffer. [Vendor confirmation](https://blog.clamav.net/2026/08/clamav-154-and-146-security-patch.html) | 7.5 (v3.1, HIGH) |
| [CVE-2026-20338](https://blog.clamav.net/2026/08/clamav-154-and-146-security-patch.html) | 2026-08-07 | Malformed ZIP records could trigger an invalid free during catalogue merge. [Vendor confirmation](https://blog.clamav.net/2026/08/clamav-154-and-146-security-patch.html) | 7.5 (v3.1, HIGH) |
| [CVE-2026-20337](https://blog.clamav.net/2026/08/clamav-154-and-146-security-patch.html) | 2026-08-07 | ZIP catalogue capacity tracking could write beyond a heap allocation. [Vendor confirmation](https://blog.clamav.net/2026/08/clamav-154-and-146-security-patch.html) | 7.5 (v3.1, HIGH) |
| [CVE-2026-20244](https://blog.clamav.net/2026/07/clamav-153-and-145-security-patch.html) | 2026-07-01 | A 32-bit DMG parser size-check flaw could crash affected 32-bit builds. [Vendor confirmation](https://blog.clamav.net/2026/07/clamav-153-and-145-security-patch.html) | 7.5 (v3.1, HIGH) |
| [CVE-2026-20243](https://blog.clamav.net/2026/07/clamav-153-and-145-security-patch.html) | 2026-07-01 | ALZ archive size handling could panic or abort the scanner or bypass scan limits. [Vendor confirmation](https://blog.clamav.net/2026/07/clamav-153-and-145-security-patch.html) | 7.5 (v3.1, HIGH) |
| [CVE-2026-20217](https://blog.clamav.net/2026/07/clamav-153-and-145-security-patch.html) | 2026-07-01 | PESpin unpacker cleanup could free a pointer into the scan buffer and crash. [Vendor confirmation](https://blog.clamav.net/2026/07/clamav-153-and-145-security-patch.html) | 7.5 (v3.1, HIGH) |
| [CVE-2026-20216](https://blog.clamav.net/2026/07/clamav-153-and-145-security-patch.html) | 2026-07-01 | InstallShield extraction limit bypass could exhaust temporary storage. [Vendor confirmation](https://blog.clamav.net/2026/07/clamav-153-and-145-security-patch.html) | 7.5 (v3.1, HIGH) |
| [CVE-2026-20215](https://blog.clamav.net/2026/07/clamav-153-and-145-security-patch.html) | 2026-07-01 | 7z substream count overflow could under-allocate parser metadata and write beyond it. [Vendor confirmation](https://blog.clamav.net/2026/07/clamav-153-and-145-security-patch.html) | 7.5 (v3.1, HIGH) |
| [CVE-2026-20214](https://blog.clamav.net/2026/07/clamav-153-and-145-security-patch.html) | 2026-07-01 | FSG unpacker section-array underflow could write out of bounds on malformed PE input. [Vendor confirmation](https://blog.clamav.net/2026/07/clamav-153-and-145-security-patch.html) | 7.5 (v3.1, HIGH) |
| [CVE-2026-20213](https://blog.clamav.net/2026/07/clamav-153-and-145-security-patch.html) | 2026-07-01 | Aspack PE rebuild integer overflow could corrupt heap memory during scanning. [Vendor confirmation](https://blog.clamav.net/2026/07/clamav-153-and-145-security-patch.html) | 7.5 (v3.1, HIGH) |

## Threat intelligence and security research

The [November 2026 security release](https://blog.clamav.net/2026/11/clamav-155-147-security-patch-release.html) documents ten scanner flaws fixed in 1.5.5 and 1.4.7. The [August release](https://blog.clamav.net/2026/08/clamav-154-and-146-security-patch.html) and [July release](https://blog.clamav.net/2026/07/clamav-153-and-145-security-patch.html) document seven each. These publisher security notes are vulnerability research about the application; they do not establish exploitation against a specific organization. Check the affected-version ranges in each release and the installed engine build before prioritizing remediation. The August note also discusses a 2025 UnRAR CVE, which is outside the six-month CVE publication window.

## Sources

- [ClamAV terminology](https://docs.clamav.net/appendix/Terminology.html) (First party; component names and behavior; reviewed 2026-12-10T16:02:42Z)
- [ClamAV installation guide](https://docs.clamav.net/manual/Installing.html) (First party; Windows, macOS, Linux package scopes and paths; reviewed 2026-12-10T16:02:42Z)
- [ClamAV Windows FAQ](https://docs.clamav.net/faq/faq-win32.html) (First party; platform capabilities; reviewed 2026-12-10T16:02:42Z)
- [ClamAV configuration guide](https://docs.clamav.net/manual/Usage/Configuration.html) (First party; Windows and Linux paths; reviewed 2026-12-10T16:02:42Z)
- [FreshClam troubleshooting](https://docs.clamav.net/faq/faq-troubleshoot.html) (First party; update DNS and mirror hostnames; reviewed 2026-12-10T16:02:42Z)
- [ClamAV 20-year project history](https://blog.clamav.net/2022/05/celebrating-20-years-of-clamav.html) (First party; founding and project origin; reviewed 2026-12-10T16:02:42Z)
- [July 2026 security release](https://blog.clamav.net/2026/07/clamav-153-and-145-security-patch.html) (First party; CVE and affected-version evidence; reviewed 2026-12-10T16:02:42Z)
- [August 2026 security release](https://blog.clamav.net/2026/08/clamav-154-and-146-security-patch.html) (First party; CVE and affected-version evidence; reviewed 2026-12-10T16:02:42Z)
- [November 2026 security release](https://blog.clamav.net/2026/11/clamav-155-147-security-patch-release.html) (First party; CVE and affected-version evidence; reviewed 2026-12-10T16:02:42Z)
- [NVD ClamAV CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ClamAV) (Third party; product family identity; reviewed 2026-12-10T16:02:42Z)
- [NVD ClamAV CVE query](https://services.nvd.nist.gov/rest/json/cves/2.0?keywordSearch=ClamAV&resultsPerPage=2000) (Third party; publication dates and CVSS 3.1 scores; reviewed 2026-12-10T16:02:42Z)
