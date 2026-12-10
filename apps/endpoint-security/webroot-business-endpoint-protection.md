---
title: OpenText Core Endpoint Protection (Webroot Business)
slug: webroot-business-endpoint-protection
category: endpoint-security
summary: Cloud-managed Webroot business anti-malware client now branded OpenText Core Endpoint Protection.
vendor: OpenText / Webroot
website: https://www.webroot.com/us/en/business/products/endpoint-protection
updated: '2026-12-10'
updated_utc: '2026-12-10T16:01:32Z'
supported_os:
- name: Windows
  scope: Webroot SecureAnywhere business endpoint client.
  source: https://docs.webroot.com/us/en/business/administratorguide/Content/1_Admin%20and%20Getting%20Started%20Guide/Downloading%20and%20installing%20the%20agent.htm
  source_party: first-party
- name: macOS
  scope: Business endpoint Mac agent; product capabilities may differ from Windows.
  source: https://docs.webroot.com/us/en/business/administratorguide/Content/1_Admin%20and%20Getting%20Started%20Guide/Downloading%20and%20installing%20the%20agent.htm
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: WRSA.exe
    role: Windows Webroot SecureAnywhere endpoint service/UI executable.
    source: https://answers.webroot.com/Webroot/ukp.aspx?app=vw&pid=17&solutionid=1799&t=Installing-OpenText%E2%84%A2-Core-Endpoint-Protection-with-other-AVs&vw=1
    source_party: first-party
    detect: true
  paths:
  - value: C:\Program Files (x86)\Webroot\
    role: Windows Webroot product install root; verify architecture and package.
    source: https://answers.webroot.com/Webroot/ukp.aspx?app=vw&pid=17&solutionid=1799&t=Installing-OpenText%E2%84%A2-Core-Endpoint-Protection-with-other-AVs&vw=1
    source_party: first-party
    detect: true
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: WSDaemon
      role: Mac Webroot SecureAnywhere daemon.
      source: https://answers.webroot.com/Webroot/ukp.aspx?app=vw&solutionid=1825&vw=1
      source_party: first-party
      detect: true
    paths:
    - value: /Applications/Webroot SecureAnywhere.app/Contents/MacOS/WSDaemon.app/Contents/MacOS/WSDaemon
      role: Vendor-documented Mac daemon path.
      source: https://answers.webroot.com/Webroot/ukp.aspx?app=vw&solutionid=1825&vw=1
      source_party: first-party
      detect: true
recent_research: []
---

# OpenText Core Endpoint Protection (Webroot Business)

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=OpenText%20Core%20Endpoint%20Protection%20%28Webroot%20Business%29). No exact current OpenText Core Endpoint Protection business CPE was established; consumer Webroot SecureAnywhere CPEs are not automatically equivalent.

## Application brief

OpenText Core Endpoint Protection is the current branding for Webroot Business Endpoint Protection. The [business administrator guide](https://docs.webroot.com/us/en/business/administratorguide/Content/1_Admin%20and%20Getting%20Started%20Guide/Downloading%20and%20installing%20the%20agent.htm) documents Windows and Mac agent installation; Linux is not in that agent matrix. Product branding and executables can retain Webroot/SecureAnywhere names.

## Endpoint footprint

The [OpenText Webroot coexistence KB](https://answers.webroot.com/Webroot/ukp.aspx?app=vw&pid=17&solutionid=1799&t=Installing-OpenText%E2%84%A2-Core-Endpoint-Protection-with-other-AVs&vw=1) identifies Windows `WRSA.exe` under `C:\Program Files (x86)\Webroot\`. The [Mac support article](https://answers.webroot.com/Webroot/ukp.aspx?app=vw&solutionid=1825&vw=1) gives the exact `WSDaemon` app-bundle path. A process hit still needs the business license, management key, and tenant enrollment to distinguish consumer SecureAnywhere. Reviewed 2026-12-10T16:01:32Z UTC.

## Network telemetry

Cloud management and reputation lookups are central to the product, but no fixed universal agent FQDN was verified for every region and console. Correlate approved tenant traffic with WRSA/WSDaemon and management registration.

## Signing certificates

A [historical Windows WRSA sample](https://www.herdprotect.com/wrsa.exe-823d72364d824d2582932e36d4b15b26194b233f.aspx) reports signer **Webroot Inc.**. This is not a current OpenText leaf certificate; inspect the installed binary before trust rules.

## Company and iconography

[Webroot](https://www.webroot.com/blog/does-it-matter-if-your-antivirus-is-american-made/) says it was founded in 1997 in Boulder, Colorado, United States. OpenText owns the business today. The current product page retains Webroot green/shield iconography alongside OpenText branding.

## Analyst notes

Webroot consumer and business agents share process lineage. Require management enrollment and license SKU; do not create a second independent card for OpenText Core under a different name.

## TPRM intake considerations

**Potential risk.** Cloud reputation and privileged endpoint inspection can expose files and telemetry to the service. Review retention, tenant residency, and who may alter policy.

**Questions and evidence to request.** Request business SKU, Windows/Mac client versions, tenant/region, cloud lookup and sample submission terms, retention, admin MFA/audit, MSP privileges, quarantine/exclusion approval, update signing, and removal.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T16:01:32Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

Reviewed research published in the past six calendar months as of 2026-12-10:

No product-scoped threat or vulnerability research story in the six-month window passed this review.
