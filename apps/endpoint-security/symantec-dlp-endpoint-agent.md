---
title: Symantec DLP Endpoint Agent
slug: symantec-dlp-endpoint-agent
category: endpoint-security
summary: Broadcom Symantec endpoint DLP agent for content inspection and policy enforcement.
vendor: Symantec
website: https://www.broadcom.com/products/cybersecurity/information-protection/data-loss-prevention
supported_os:
- name: Windows
  scope: DLP Endpoint Prevent/Discover agent, distinct from Enforce Server.
  source: https://knowledge.broadcom.com/external/article?articleId=160045
  source_party: first-party
- name: macOS
  scope: DLP Endpoint Agent requiring Full Disk Access and MDM approvals.
  source: https://knowledge.broadcom.com/external/article?articleId=176368
  source_party: first-party
indicators:
  binaries:
  - value: edpa.exe
    role: Primary Windows DLP inspection service
    source: https://knowledge.broadcom.com/external/article?articleId=160045
    source_party: first-party
  - value: wdp.exe
    role: Windows DLP watchdog
    source: https://knowledge.broadcom.com/external/article?articleId=160045
    source_party: first-party
  - value: cui.exe
    role: Optional Windows user interface
    source: https://knowledge.broadcom.com/external/article?articleId=160045
    source_party: first-party
    detect: false
  - value: cuil.exe
    role: Optional UI launcher
    source: https://knowledge.broadcom.com/external/article?articleId=160045
    source_party: first-party
    detect: false
  - value: kvoop.exe
    role: Optional content extractor
    source: https://knowledge.broadcom.com/external/article?articleId=160045
    source_party: first-party
    detect: false
  - value: brkrprcs.exe
    role: Optional broker process
    source: https://knowledge.broadcom.com/external/article?articleId=160045
    source_party: first-party
    detect: false
  - value: brkrprcs64.exe
    role: Optional 64-bit broker process
    source: https://knowledge.broadcom.com/external/article?articleId=160045
    source_party: first-party
    detect: false
  - value: prcs32.exe
    role: Optional 32-bit process helper
    source: https://knowledge.broadcom.com/external/article?articleId=160045
    source_party: first-party
    detect: false
  - value: Auth.exe
    role: Optional authentication helper
    source: https://knowledge.broadcom.com/external/article?articleId=160045
    source_party: first-party
    detect: false
  - value: ludp.exe
    role: 16.1-and-earlier update helper
    source: https://knowledge.broadcom.com/external/article?articleId=160045
    source_party: first-party
    detect: false
  - value: luce.exe
    role: 25.1-and-later update helper
    source: https://knowledge.broadcom.com/external/article?articleId=160045
    source_party: first-party
    detect: false
  - value: plgh.exe
    role: Optional plugin host
    source: https://knowledge.broadcom.com/external/article?articleId=160045
    source_party: first-party
    detect: false
  - value: prcsinfo.exe
    role: Optional process-info helper
    source: https://knowledge.broadcom.com/external/article?articleId=160045
    source_party: first-party
    detect: false
  - value: OfficeOpenXMLContentExtractor.exe
    role: Optional OOXML extractor
    source: https://knowledge.broadcom.com/external/article?articleId=160045
    source_party: first-party
    detect: false
  - value: userOps.exe
    role: Optional user operations helper
    source: https://knowledge.broadcom.com/external/article?articleId=160045
    source_party: first-party
    detect: false
  - value: ate.exe
    role: Optional text extractor
    source: https://knowledge.broadcom.com/external/article?articleId=160045
    source_party: first-party
    detect: false
  - value: extract_kvoop.exe
    role: Optional extractor
    source: https://knowledge.broadcom.com/external/article?articleId=160045
    source_party: first-party
    detect: false
  - value: filter_kvoop.exe
    role: Optional filter
    source: https://knowledge.broadcom.com/external/article?articleId=160045
    source_party: first-party
    detect: false
  - value: createdump.exe
    role: Diagnostic dump helper
    source: https://knowledge.broadcom.com/external/article?articleId=160045
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files\Manufacturer\Endpoint Agent\
    role: Windows DLP agent directory
    source: https://knowledge.broadcom.com/external/article?articleId=160045
    source_party: first-party
  - value: C:\Program Files\Manufacturer\Endpoint Agent\temp\buffer\
    role: Temporary inspected-file copy; context only
    source: https://knowledge.broadcom.com/external/article/441000/symantec-data-loss-prevention-antivirus.html
    source_party: first-party
    detect: false
  domains: []
  certificates: []
