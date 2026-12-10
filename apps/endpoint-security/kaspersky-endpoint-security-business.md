---
title: Kaspersky Endpoint Security for Business
slug: kaspersky-endpoint-security-business
category: endpoint-security
summary: Centrally managed Kaspersky Endpoint Security clients for workstation and server prevention, with OS-dependent
  modules.
vendor: Kaspersky
website: https://www.kaspersky.com/enterprise-security/endpoint
updated: '2026-12-10'
updated_utc: '2026-12-10T16:17:00Z'
supported_os:
- name: Windows
  scope: KES for Windows 14.1; modules and managed policy vary.
  source: https://support.kaspersky.com/KESWin/14.1/en-US/KESWin-14.1-en-US.pdf#page=78
  source_party: first-party
- name: macOS
  scope: KES for Mac 12.2.1; distinct Mac binaries and permissions.
  source: https://support.kaspersky.com/KESMac/12.2.1/en-US/KESMac-12.2.1-en-US.pdf#page=141
  source_party: first-party
- name: Linux
  scope: KES for Linux 12.2; distribution and feature support vary.
  source: https://support.kaspersky.com/help/kes4linux/12.2.0/en-US/KES4Linux-12.2.0-en-US.pdf#page=71
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: avp.exe
    role: KES Windows primary work process, documented in 14.1.
    source: https://support.kaspersky.com/KESWin/14.1/en-US/KESWin-14.1-en-US.pdf#page=78
    source_party: first-party
    detect: true
  - value: avpsus.exe
    role: KES Windows updater/secondary process; may be intermittent.
    source: https://support.kaspersky.com/KESWin/14.1/en-US/KESWin-14.1-en-US.pdf#page=78
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files (x86)\Kaspersky Lab\Kaspersky Endpoint Security for Windows\
    role: Windows KES 11.x installed client root in an observed package inventory; current build must be confirmed.
    source: https://www.advanceduninstaller.com/Kaspersky-Endpoint-Security-for-Windows-d879a318fe61652ab8d0504086340fc5-application.htm
    source_party: third-party
    detect: true
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: kavd
      role: KES for Mac 12.2.1 daemon named in a current institutional deployment guide; exact installed path and edition-specific ownership unverified.
      source: https://cuhk.service-now.com/sp/en/install-kaspersky-endpoint-security-for-mac-version-12-2-1-191?id=kb_article_view&sys_kb_id=abc17ff2db794550c065a0bdd39619e0
      source_party: third-party
      detect: false
    - value: kav
      role: KES for Mac command utility; on-demand, not proof of resident protection.
      source: https://support.kaspersky.ru/KESMac/11.1_adminguide/en-US/26820.htm
      source_party: first-party
      detect: false
    - value: integrity_checker
      role: KES for Mac integrity utility, not the resident engine.
      source: https://support.kaspersky.com/KESMac/12.2.1/en-US/KESMac-12.2.1-en-US.pdf#page=141
      source_party: first-party
      detect: false
    paths:
    - value: /Library/Application Support/Kaspersky Lab/KAV/Binaries/
      role: KES for Mac executable modules directory.
      source: https://support.kaspersky.com/KESMac/12.2.1/en-US/KESMac-12.2.1-en-US.pdf#page=141
      source_party: first-party
      detect: false
  Linux:
    processes:
    - value: kesl
      role: KES for Linux service binary.
      source: https://support.kaspersky.com/help/kes4linux/12.2.0/en-US/KES4Linux-12.2.0-en-US.pdf#page=71
      source_party: first-party
      detect: true
    - value: kesl-control
      role: KES for Linux command utility; on-demand.
      source: https://support.kaspersky.com/help/kes4linux/12.2.0/en-US/KES4Linux-12.2.0-en-US.pdf#page=71
      source_party: first-party
      detect: false
    paths:
    - value: /opt/kaspersky/kesl/shared/kesl
      role: KES Linux service executable.
      source: https://support.kaspersky.com/help/kes4linux/12.2.0/en-US/KES4Linux-12.2.0-en-US.pdf#page=71
      source_party: first-party
      detect: true
    - value: /opt/kaspersky/kesl/
      role: KES Linux product root.
      source: https://support.kaspersky.com/help/kes4linux/12.2.0/en-US/KES4Linux-12.2.0-en-US.pdf#page=71
      source_party: first-party
      detect: true
recent_research: []
---

# Kaspersky Endpoint Security for Business

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Kaspersky%20Endpoint%20Security%20for%20Business). No exact current three-platform KES for Business CPE was established; historical KES Windows/Mac/Linux entries cannot be merged without version and package review.

## Application brief

KES for Business combines anti-malware and policy-managed endpoint controls. Windows, Mac, and Linux are separate clients with different modules; a Kaspersky Network Agent installation alone does not prove KES. The Windows 14.1, Mac 12.2.1, and Linux 12.2 manuals establish the product lineage.

## Endpoint footprint

Windows KES 14.1 documents `avp.exe` and `avpsus.exe`; treat the updater as intermittent. Linux 12.2 documents the resident `/opt/kaspersky/kesl/shared/kesl` and the `kesl-control` utility. The Mac 12.2.1 manual establishes `/Library/Application Support/Kaspersky Lab/KAV/Binaries/` and `integrity_checker`. A [current institutional KES Mac 12.2.1 installation guide](https://cuhk.service-now.com/sp/en/install-kaspersky-endpoint-security-for-mac-version-12-2-1-191?id=kb_article_view&sys_kb_id=abc17ff2db794550c065a0bdd39619e0) names the `kavd` daemon during system-extension approval, but does not establish its installed path or distinguish it from other Kaspersky Mac packages. Mac entries therefore remain context only. Confirm package ownership, version, and running service before asserting coverage. Reviewed 2026-12-10T16:17:00Z UTC.

## Network telemetry

Management can use Kaspersky Security Center or cloud tenancy, so management FQDN and update mirrors are tenant and policy specific. Correlate verified KES process paths with the configured management server; generic `kaspersky.com` DNS is insufficient.

## Signing certificates

No current KES leaf code-signing certificate or exact signer string was established for all three OS packages. Inspect signed package metadata and installed binaries; a historical Kaspersky name should not be an allowlist rule.

## Company and iconography

Kaspersky describes its founding in 1997 in Russia on its [company page](https://www.kaspersky.com/about). Its current product page supplies the green Kaspersky wordmark and shield iconography. Ownership, contracting entity, and distribution jurisdiction require review.

## Analyst notes

KES is not the consumer Kaspersky Premium card. Separate Windows/Mac/Linux versions and Network Agent from KES modules. The [U.S. BIS prohibition](https://www.bis.gov/press-release/commerce-department-prohibits-russian-kaspersky-software-u.s.-customers) is material to U.S. procurement; evaluate actual jurisdiction and applicable transaction rather than inferring a universal ban.

## TPRM intake considerations

**Potential risk.** Privileged endpoint inspection, sample submission, and management policy create access and data-transfer exposure. U.S. organizations must assess the BIS prohibition and replacement obligations.

**Questions and evidence to request.** Request contracted legal entity, jurisdiction and BIS applicability, supported builds, KSC deployment, region, sample/telemetry flows, RBAC/MFA/audit, response and exclusion approvals, Mac permissions, Linux distributions, update signing, and removal procedure.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T16:01:32Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

Reviewed research published in the past six calendar months as of 2026-12-10:

No product-scoped threat or vulnerability research story in the six-month window passed this review.
