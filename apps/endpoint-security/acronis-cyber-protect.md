---
title: Acronis Cyber Protect 17
slug: acronis-cyber-protect
category: endpoint-security
summary: Self-managed Cyber Protect 17 agent combining backup/recovery with optional endpoint cyber-protection modules.
vendor: Acronis
website: https://www.acronis.com/en/support/protect/17/
updated: '2026-12-10'
updated_utc: '2026-12-10T15:50:53Z'
supported_os:
- name: Windows
  scope: Cyber Protect 17 Agent for Windows; anti-malware and other cyber features are module/policy-dependent.
  source: https://www.acronis.com/en/support/documentation/AcronisCyberProtect_16/supported-cyber-protect-features-by-operating-system.html
  source_party: first-party
- name: macOS
  scope: Cyber Protect Agent for Mac; cyber-protection feature parity is limited compared with Windows.
  source: https://www.acronis.com/en/support/documentation/AcronisCyberProtect_16/supported-cyber-protect-features-by-operating-system.html
  source_party: first-party
- name: Linux
  scope: Cyber Protect Agent for Linux; backup and supported cyber features vary by distribution.
  source: https://www.acronis.com/en/support/documentation/AcronisCyberProtect_16/supported-cyber-protect-features-by-operating-system.html
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: adp-agent.exe
    role: Windows Cyber Protect agent for vulnerability/patch and definition tasks in the vendor service inventory.
    source: https://care.acronis.com/s/article/65663-Acronis-Cyber-Protect-15-Windows-services-and-processes?language=en_US
    source_party: first-party
    detect: true
  - value: aakore.exe
    role: Windows Agent Core process; shared across Acronis agent deployments.
    source: https://care.acronis.com/s/article/65663-Acronis-Cyber-Protect-15-Windows-services-and-processes?language=en_US
    source_party: first-party
    detect: false
  - value: mms.exe
    role: Windows Managed Machine Service for backup/recovery; shared Acronis component.
    source: https://care.acronis.com/s/article/65663-Acronis-Cyber-Protect-15-Windows-services-and-processes?language=en_US
    source_party: first-party
    detect: false
  - value: active_protection_service.exe
    role: Optional Windows anti-ransomware service in the vendor process inventory.
    source: https://care.acronis.com/s/article/65663-Acronis-Cyber-Protect-15-Windows-services-and-processes?language=en_US
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files\Common Files\Acronis\Agent\
    role: Vendor-documented Windows Cyber Protect Agent Core/ADP root.
    source: https://care.acronis.com/s/article/65663-Acronis-Cyber-Protect-15-Windows-services-and-processes?language=en_US
    source_party: first-party
    detect: true
  - value: C:\Program Files\BackupClient\BackupAndRecovery\mms.exe
    role: Cyber Protect 17 manual's Windows MMS executable path; shared backup component.
    source: https://dl.acronis.com/u/cyberprotect/guide/17/AcronisCyberProtect_17_userguide_en-US.pdf#page=193
    source_party: first-party
    detect: false
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: mms
      role: Acronis Managed Machine Service process on Mac; shared with other Acronis backup products, so verify
        Cyber Protect 17 package.
      source: https://care.acronis.com/s/article/45992-Acronis-Software-Troubleshooting-application-lockups?language=en_US
      source_party: first-party
      detect: true
    - value: service_process
      role: MMS child process on Mac, generic to Acronis backup; corroborating context only.
      source: https://care.acronis.com/s/article/45992-Acronis-Software-Troubleshooting-application-lockups?language=en_US
      source_party: first-party
      detect: false
    paths:
    - value: /Library/Application Support/Acronis/Registry/BackupAndRecovery.config
      role: Cyber Protect 17 Mac agent configuration path; confirms Acronis backup family but not edition alone.
      source: https://dl.acronis.com/u/cyberprotect/guide/17/AcronisCyberProtect_17_userguide_en-US.pdf#page=243
      source_party: first-party
      detect: false
  Linux:
    processes:
    - value: mms
      role: Cyber Protect Linux MMS executable documented in Acronis crash guidance; shared backup component.
      source: https://care.acronis.com/s/article/45631-Acronis-Software-Troubleshooting-Application-Crashes?language=en_US
      source_party: first-party
      detect: true
    - value: aakore
      role: Agent Core service on Linux; shared Acronis agent component.
      source: https://care.acronis.com/s/article/45631-Acronis-Software-Troubleshooting-Application-Crashes?language=en_US
      source_party: first-party
      detect: false
    paths:
    - value: /usr/lib/Acronis/BackupAndRecovery/mms
      role: Vendor-documented Linux MMS binary; verify installed Cyber Protect 17 package.
      source: https://care.acronis.com/s/article/45631-Acronis-Software-Troubleshooting-Application-Crashes?language=en_US
      source_party: first-party
      detect: true
    - value: /opt/acronis/aakore
      role: Agent Core service path in Acronis Linux crash guidance; context only.
      source: https://care.acronis.com/s/article/45631-Acronis-Software-Troubleshooting-Application-Crashes?language=en_US
      source_party: first-party
      detect: false
