---
title: Carbon Black Cloud Sensor
slug: carbon-black-cloud-sensor
category: endpoint-security
summary: Carbon Black Cloud endpoint sensor for prevention, detection, and response with version-dependent modules.
vendor: Broadcom / VMware Carbon Black
website: https://www.broadcom.com/products/cybersecurity/endpoint/carbon-black-cloud
updated: '2026-12-10'
updated_utc: '2026-12-10T16:01:32Z'
supported_os:
- name: Windows
  scope: Carbon Black Cloud sensor; Windows agent paths vary by 4.2+ build.
  source: https://knowledge.broadcom.com/external/article/286051
  source_party: first-party
- name: macOS
  scope: Carbon Black Cloud Mac sensor and system extension.
  source: https://knowledge.broadcom.com/external/article/286051
  source_party: first-party
- name: Linux
  scope: Carbon Black Cloud PSC/Linux sensor.
  source: https://knowledge.broadcom.com/external/article/286051
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: RepMgr.exe
    role: Windows Carbon Black Cloud sensor manager/communications process.
    source: https://knowledge.broadcom.com/external/article/288251
    source_party: first-party
    detect: true
  paths:
  - value: C:\Program Files\Confer\
    role: Vendor-documented Windows CBC sensor install root.
    source: https://knowledge.broadcom.com/external/article/286051
    source_party: first-party
    detect: true
  - value: C:\ProgramData\Broadcom\Endpoint Security Agent\sef\plugins\cbc\DataFiles\
    role: 4.2+ CBC config/data root; not executable directory.
    source: https://knowledge.broadcom.com/external/article/289471
    source_party: first-party
    detect: false
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: com.vmware.carbonblack.cloud.daemon
      role: Mac CBC daemon label; check process image name on host.
      source: https://knowledge.broadcom.com/external/article/372601
      source_party: first-party
      detect: false
    - value: com.vmware.carbonblack.cloud.se-agent.extension
      role: Mac CBC system extension executable identity.
      source: https://knowledge.broadcom.com/external/article/372601
      source_party: first-party
      detect: true
    paths:
    - value: /Applications/VMware Carbon Black Cloud/
      role: Mac application root.
      source: https://knowledge.broadcom.com/external/article/286051
      source_party: first-party
      detect: true
    - value: /Library/Application Support/com.vmware.carbonblack.cloud/
      role: Mac support/config root.
      source: https://knowledge.broadcom.com/external/article/286051
      source_party: first-party
      detect: false
  Linux:
    processes:
    - value: cbagentd
      role: Linux CBC sensor daemon.
      source: https://knowledge.broadcom.com/external/article/286051
      source_party: first-party
      detect: true
    paths:
    - value: /opt/carbonblack/psc/bin/cbagentd
      role: Vendor-documented Linux CBC service executable.
      source: https://knowledge.broadcom.com/external/article/286051
      source_party: first-party
      detect: true
recent_research: []
---

# Carbon Black Cloud Sensor

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Carbon%20Black%20Cloud%20Sensor). Only historical Carbon Black Cloud sensor CPEs were surfaced; no exact current product/version CPE was established. Do not map on-prem Carbon Black EDR records.

## Application brief

Carbon Black Cloud is Broadcom’s cloud endpoint sensor lineage for prevention and response. It is separate from the on-prem Carbon Black EDR sensor and its 8.x architecture. [Broadcom’s path inventory](https://knowledge.broadcom.com/external/article/286051) covers Windows, macOS, and Linux; installed modules and enrollment differ by license.

## Endpoint footprint

[Broadcom documents](https://knowledge.broadcom.com/external/article/288251) Windows `RepMgr.exe` in `C:\Program Files\Confer\`. Its [Mac daemon reference](https://knowledge.broadcom.com/external/article/372601) names `com.vmware.carbonblack.cloud.daemon` and the sensor extension. The [platform path article](https://knowledge.broadcom.com/external/article/286051) places the Linux `cbagentd` under `/opt/carbonblack/psc/bin/`. A [4.2 migration article](https://knowledge.broadcom.com/external/article/289471) moves Windows configuration into Broadcom Endpoint Security Agent plugin data paths; this is version-dependent, not an alternative executable root. Reviewed 2026-12-10T16:01:32Z UTC.

## Network telemetry

The sensor reports to a configured Carbon Black Cloud tenant; region, proxy, and update destinations vary. No universal base-domain-only network detector was added. Confirm tenant identity plus sensor process and enrollment.

## Signing certificates

[Broadcom’s Mac article](https://knowledge.broadcom.com/external/article/291305) gives Apple Team ID **7AGZNQ2S2T**. A [historical sensor signature article](https://knowledge.broadcom.com/external/article/284917/carbon-black-cloud-how-to-view-digital-s.html) refers to Carbon Black, Inc.; current Windows leaf signing identity was not established. Validate package signatures on the installed release.

## Company and iconography

Carbon Black’s Bit9 lineage was incorporated in the United States in 2002 per its [SEC filing](https://www.sec.gov/Archives/edgar/data/1124610/000119312519239864/d785248dex99a1a.htm). [Broadcom acquired VMware in 2023](https://investors.broadcom.com/news-releases/news-release-details/broadcom-completes-acquisition-vmware). The Broadcom product page carries current Carbon Black branding; document the exact seller entity.

## Analyst notes

Do not merge Carbon Black Cloud Sensor with on-prem Carbon Black EDR. A historical CPE for a sensor release is not proof of a current version mapping. Verify OS-specific sensor version and cloud tenant.

## TPRM intake considerations

**Potential risk.** The sensor has privileged telemetry and potential response capability; tenant administrators can affect containment and policy. Acquisition lineage can affect processors and support terms.

**Questions and evidence to request.** Request CBC SKU, sensor builds by OS, tenant region, response roles, MFA/audit, file sample controls, retention, update signing, Mac extension approval, Linux distribution support, and offboarding.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T16:01:32Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

Reviewed research published in the past six calendar months as of 2026-12-10:

No product-scoped threat or vulnerability research story in the six-month window passed this review.
