---
title: LG Uplus Neturo
slug: neturo
vendor: LG Uplus Corp.
website: https://www.lguplus.com/
summary: Historical South Korean Windows remote-control host with a Neturo service installed under LG Dacom or LG Uplus directories.
category: rmm
updated: '2026-12-10'
updated_utc: '2026-12-10T13:18:36Z'
supported_os:
- name: Windows
  scope: Historical Neturo/U+ Remote Control host and service; no supported current release was established.
  source: https://it.donga.com/2472/
  source_party: third-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: ntrNTService.exe
    role: Windows NeturoNTService in LG Dacom and LG Uplus Neturo installed directories; path required for attribution.
    source: https://www.processchecker.com/file/ntrNTService.exe.html
    source_party: third-party
  - value: neturo.exe
    role: Source-listed user-facing executable without an independently verified build or installed path.
    source: https://lolrmm.io/tools/neturo/
    source_party: third-party
    detect: false
  paths:
  - value: C:\Program Files\LGDacom\Neturo\
    role: Historical LG Dacom-branded service directory observed with ntrNTService.exe.
    source: https://www.processlibrary.com/en/directory/files/ntrntservice/419821/
    source_party: third-party
  - value: C:\Program Files\LGU+\Neturo\
    role: Historical LG Uplus-branded service directory observed with ntrNTService.exe.
    source: https://www.processchecker.com/file/ntrNTService.exe.html
    source_party: third-party
  - value: C:\Program Files (x86)\LGU+\Neturo\
    role: Historical 32-bit LG Uplus service directory observed in sample inventory.
    source: https://www.processchecker.com/file/ntrNTService.exe.html
    source_party: third-party
  domains:
  - value: neturo.uplus.co.kr
    role: Historical Neturo portal named in a Korean remote-control review; service availability and endpoint relay role unverified.
    source: https://it.donga.com/2472/
    source_party: third-party
    detect: false
  certificates: []
recent_research: []
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Neturo
  scope_note: No exact NVD CPE for LG Uplus Neturo was returned; generic NTR support software is a different product scope.
cve_snapshot:
  checked_utc: '2026-12-10T13:18:36Z'
  window_start_utc: '2026-06-10'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
---

# LG Uplus Neturo

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Neturo). No exact NVD CPE for LG Uplus Neturo was returned; generic NTR support software is a different product scope.

## Application brief

Neturo, later marketed as U+ Remote Control, let a user reach and operate a registered Windows PC over the internet. An [independent Korean product walkthrough](https://it.donga.com/2472/) describes installing the controller on the PC to be accessed, using a login, leaving the host waiting for remote connections, and transferring files. It identifies the old `neturo.uplus.co.kr` portal and the LG Uplus branding. The [independent process inventory](https://www.processchecker.com/file/ntrNTService.exe.html) ties the installed Neturo service to LG Dacom and LG Uplus folders. This is a historical remote-control product, not every NTR technology component that shares a service filename.

## Endpoint footprint

`ntrNTService.exe` has been observed at `C:\Program Files\LGDacom\Neturo\`, `C:\Program Files\LGU+\Neturo\`, and `C:\Program Files (x86)\LGU+\Neturo\` in a [file census](https://www.processchecker.com/file/ntrNTService.exe.html). A [separate process library](https://www.processlibrary.com/en/directory/files/ntrntservice/419821/) corroborates the LG Dacom path. A [Korean service log](https://windowexe.tistory.com/535) names the `NeturoNTService` Windows service and LG Uplus path. The executable basename alone is shared with other NTR-derived products; the generated Windows process search requires an LG Neturo folder. LOLRMM also lists `neturo.exe`, but its exact package and path were not independently verified, so it is reference-only. No product-scoped macOS or Linux Neturo host was established.

## Operating system support

- **Windows:** Historical remote-control host and service ([product walkthrough](https://it.donga.com/2472/); third party).

## Network telemetry

`neturo.uplus.co.kr` appears as the historical product portal in the [independent walkthrough](https://it.donga.com/2472/). Its current status, relay IPs and protocol mapping were not established. The portal is context only; a DNS lookup or web visit does not prove the Neturo host service was installed. For presence, combine the Neturo service path, service start record, hash and signed publisher with any network activity.

## Signing certificates

The [LOLRMM sample record](https://lolrmm.io/tools/neturo/) reports **LG Uplus Corp.** as signer for one Neturo-related file hash and gives a SHA-1 thumbprint. That record does not identify the installed `ntrNTService.exe` build or a current leaf certificate. Treat LG Uplus as a sample-scoped signer lead; validate the observed binary's Authenticode subject and certificate chain before trusting it.

## Company and iconography

[LG Uplus corporate history](https://www.lguplus.com/about/en/corporation/history) and its [company financial statement](https://image.uplus.co.kr/images/pe/down/pdf/LG_Uplus_FY15_YE_Non-Consolidated_final.pdf#page=12) date the corporation to **1996** in **South Korea**. LG Dacom merged into the company in 2010, explaining the two historical directory brands. The Korean walkthrough shows Neturo/U+ remote-control branding; the LG U+ mark belongs to the telecom publisher, not a separate Neturo company. A distinct downloadable product icon was not verified for reuse.

## Analyst notes

Investigate the `NeturoNTService` service with its full image path; do not hunt `ntrNTService.exe` without directory or version context. Determine whether the service is actively running, which account owns the Neturo login, whether unattended access was enabled, and whether file transfers occurred. The historical service may persist after the public product changed or ended. Correlate installed package, hash, Authenticode subject, portal activity and approval ticket.

## TPRM intake considerations

Neturo historically enabled remote control and file transfer through an account-managed service. A new intake should require evidence of a currently supported release, legal operator, update channel, technician or user MFA, access termination, session logs, encryption and relay geography. If support and account controls cannot be demonstrated, legacy hosts should be retired and credentials revoked.

**Intake evidence requests**

- Supply current vendor contract, exact host installer/version, hashes, Authenticode chain and end-of-support date.
- Document account ownership, MFA, unattended access, consent, file transfer and audit export.
- Map connection domains, ports, relays, encryption, data residency and retention.
- Show removal of all LG Dacom/LG Uplus Neturo service variants during offboarding.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T13:18:36Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No LG Uplus Neturo-specific malware or security-research article from the preceding six months was independently verified. General LG Uplus security coverage does not establish a Neturo endpoint finding.

## Sources and credits

- [Korean Neturo/U+ Remote Control walkthrough](https://it.donga.com/2472/) (Third party)
- [Neturo service and LG-branded path observations](https://www.processchecker.com/file/ntrNTService.exe.html) (Third party)
- [LG Uplus corporate history](https://www.lguplus.com/about/en/corporation/history) (First party)
- [LOLRMM Neturo source lead and signer observation](https://lolrmm.io/tools/neturo/) (Third party)