windows_process_path_guard: true
platform_indicators:
  macOS:
    processes:
    - value: edpa
      role: Primary macOS DLP inspection daemon
      source: https://knowledge.broadcom.com/external/article?articleId=160045
      source_party: first-party
    - value: wdp
      role: macOS watchdog
      source: https://knowledge.broadcom.com/external/article?articleId=160045
      source_party: first-party
    - value: CUI
      role: Optional UI
      source: https://knowledge.broadcom.com/external/article?articleId=160045
      source_party: first-party
      detect: false
    - value: kvoop
      role: Optional extractor
      source: https://knowledge.broadcom.com/external/article?articleId=160045
      source_party: first-party
      detect: false
    - value: Symantec
      role: Optional app process
      source: https://knowledge.broadcom.com/external/article?articleId=160045
      source_party: first-party
      detect: false
    - value: OfficeOpenXMLContentExtractor
      role: Optional OOXML extractor
      source: https://knowledge.broadcom.com/external/article?articleId=160045
      source_party: first-party
      detect: false
    - value: OOXMLHostApp
      role: Optional OOXML host
      source: https://knowledge.broadcom.com/external/article?articleId=160045
      source_party: first-party
      detect: false
    - value: brkrprcs
      role: Optional broker
      source: https://knowledge.broadcom.com/external/article?articleId=160045
      source_party: first-party
      detect: false
    - value: FFbrkr
      role: Optional Firefox broker
      source: https://knowledge.broadcom.com/external/article?articleId=160045
      source_party: first-party
      detect: false
    - value: EdgeBrkr
      role: Optional Edge broker
      source: https://knowledge.broadcom.com/external/article?articleId=160045
      source_party: first-party
      detect: false
    - value: start_agent
      role: Optional startup helper
      source: https://knowledge.broadcom.com/external/article?articleId=160045
      source_party: first-party
      detect: false
    - value: ludp
      role: 16.1-and-earlier updater
      source: https://knowledge.broadcom.com/external/article?articleId=160045
      source_party: first-party
      detect: false
    - value: luce
      role: 25.1-and-later updater
      source: https://knowledge.broadcom.com/external/article?articleId=160045
      source_party: first-party
      detect: false
    - value: SEHA
      role: Optional helper
      source: https://knowledge.broadcom.com/external/article?articleId=160045
      source_party: first-party
      detect: false
    paths:
    - value: /Library/Manufacturer/Endpoint Agent/edpa
      role: Primary macOS DLP daemon image
      source: https://knowledge.broadcom.com/external/article?articleId=176368
      source_party: first-party
    - value: /Library/Manufacturer/Endpoint Agent/
      role: macOS installation directory
      source: https://knowledge.broadcom.com/external/article?articleId=160045
      source_party: first-party
      detect: false
recent_research: []
updated: '2026-12-22'
updated_utc: '2026-12-22T22:23:02Z'
---

# Symantec DLP Endpoint Agent

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:symantec:data_loss_prevention:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Symantec%20Data%20Loss%20Prevention). The symantec:data_loss_prevention CPE is for the wider DLP suite, including Enforce Server and endpoint components; it does not identify the endpoint agent alone. No agent-only six-month count is asserted.

## Application brief

