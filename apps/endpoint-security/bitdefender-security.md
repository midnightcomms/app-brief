---
title: Bitdefender Security (Consumer)
slug: bitdefender-security
category: endpoint-security
summary: Consumer endpoint protection sold through Total Security and Premium Security subscriptions.
vendor: Bitdefender SRL
website: https://www.bitdefender.com/en-us/consumer/total-security
updated: '2026-12-10'
updated_utc: '2026-12-10T15:43:17Z'
supported_os:
- name: Windows
  scope: Total Security Windows application, including its use through consumer subscription bundles.
  source: https://www.bitdefender.com/consumer/support/answer/121668/
  source_party: first-party
- name: macOS
  scope: Subscription installs the distinct Bitdefender Antivirus for Mac application; Windows process names do not apply.
  source: https://www.bitdefender.com/content/dam/bitdefender/solutions/user-guide/bitdefender-total-security_user-guide-EN.pdf
  source_party: first-party
- name: Android
  scope: Separate Bitdefender Mobile Security application under an eligible subscription; no desktop indicator implied.
  source: https://www.bitdefender.com/content/dam/bitdefender/solutions/user-guide/bitdefender-total-security_user-guide-EN.pdf
  source_party: first-party
- name: iOS
  scope: Separate Bitdefender Mobile Security for iOS; no desktop indicator implied.
  source: https://www.bitdefender.com/content/dam/bitdefender/solutions/user-guide/bitdefender-total-security_user-guide-EN.pdf
  source_party: first-party
indicators:
  binaries:
  - value: bdservicehost.exe
    role: Protected consumer Windows anti-malware service; presence lead for Total Security family, not proof of subscription tier.
    source: https://www.bitdefender.com/consumer/support/answer/87461/
    source_party: first-party
  paths:
  - value: 'C:\Program Files\Bitdefender\Bitdefender Security\'
    role: Vendor-documented Windows folder containing bdservicehost.exe.
    source: https://www.bitdefender.com/consumer/support/answer/87461/
    source_party: first-party
  domains: []
  certificates: []
windows_process_path_guard: true
platform_indicators:
  macOS:
    processes:
    - value: BDLDaemon
      role: Consumer Antivirus for Mac scanning and signature-update process.
      source: https://www.bitdefender.com/consumer/support/answer/1728/
      source_party: first-party
    paths: []
recent_research:
- title: Bitdefender Total Security Shredder Link Following Local Privilege Escalation Vulnerability
  url: https://www.zerodayinitiative.com/advisories/ZDI-26-448/
  published_utc: '2026-07-23'
  scope_note: ZDI research concerns the Windows Total Security File Shredder module and CVE-2026-6851.
---

# Bitdefender Security (Consumer)

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:bitdefender:total_security:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Bitdefender%20Total%20Security). CPE is for Windows Total Security, not the Mac application or a subscription tier.

## Application brief

