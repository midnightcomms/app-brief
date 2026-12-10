---
title: 360 Total Security
slug: qihoo-360-total-security
category: endpoint-security
summary: Windows consumer antivirus and system utility suite with local scanning, active defense and optional cleanup
  modules.
vendor: Qihoo 360
website: https://www.360totalsecurity.com/en/
updated: '2026-12-10'
updated_utc: '2026-12-10T16:25:09Z'
supported_os:
- name: Windows
  scope: Version 12 desktop suite; no current macOS or Linux build for this product was verified.
  source: https://www.360totalsecurity.com/en/
  source_party: first-party
indicators:
  binaries:
  - value: QHSafeMain.exe
    role: Primary version 12.0.0.1185 executable; UI alone does not prove protection health.
    source: https://www.advanceduninstaller.com/360-Total-Security-4c495684047f08aa0086a193ab52e6a7-application.htm
    source_party: third-party
    detect: true
  - value: QHActiveDefense.exe
    role: Active-defense component packaged with version 12.0.0.1185.
    source: https://www.advanceduninstaller.com/360-Total-Security-4c495684047f08aa0086a193ab52e6a7-application.htm
    source_party: third-party
    detect: true
  - value: QHSafeTray.exe
    role: Safemon tray process in the same package.
    source: https://www.advanceduninstaller.com/360-Total-Security-4c495684047f08aa0086a193ab52e6a7-application.htm
    source_party: third-party
    detect: true
  paths:
  - value: C:\Program Files (x86)\360\Total Security\
    role: Observed 12.0.0.1185 installation root.
    source: https://www.advanceduninstaller.com/360-Total-Security-4c495684047f08aa0086a193ab52e6a7-application.htm
    source_party: third-party
    detect: true
  domains: []
  certificates: []
windows_process_path_guard: true
recent_research:
- title: 'CVE-2026-12214: 360 Total Security 6.0 protection bypass'
  url: https://nvd.nist.gov/vuln/detail/CVE-2026-12214
  published_utc: '2026-06-15'
  scope_note: Historical version 6.0 issue, not an assertion about current 12.0.
---

# 360 Total Security

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=360%20Total%20Security). Older version-specific 360 Total Security identifiers exist, but an exact current version 12 family mapping was not confirmed.


## Application brief

[360 Total Security](https://www.360totalsecurity.com/en/) combines antivirus with active defense and optional PC cleanup and browser features. The [12.0.0.1185 package inventory](https://www.advanceduninstaller.com/360-Total-Security-4c495684047f08aa0086a193ab52e6a7-application.htm) shows that the branded suite is still distributed for Windows. Its component tree includes safemon, update, network and utility programs; licensing and chosen modules affect the actual attack surface.

## Endpoint footprint

The [12.0.0.1185 inventory](https://www.advanceduninstaller.com/360-Total-Security-4c495684047f08aa0086a193ab52e6a7-application.htm) names QHSafeMain.exe, QHSafeTray.exe and QHActiveDefense.exe under C:\Program Files (x86)\360\Total Security\. It also lists NetworkMon.exe, LiveUpdate360.exe and many helper tools. The main image plus exact product root is an installation lead; confirm Windows Security registration, engine state and edition before calling it active protection.

## Operating system support

The current [product site](https://www.360totalsecurity.com/en/) markets the Windows desktop suite. Qihoo has other mobile and utility products, but they do not establish a macOS or Linux build of 360 Total Security.

## Network telemetry

Update, cloud reputation and account features can create outbound HTTPS. No static hostname was independently verified as exclusive to the Windows 12.0 agent. Correlate DNS and proxy data with QHSafeMain.exe or guarded safemon images and distinguish software offers or utilities from malware-engine traffic.

## Signing certificates

The installed-file inventory names a localized 360 Security Center publisher but does not provide a current signed-file subject, chain, serial or fingerprint for the 12.0 executables. Verify Authenticode locally; neither the publisher display name nor an old Qihoo sample is a certificate assertion.

## Company and iconography

[Qihoo 360 corporate information](https://www.360.cn/about/index_eng.html) traces the Chinese cybersecurity company to 2005. Product artwork uses a multicolor circular 360 shield; confirm the current icon from the vendor page rather than old package art. Ask which Qihoo legal entity supplies the regional installer and updates.

## Analyst notes

The recent CVE is explicitly scoped to version 6.0, while the observed installer is 12.0. Do not mark version 12 vulnerable without version-specific evidence. Several 360 products share branding; retain exact Total Security package and path context.

## TPRM intake considerations

Potential risk includes privileged file inspection, browser extensions, cloud reputation, software recommendations and cleanup actions. Request module list, sample policy, data processing region, telemetry retention, update signing, admin controls, false-positive handling, vulnerability response and EDR coexistence.

## CVEs published in the past six months

**Verified NVD product mentions: at least 1.** These CVEs were published from 2026-06-10 through 2026-12-10 UTC and mention this product explicitly; checked 2026-12-10T16:25:09Z. No current product CPE is mapped, so this is a minimum observed list, not an exhaustive product CVE count. Check the affected edition, OS, and version for each row.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-12214](https://nvd.nist.gov/vuln/detail/CVE-2026-12214) | 2026-06-15 | Local protection-mechanism failure in Nucleus Engine Monitoring Logic, described for 360 Total Security 6.0 only. | 7.1 (v4.0, HIGH) |

## Threat intelligence and security research

- [CVE-2026-12214: 360 Total Security 6.0 protection bypass](https://nvd.nist.gov/vuln/detail/CVE-2026-12214) — 2026-06-15; Historical version 6.0 issue, not an assertion about current 12.0.

## Sources

- [360 Total Security product](https://www.360totalsecurity.com/en/) (First Party)
- [Version 12.0 installed inventory](https://www.advanceduninstaller.com/360-Total-Security-4c495684047f08aa0086a193ab52e6a7-application.htm) (Third Party)
- [Qihoo corporate information](https://www.360.cn/about/index_eng.html) (First Party)
- [CVE-2026-12214 NVD record](https://nvd.nist.gov/vuln/detail/CVE-2026-12214) (Third Party)