[Symantec Data Loss Prevention](https://www.broadcom.com/products/cybersecurity/information-protection/data-loss-prevention) installs an endpoint agent to inspect data use and enforce configured DLP controls. This brief concerns Endpoint Prevent/Discover components on workstations, separate from the DLP Enforce Server and separate from Symantec Endpoint Protection antivirus. [Broadcom's exclusion inventory](https://knowledge.broadcom.com/external/article?articleId=160045) names the endpoint processes and warns that optional components depend on configuration.

## Endpoint footprint

The primary Windows images are `edpa.exe` (DLP inspection) and `wdp.exe` (watchdog) under `C:\Program Files\Manufacturer\Endpoint Agent\`. Broadcom also lists the optional helpers `cui.exe`, `cuil.exe`, `kvoop.exe`, `brkrprcs.exe`, `brkrprcs64.exe`, `prcs32.exe`, `Auth.exe`, `ludp.exe` on 16.1 and earlier, `luce.exe` on 25.1 and later, `plgh.exe`, `prcsinfo.exe`, `OfficeOpenXMLContentExtractor.exe`, `userOps.exe`, `ate.exe`, `extract_kvoop.exe`, `filter_kvoop.exe`, and `createdump.exe`. They are listed as context and excluded from presence detections because several names are generic or feature-specific. [Broadcom's buffer explanation](https://knowledge.broadcom.com/external/article/441000/symantec-data-loss-prevention-antivirus.html) explains that `temp\buffer` may contain temporary copies of files being inspected, including malware already present elsewhere; do not misclassify every detection there as an infected agent.

The primary macOS names are `edpa` and `wdp` under `/Library/Manufacturer/Endpoint Agent/`; [Broadcom's MDM profile](https://knowledge.broadcom.com/external/article?articleId=176368) supplies the exact `/Library/Manufacturer/Endpoint Agent/edpa` image path. Optional macOS components in the [publisher list](https://knowledge.broadcom.com/external/article?articleId=160045) include `CUI`, `kvoop`, `Symantec`, `OfficeOpenXMLContentExtractor`, `OOXMLHostApp`, `brkrprcs`, `FFbrkr`, `EdgeBrkr`, `start_agent`, `ludp`/`luce`, and `SEHA`; these are context only. No Linux DLP Endpoint agent package was verified.

## Network telemetry

The agent communicates with the organization's configured DLP Endpoint Server to receive policies and send incidents. [Broadcom's DLP requirements](https://knowledge.broadcom.com/external/article?articleId=176368) describe the server and agent relationship. There is no single public vendor destination that proves installation; correlate `edpa` with its configured server, tenant or Enforce environment, policy version, and device enrollment. The broad Symantec brand domain is not a detector.

## Signing certificates

An [independent Windows file inspection](https://www.freefixer.com/library/file/edpa.exe-189737/) reports the historical `Symantec Corporation` Authenticode subject for `edpa.exe` version 12.5.1000.01038. For macOS, [Broadcom's MDM guidance](https://knowledge.broadcom.com/external/article?articleId=176368) records legacy Symantec Team ID `9PTGMPNXZ2` and Broadcom Team ID `Y2CCP3S9W7` from versions 15.7.0103 or 15.5.0213 onward. These are version-scoped signing clues, not a current certificate fingerprint; collect the deployed file's verified signer and chain before signer-only detection.

## Company and iconography

Symantec was founded in 1982 according to its [historical SEC filing](https://www.sec.gov/Archives/edgar/data/849399/000089161800003551/e10-k.txt); [Broadcom acquired](https://investors.broadcom.com/news-releases/news-release-details/broadcom-completes-acquisition-symantec-enterprise-security) the Enterprise Security business in 2019. The enterprise Symantec name persists in product documentation. The DLP agent may not show an interactive icon; use the [Broadcom product page](https://www.broadcom.com/products/cybersecurity/information-protection/data-loss-prevention) for current branding and do not confuse it with the separate Symantec Endpoint Protection shield icon.

## Analyst notes

Pair process names with the `Manufacturer\Endpoint Agent` install path, a valid installed-build signer, and the local DLP server setting. The `Manufacturer` directory is a documented literal folder name, not an inferred company placeholder. Version and feature flags determine which helper processes appear.

## TPRM intake considerations

**Potential risk.** Endpoint DLP can read sensitive files and copy their content to local buffers and management incidents. Full Disk Access on macOS and privileged Windows services increase the impact of policy mistakes or admin compromise.

**Questions and evidence to request.** Identify monitored channels and content samples, endpoint-server hosting and region, incident and buffer retention, encryption, role separation, policy approvals, exception governance, MDM profile scope, certificate transition handling, agent update cadence, and uninstall or offboarding controls.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-22 through 2026-12-22 UTC and associated with the mapped CPE family; checked 2026-12-22T22:10:05Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

No product-scoped security or malware research was established in the six-month review window. Check current publisher advisories and independent reporting before relying on this list.
