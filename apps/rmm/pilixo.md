---
title: Pilixo Connector
slug: pilixo
vendor: Pilixo Corporation
website: https://www.pilixo.com/
summary: Historical Windows connector for Pilixo's cloud-managed remote support and endpoint services, installed under the Pilixo program directory.
category: rmm
updated: '2026-12-10'
updated_utc: '2026-12-10T13:26:19Z'
supported_os:
- name: Windows
  scope: Native Pilixo Connector 1.0.11.1 installation; no current support lifecycle was established.
  source: https://www.advanceduninstaller.com/Pilixo-Connector-c8d10b632d3cf7f8b15718dd49f2efee-application.htm
  source_party: third-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: Mascarpone.exe
    role: Pilixo Connector 1.0.11.1 main Windows executable in the Pilixo folder.
    source: https://www.advanceduninstaller.com/Pilixo-Connector-c8d10b632d3cf7f8b15718dd49f2efee-application.htm
    source_party: third-party
  - value: connector.exe
    role: Pilixo Connector component; generic basename requires the guarded Pilixo install directory.
    source: https://www.advanceduninstaller.com/Pilixo-Connector-c8d10b632d3cf7f8b15718dd49f2efee-application.htm
    source_party: third-party
  - value: connector.ui.exe
    role: Pilixo Connector user-interface component under the Pilixo install directory.
    source: https://www.advanceduninstaller.com/Pilixo-Connector-c8d10b632d3cf7f8b15718dd49f2efee-application.htm
    source_party: third-party
  - value: connector.wss.exe
    role: Pilixo Connector component observed in the version 1.0.11.1 installed-file inventory.
    source: https://www.advanceduninstaller.com/Pilixo-Connector-c8d10b632d3cf7f8b15718dd49f2efee-application.htm
    source_party: third-party
  - value: launcher.temp.exe
    role: Pilixo Connector uninstaller/launcher component; not standalone proof of a running remote session.
    source: https://www.advanceduninstaller.com/Pilixo-Connector-c8d10b632d3cf7f8b15718dd49f2efee-application.htm
    source_party: third-party
    detect: false
  - value: remote.install.exe
    role: Observed package helper; installation artifact rather than a stable remote-control agent identity.
    source: https://www.advanceduninstaller.com/Pilixo-Connector-c8d10b632d3cf7f8b15718dd49f2efee-application.htm
    source_party: third-party
    detect: false
  - value: Bodi32.exe
    role: Bundled Pilixo Bodi component, a related monitoring product; not used alone to identify Connector.
    source: https://www.advanceduninstaller.com/Pilixo-Connector-c8d10b632d3cf7f8b15718dd49f2efee-application.htm
    source_party: third-party
    detect: false
  - value: rdp.exe
    role: Source-listed generic executable without an independently established Pilixo package path or version.
    source: https://lolrmm.io/tools/pilixo/
    source_party: third-party
    detect: false
  paths:
  - value: C:\Program Files\Pilixo\
    role: Version 1.0.11.1 Pilixo Connector install and launcher directory; required to scope generic component names.
    source: https://www.advanceduninstaller.com/Pilixo-Connector-c8d10b632d3cf7f8b15718dd49f2efee-application.htm
    source_party: third-party
  domains:
  - value: pilixo.com
    role: Historical publisher/product website, not a confirmed connector relay hostname.
    source: https://www.advanceduninstaller.com/Pilixo-Connector-c8d10b632d3cf7f8b15718dd49f2efee-application.htm
    source_party: third-party
    detect: false
  - value: download.pilixo.com
    role: Source-listed download host; exact agent update behavior was not independently verified.
    source: https://lolrmm.io/tools/pilixo/
    source_party: third-party
    detect: false
  certificates: []
recent_research: []
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Pilixo
  scope_note: No exact Pilixo Connector or Remo application CPE was returned; unrelated products with similar names are excluded.
cve_snapshot:
  checked_utc: '2026-12-10T13:26:19Z'
  window_start_utc: '2026-06-10'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
---

# Pilixo Connector

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Pilixo). No exact Pilixo Connector or Remo application CPE was returned; unrelated products with similar names are excluded.

## Application brief