recent_research:
- title: Sensitive information disclosure and manipulation due to improper token validation (SEC-9814; CVE-2026-87103)
  url: https://security-advisory.acronis.com/advisories/SEC-9814
  published_utc: '2026-10-28'
  scope_note: First-party advisory for Cyber Protect 17 on Linux and Windows before fixed build 42587.
- title: Security update of third-party dependencies (SEC-11343)
  url: https://security-advisory.acronis.com/advisories/SEC-11343
  published_utc: '2026-10-28'
  scope_note: Product-specific vendor notice for Cyber Protect 17 across Windows, Linux, and macOS; do not count
    it as an additional CVE without an assigned identifier.
---

# Acronis Cyber Protect 17

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:acronis:cyber_protect:17.0.41186:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Acronis%20Cyber%20Protect). NVD has versioned Cyber Protect 17 CPEs; the shown 17.0.41186 entry is a representative mapped release, not a claim that all 17 builds have identical exposure. Cyber Protect Cloud Agent and Home Office are separate products.

## Application brief

[Acronis Cyber Protect 17](https://www.acronis.com/en/support/protect/17/) integrates backup/recovery with policy-selected cyber-protection capabilities. This card covers the **self-managed Cyber Protect 17 endpoint agent**; Cyber Protect Cloud Agent, the RMM-oriented Cyber Platform, and Home Office require separate identity checks. Acronis's [OS feature matrix](https://www.acronis.com/en/support/documentation/AcronisCyberProtect_16/supported-cyber-protect-features-by-operating-system.html) documents Windows, Linux, and macOS but shows substantial feature differences; the exact Cyber Protect 17 build and license control active features.

## Endpoint footprint

The [Acronis Windows service inventory](https://care.acronis.com/s/article/65663-Acronis-Cyber-Protect-15-Windows-services-and-processes?language=en_US) names `adp-agent.exe` for cyber-protection tasks, `aakore.exe` for Agent Core, `mms.exe` for backup/recovery, and optional `active_protection_service.exe`. It gives `C:\Program Files\Common Files\Acronis\Agent\` for core/ADP. The [17 manual](https://dl.acronis.com/u/cyberprotect/guide/17/AcronisCyberProtect_17_userguide_en-US.pdf#page=193) shows a separate MMS executable at `C:\Program Files\BackupClient\BackupAndRecovery\mms.exe`.

On Mac, [Acronis troubleshooting](https://care.acronis.com/s/article/45992-Acronis-Software-Troubleshooting-application-lockups?language=en_US) names `mms` and child `service_process`, and the [17 manual](https://dl.acronis.com/u/cyberprotect/guide/17/AcronisCyberProtect_17_userguide_en-US.pdf#page=243) uses the `acronis_mms` launchd service. On Linux, [Acronis crash guidance](https://care.acronis.com/s/article/45631-Acronis-Software-Troubleshooting-Application-Crashes?language=en_US) documents `/usr/lib/Acronis/BackupAndRecovery/mms` and `/opt/acronis/aakore`. `mms` is shared across Acronis backup products; require package/version and management enrollment to identify Cyber Protect 17.

Reviewed 2026-12-10T15:50:53Z UTC. Windows cyber modules and Mac/Linux backup services should not be interpreted as equivalent protection.

## Network telemetry

The self-managed agent communicates with its configured Cyber Protect management server and backup locations; cloud storage and update routes depend on tenant policy. The [vendor's MMS support article](https://care.acronis.com/s/article/63212-Acronis-Cyber-Protect-Cloud-Acronis-Cyber-Protect-15-MMS-service-cannot-be-started-error-error-0x30002-CannotBind?language=en_US) documents local port **9850** for agent service communication, not a universal external destination. Compare network events with approved management, storage, and proxy configuration rather than hunting all `acronis.com` connections.

## Signing certificates

A [third-party host log of `adp-agent.exe`](https://www.bleepingcomputer.com/forums/t/773185/help-with-someone-hacking-into-my-computer/) reports **Acronis International GmbH** as the Windows signer. The example is historical and its installation may be cloud-managed; it does not establish the certificate on Cyber Protect 17. Inspect current Authenticode or package signatures and certificate fingerprint before enforcing a signer rule.

## Company and iconography

[Acronis's company account](https://www.acronis.com/en/pr/2017/acronis-celebrates-three-years-of-returning-the-international-hq-to-singapore-and-the-global-success-of-newly-released-products/) dates the company to **2003** in **Singapore**. Its [Cyber Protect 17 site](https://www.acronis.com/en/support/protect/17/) carries the current Acronis wordmark and product identity. Determine the actual contracting entity, management host, and backup data region for the tenant.

## Analyst notes

Eleven NVD records published on 2026-10-28 explicitly name Cyber Protect 17, mainly for Windows/Linux builds before **42587**; macOS is not listed for those eleven. Version 17.0.41186 is a representative CPE, not a current fixed build. Validate agent build, affected OS, and advisory before escalating. `mms` and `aakore` alone are not specific to Cyber Protect 17.

## TPRM intake considerations

**Potential risk.** The platform has privileged endpoint and backup access and can restore, delete, or quarantine data depending on policy. Backup compromise can affect recovery integrity, while cyber modules may collect endpoint telemetry or samples. The October 2026 disclosures require urgent version review.

**Questions and evidence to request.** Confirm self-managed versus cloud product, installed build and module matrix by OS, remediation to 42587 or later where relevant, immutable/offline backup controls, encryption and key custody, management RBAC/MFA/audit, storage and telemetry region, retention, operator/MSSP privileges, response approval, exclusion policy, and restore testing.

## CVEs published in the past six months

**Verified NVD product mentions: at least 11.** These CVEs were published from 2026-06-10 through 2026-12-10 UTC and mention this product explicitly; checked 2026-12-10T15:50:53Z. Product mentions were reviewed alongside the mapped CPE family, so this is a minimum observed list, not an exhaustive product CVE count. Check the affected edition, OS, and version for each row.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-87880](https://nvd.nist.gov/vuln/detail/CVE-2026-87880) | 2026-10-28 | Sensitive information disclosure due to missing SSL certificate verification affecting one component. | 6.8 (v3.0, MEDIUM) |
| [CVE-2026-87879](https://nvd.nist.gov/vuln/detail/CVE-2026-87879) | 2026-10-28 | Sensitive information disclosure due to improper token validation. | 5.9 (v3.0, MEDIUM) |
| [CVE-2026-87878](https://nvd.nist.gov/vuln/detail/CVE-2026-87878) | 2026-10-28 | Linux binaries have executable stack attribute enabled. | 6.3 (v3.0, MEDIUM) |
| [CVE-2026-87103](https://nvd.nist.gov/vuln/detail/CVE-2026-87103) | 2026-10-28 | Sensitive information disclosure and manipulation due to improper token validation. | 7.4 (v3.0, HIGH) |
| [CVE-2026-87102](https://nvd.nist.gov/vuln/detail/CVE-2026-87102) | 2026-10-28 | Sensitive information disclosure and manipulation due to improper token validation. | 7.4 (v3.0, HIGH) |
| [CVE-2026-87101](https://nvd.nist.gov/vuln/detail/CVE-2026-87101) | 2026-10-28 | Sensitive information disclosure due to improper token validation. | 6.2 (v3.0, MEDIUM) |
| [CVE-2026-87100](https://nvd.nist.gov/vuln/detail/CVE-2026-87100) | 2026-10-28 | Protection mechanism failure due to missing binary hardening in Linux executables. | 3.6 (v3.0, LOW) |
| [CVE-2026-87099](https://nvd.nist.gov/vuln/detail/CVE-2026-87099) | 2026-10-28 | Cross-site scripting (XSS) vulnerability due to improper input validation. | 5.7 (v3.0, MEDIUM) |
| [CVE-2026-87098](https://nvd.nist.gov/vuln/detail/CVE-2026-87098) | 2026-10-28 | Sensitive information disclosure due to improper authorization. | 3.1 (v3.0, LOW) |
| [CVE-2026-87097](https://nvd.nist.gov/vuln/detail/CVE-2026-87097) | 2026-10-28 | Sensitive information disclosure due to insufficiently protected credentials. | 5.3 (v3.0, MEDIUM) |
| [CVE-2025-30414](https://nvd.nist.gov/vuln/detail/CVE-2025-30414) | 2026-10-28 | Local privilege escalation due to improper authentication. | 7.1 (v3.0, HIGH) |

## Threat intelligence and security research

Reviewed research published in the past six calendar months as of 2026-12-10:

- [Sensitive information disclosure and manipulation due to improper token validation (SEC-9814; CVE-2026-87103)](https://security-advisory.acronis.com/advisories/SEC-9814) — 2026-10-28 UTC. First-party advisory for Cyber Protect 17 on Linux and Windows before fixed build 42587.
- [Security update of third-party dependencies (SEC-11343)](https://security-advisory.acronis.com/advisories/SEC-11343) — 2026-10-28 UTC. Product-specific vendor notice for Cyber Protect 17 across Windows, Linux, and macOS; do not count it as an additional CVE without an assigned identifier.