[Bitdefender's Total Security description](https://www.bitdefender.com/consumer/support/answer/121668/) distinguishes the **Windows software** from the cross-platform **subscription**. Windows receives real-time anti-malware, behavioral defense, ransomware and web protection, a firewall, and additional security tools. The [Total Security product page](https://www.bitdefender.com/en-us/consumer/total-security) lists device, privacy, and identity features; Premium Security changes included services such as VPN allowance. On macOS the subscription installs **Antivirus for Mac**, with a different process set. Bitdefender Endpoint Security Tools/GravityZone is a separate enterprise product.

## Endpoint footprint

**Windows:** [Bitdefender support](https://www.bitdefender.com/consumer/support/answer/87461/) identifies `bdservicehost.exe` as the continuously running protected anti-malware service in `C:\Program Files\Bitdefender\Bitdefender Security\`. A [2026 third-party endpoint inventory](https://analysepc.malekal.com/en/software/bitdefender/) independently observed the same location and additional version-dependent Agent and VPN components. The generated presence searches intentionally use the vendor-confirmed service and path; the subscription tier cannot be inferred from that process.

**macOS:** [Bitdefender support](https://www.bitdefender.com/consumer/support/answer/1728/) identifies `BDLDaemon` as the consumer Antivirus for Mac background scanner and updater. [Its installation guide](https://www.bitdefender.com/consumer/support/answer/3380/) places the user-facing Antivirus for Mac app inside the Bitdefender folder in Applications. The exact Mac executable path and signing team were not independently confirmed; investigate the observed bundle before applying an allowlist.

## Operating system support

**Windows:** Total Security desktop software. **macOS:** separate Antivirus for Mac installed through the consumer subscription. **Android/iOS:** separate Mobile Security applications. These are [named separately in Bitdefender's Total Security guide](https://www.bitdefender.com/content/dam/bitdefender/solutions/user-guide/bitdefender-total-security_user-guide-EN.pdf). No retail Linux desktop product is established for this card.

## Network telemetry

The [product page](https://www.bitdefender.com/en-us/consumer/total-security) describes cloud-assisted protection, updates, account management, VPN and breach-related features. These can generate different destinations by feature and region. No fixed hostname was verified as unique to this Windows service or Mac daemon, so there is no domain indicator. Correlate process path, signer, service state, account/tenant, proxy events, and feature activation; vendor homepage traffic is weak evidence of installation.

## Signing certificates

The [third-party 2026 endpoint inventory](https://analysepc.malekal.com/software/bitdefender/) reports an observed signed publisher `CN=Bitdefender SRL, OU=DEVSUP CL, O=Bitdefender SRL, L=Bucuresti, C=RO` for its Windows Bitdefender sample. This supports a signer-name lead, not a current serial or certificate fingerprint; those were not established. Check the local Authenticode chain and current publisher before trusting a file, especially if the name appears outside the documented folder.

## Company and iconography

[Bitdefender's corporate material](https://download.bitdefender.com/resources/media/materials/datasheets/en/The-Complex-Relationship-between-Consumers-and-Cybersecurity-and-How-it-Can-Impact-Telco-Revenues.pdf) states that Bitdefender was founded in **2001 in Romania** and is headquartered in Bucharest. The [consumer Mac support page](https://www.bitdefender.com/consumer/support/answer/3380/) describes its **B** menu-bar icon; current product branding appears on the official product page. The consumer subscription and GravityZone enterprise licensing should be reviewed as distinct procurements.

## Analyst notes

`bdservicehost.exe` can be copied or renamed; require its vendor-documented path and observed signature. An installed Mac bundle or process does not prove a paid subscription, active protection, or the enabled modules. Verify live protection status and exclusions locally.

## TPRM intake considerations

**Potential risk:** kernel/system integration and full-disk access, malware sample and URL inspection, cloud reputation, VPN routing, password management, and family-account administration may expose endpoint or personal data. **Intake evidence:** ask for edition/SKU, licensing entity, managed-device permission, data categories sent for analysis, region and retention, subprocessors, account MFA, administrator roles, policy/exception control, update cadence, incident notification, export, and uninstall/contract termination procedure. Review Mac permissions and VPN separately because they vary by platform and tier.

## CVEs published in the past six months

**Verified NVD product mentions: at least 1.** These CVEs were published from 2026-06-10 through 2026-12-10 UTC and mention this product explicitly; checked 2026-12-10T15:34:47Z. Product mentions were reviewed alongside the mapped CPE family, so this is a minimum observed list, not an exhaustive product CVE count. Check the affected edition, OS, and version for each row.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-6851](https://nvd.nist.gov/vuln/detail/CVE-2026-6851) | 2026-07-14 | Windows Total Security File Shredder symbolic-link race can permit local privilege escalation before 27.0.58.315. | 7.0 (v4.0, HIGH) |

## Threat intelligence and security research

- [Bitdefender Total Security Shredder Link Following Local Privilege Escalation Vulnerability](https://www.zerodayinitiative.com/advisories/ZDI-26-448/) — 2026-07-23 UTC; ZDI-26-448 covers CVE-2026-6851 and the Windows File Shredder module.

## Sources

- [Bitdefender Total Security product page](https://www.bitdefender.com/en-us/consumer/total-security) (First Party; product scope and services)
- [Bitdefender Total Security support description](https://www.bitdefender.com/consumer/support/answer/121668/) (First Party; Windows software and platform distinction)
- [Bitdefender Windows service path](https://www.bitdefender.com/consumer/support/answer/87461/) (First Party; Windows process and path)
- [Bitdefender Antivirus for Mac daemon](https://www.bitdefender.com/consumer/support/answer/1728/) (First Party; Mac process)
- [Bitdefender 2026 Windows endpoint inventory](https://analysepc.malekal.com/en/software/bitdefender/) (Third Party; process corroboration and signer lead)
- [AV-Comparatives July–October 2026 test](https://av-comparatives.org/tests/real-world-protection-test-july-october-2026/) (Third Party; consumer popularity/test-cohort evidence)