Pilixo operated a cloud platform for managed endpoints and remote support. Its Remo service offered browser-launched remote control, while the endpoint-side [Pilixo Connector 1.0.11.1 inventory](https://www.advanceduninstaller.com/Pilixo-Connector-c8d10b632d3cf7f8b15718dd49f2efee-application.htm) documents a resident Windows package. [Industry coverage](https://www.channele2e.com/news/pilixo-names-new-ceo-preps-msp-remote-control-push) distinguishes Remo remote control, Bodi monitoring, and Replay troubleshooting. This brief uses the installed Connector for endpoint presence; a Pilixo web session or Bodi component alone should not be counted as the Connector.

## Endpoint footprint

An independent [Windows installed-file census](https://www.advanceduninstaller.com/Pilixo-Connector-c8d10b632d3cf7f8b15718dd49f2efee-application.htm) places Connector 1.0.11.1 under `C:\Program Files\Pilixo\`. It names `Mascarpone.exe` as the main executable and lists `connector.exe`, `connector.ui.exe`, and `connector.wss.exe`; these are the detection names, guarded by the Pilixo install path because several are generic. The same package lists `launcher.temp.exe` for uninstall and `remote.install.exe` and `Bodi32.exe` as helpers or related components. LOLRMM's generic `rdp.exe` lead was not corroborated as an installed Pilixo process and is reference-only. Version and hash should be checked before equating these 2016 files with any later Pilixo package.

## Operating system support

- **Windows:** Native Connector 1.0.11.1 with a verified package inventory and program directory ([installed-file census](https://www.advanceduninstaller.com/Pilixo-Connector-c8d10b632d3cf7f8b15718dd49f2efee-application.htm); third party).

The company marketed other Mac-oriented offerings, but no product-specific macOS or Linux Pilixo Connector endpoint package, process, or path was independently established. Browser access is not desktop-agent evidence.

## Network telemetry

The `pilixo.com` website and source-listed `download.pilixo.com` are historical business or download leads. The reviewed sources did not establish a stable Connector control or relay hostname or port, so no network-only detection is issued. In an investigation, resolve remote destinations from the guarded Connector process and confirm they belong to the approved Pilixo deployment. A visit to the publisher website or a generic RDP process does not establish the Connector.

## Signing certificates

A [historical signed-file inventory](https://www.herdprotect.com/signer-pilixo-limited-0bf866450030d4e6c6a5f8caeff2dfcd.aspx) attributes sampled `connector.exe` and `launcher.temp.exe` binaries to **Pilixo Limited**, a Dublin, Ireland entity, and lists a DigiCert-issued code-signing certificate valid in 2016–2018. The installed-file census names **Pilixo Corporation** as product publisher. These are related historical corporate and signer names, not proof that all Connector files share the same certificate. Check the exact observed binary's signature and chain.

## Company and iconography

Pilixo's [company profile](https://www.linkedin.com/company/pilixo) gives a **2013** founding year, United States headquarters in Coral Springs, Florida, and an Ireland office. A [Florida corporate record](https://search.sunbiz.org/Inquiry/CorporationSearch/SearchResultDetail?aggregateId=forp-f13000005222-32d36e77-07a8-4d90-b9f4-f451bb378633&directionType=Initial&inquirytype=EntityName&listNameOrder=PILIUSA+L140001819310&searchNameOrder=PILIXO+F130000052220&searchTerm=PILIUSA+LLC) records Pilixo Corporation as a Delaware corporation registered in Florida in December 2013; that filing is evidence of existence, not an independent incorporation date. The Irish Pilixo Limited signer should be retained separately. The Connector inventory displays a Pilixo Connector image, but no reusable high-resolution icon was verified.

## Analyst notes

Match `Mascarpone.exe` and `connector.*.exe` with `C:\Program Files\Pilixo\`, product metadata, hash, and signed publisher. A generic `connector.exe` or `rdp.exe` elsewhere can be unrelated. Determine which Pilixo service was licensed, which technician account accessed the endpoint, whether unattended remote control was enabled, and whether Replay or Bodi data was collected. Because the evidence is historical, verify support status and whether the host should still be running.

## TPRM intake considerations

Remote control, endpoint monitoring, and replay create access and data-collection risk. The intake should distinguish which Pilixo modules are actually deployed and who can administer them. Ask for current operator and support status, tenant and technician authentication, consent for remote sessions, recording and monitoring scope, logs, retention, data location, and offboarding. A legacy 1.0.11.1 connector should not be approved solely because a historical signature exists.

**Intake evidence requests**

- Supply current product/module list, exact installers, version hashes, code-signing chain, and update owner.
- Demonstrate MFA, least-privilege technicians, session consent, remote-control logs, and emergency access.
- Document Bodi and Replay data collected, retention, export, deletion, and access approvals.
- Provide current control and update hostnames, ports, relay locations, and connector removal procedure.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T13:26:19Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No article in the preceding six months was independently verified as describing abuse of this exact Pilixo Connector build. Generic RDP abuse coverage and similarly named products are not attributed to Pilixo.

## Sources and credits

- [Pilixo Connector 1.0.11.1 installed-file inventory](https://www.advanceduninstaller.com/Pilixo-Connector-c8d10b632d3cf7f8b15718dd49f2efee-application.htm) (Third party)
- [Pilixo Limited signing-certificate inventory](https://www.herdprotect.com/signer-pilixo-limited-0bf866450030d4e6c6a5f8caeff2dfcd.aspx) (Third party)
- [Pilixo company profile and founding claim](https://www.linkedin.com/company/pilixo) (First party)
- [Pilixo modules and remote-control industry coverage](https://www.channele2e.com/news/pilixo-names-new-ceo-preps-msp-remote-control-push) (Third party)
- [LOLRMM Pilixo source lead](https://lolrmm.io/tools/pilixo/) (Third party)
