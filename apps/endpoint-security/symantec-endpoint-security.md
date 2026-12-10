---
title: Symantec Endpoint Security
slug: symantec-endpoint-security
category: endpoint-security
summary: Broadcom-managed Symantec endpoint protection family with anti-malware and edition-dependent EDR controls.
vendor: Symantec
website: https://www.broadcom.com/products/cybersecurity/endpoint/end-user/complete
updated: '2026-12-10'
updated_utc: '2026-12-10T15:50:53Z'
supported_os:
- name: Windows
  scope: SES Enterprise/Complete using SEP 14.3/14.4 client components; verify edition and policy.
  source: https://knowledge.broadcom.com/external/article/232244
  source_party: first-party
- name: macOS
  scope: SES Mac agent, sharing SEP Mac processes; system extension varies by release.
  source: https://knowledge.broadcom.com/external/article/251953
  source_party: first-party
- name: Linux
  scope: SES Linux agent; malware, IPS, and EDR services vary by licensed modules.
  source: https://knowledge.broadcom.com/external/article/279969
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: ccSvcHst.exe
    role: Windows SEP/SES shared Symantec service host; pair with the endpoint-protection package path.
    source: https://knowledge.broadcom.com/external/article/232244
    source_party: first-party
    detect: true
  - value: Smc.exe
    role: Windows SEP/SES management utility; vendor lists it but it may be invoked only for control.
    source: https://knowledge.broadcom.com/external/article/232244
    source_party: first-party
    detect: false
  - value: SepLiveUpdate.exe
    role: Windows SEP/SES updater; intermittent process, context only.
    source: https://knowledge.broadcom.com/external/article/232244
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files\Symantec\Symantec Endpoint Protection\
    role: SEP/SES Windows agent root in RU5+; versioned Bin/Bin64 subfolders.
    source: https://knowledge.broadcom.com/external/article/232244
    source_party: first-party
    detect: true
  - value: C:\Program Files (x86)\Symantec\Symantec Endpoint Protection\
    role: Legacy 64-bit Windows SEP/SES root through RU4; historical context.
    source: https://knowledge.broadcom.com/external/article/232244
    source_party: first-party
    detect: false
  - value: C:\ProgramData\Symantec\Symantec Endpoint Protection\
    role: SEP/SES Windows client data directory, not executable location.
    source: https://knowledge.broadcom.com/external/article/232244
    source_party: first-party
    detect: false
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: SymDaemon
      role: SEP/SES Mac backend daemon documented for both client brands.
      source: https://knowledge.broadcom.com/external/article/251953
      source_party: first-party
      detect: true
    - value: com.broadcom.mes.systemextension
      role: SEP/SES Mac malware protection extension executable.
      source: https://knowledge.broadcom.com/external/article/251953
      source_party: first-party
      detect: true
    - value: SymSharedSettingsd
      role: SEP/SES Mac settings daemon; shared component.
      source: https://knowledge.broadcom.com/external/article/251953
      source_party: first-party
      detect: false
    paths:
    - value: /Applications/Symantec Endpoint Protection.app/
      role: Vendor-documented Mac agent application; SES retains SEP application naming.
      source: https://knowledge.broadcom.com/external/article/251953
      source_party: first-party
      detect: true
    - value: /Library/Application Support/Symantec/
      role: Vendor-documented Mac agent support directory.
      source: https://knowledge.broadcom.com/external/article/232244
      source_party: first-party
      detect: false
  Linux:
    processes:
    - value: sisamddaemon
      role: SEP/SES Linux anti-malware daemon also documented for Data Center Security; not an SES-specific fingerprint.
      source: https://knowledge.broadcom.com/external/article/279969
      source_party: first-party
      detect: false
    - value: cafagent
      role: SEP/SES Linux management communication daemon; shared Symantec agent component.
      source: https://knowledge.broadcom.com/external/article/279969
      source_party: first-party
      detect: false
    - value: sisidsagent
      role: SEP/SES Linux EDR component if licensed/enabled.
      source: https://knowledge.broadcom.com/external/article/279969
      source_party: first-party
      detect: false
    paths:
    - value: /opt/Symantec/sdcssagent/
      role: Vendor-documented Linux Symantec agent root shared with SEP/SES and DCS; package identity required.
      source: https://knowledge.broadcom.com/external/article/373858/information-about-avdefs-and-its-gid-on.html
      source_party: first-party
      detect: false
recent_research: []
---

# Symantec Endpoint Security

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Symantec%20Endpoint%20Security). An exact SES product CPE was not returned by the NVD CPE name search. Older Symantec Endpoint Protection and separate Endpoint Detection and Response CPEs do not automatically map to the current SES suite.

## Application brief

[Symantec Endpoint Security](https://www.broadcom.com/products/cybersecurity/endpoint/end-user/complete) is Broadcom's enterprise endpoint protection family. SES Enterprise/Complete can combine SEP malware prevention, behavioral controls, and edition-dependent detection/response. The installed agent retains **Symantec Endpoint Protection** paths and process names. [AV-TEST's 2026 corporate endpoint evaluation](https://www.av-test.org/en/news/endpoint-solutions-for-office-computers-under-windows-11-put-to-the-endurance-test/) provides independent market presence, but a lab result for one version does not describe every SES edition.

## Endpoint footprint

Broadcom's [SEP/SES exclusion guidance](https://knowledge.broadcom.com/external/article/232244) lists Windows `ccSvcHst.exe`, `Smc.exe`, and `SepLiveUpdate.exe`. `ccSvcHst.exe` is shared with other Symantec software and needs the SEP/SES installation path and service registration; the other two are context or intermittent processes. RU5+ uses `C:\Program Files\Symantec\Symantec Endpoint Protection\`, while earlier 64-bit clients used the x86 Program Files root.

The [Mac agent process table](https://knowledge.broadcom.com/external/article/251953) explicitly covers both SEP and SES and names `SymDaemon`, `com.broadcom.mes.systemextension`, and `SymSharedSettingsd`. The app bundle still says Endpoint Protection. Broadcom's [SES Linux service table](https://knowledge.broadcom.com/external/article/279969) names `sisamddaemon` for anti-malware, `cafagent` for management, and optional `sisidsagent` for EDR; [Linux package guidance](https://knowledge.broadcom.com/external/article/373858/information-about-avdefs-and-its-gid-on.html) places supporting files beneath `/opt/Symantec/sdcssagent/`. A separate [Data Center Security service table](https://knowledge.broadcom.com/external/article/227297/restarting-data-center-security-server-s.html) identifies the same `sisamddaemon` and service names in that product. Linux process and root entries are context only until package identity and SES console enrollment are verified.

Reviewed 2026-12-10T15:50:53Z UTC. Confirm which SES edition and components are actually installed.

## Network telemetry

SES enrollment can use Broadcom's cloud ICDm or an on-premises Symantec Endpoint Protection Manager, and update traffic depends on local LiveUpdate policy. No universal endpoint destination was established. Correlate process egress with the registered management endpoint and approved update servers; do not infer SES from a generic Broadcom hostname.

## Signing certificates

A [third-party sample of SEP-path `ccSvcHst.exe`](https://softwaretested.com/file-library/file/ccsvchst.exe-broadcom/) describes a **Broadcom** signature, while [older SEP service observations](https://www.bleepingcomputer.com/forums/t/682407/w97downloader-help/) show **Symantec Corporation**. Neither proves the current leaf certificate or all OS packages. Verify signer, certificate chain, and package identity on the observed binary.

## Company and iconography

[Symantec's historical SEC filing](https://www.sec.gov/Archives/edgar/data/849399/000084939917000009/symc33117-10k.htm) says the company was founded in **1982** in the **United States**. [Broadcom completed the enterprise-security acquisition in 2019](https://investors.broadcom.com/news-releases/news-release-details/broadcom-inc-announces-fourth-quarter-and-fiscal-year-2019). The [Broadcom product page](https://www.broadcom.com/products/cybersecurity/endpoint/end-user/complete) is the current reference for Symantec shield branding and SES naming; the owner is Broadcom, not Gen Digital's Norton consumer business.

## Analyst notes

The shared SEP/SES client does not let a process hit distinguish cloud SES from on-prem SEP, or SES Enterprise from Complete. Require inventory, license, management enrollment, package version, service path, and signer. Mac and Linux capabilities differ from Windows.

## TPRM intake considerations

**Potential risk.** The client has privileged access to endpoint data and can apply prevention or response policy. ICDm versus on-prem management changes data residency and administrative control; optional EDR changes telemetry volume.

**Questions and evidence to request.** Confirm SES edition and SEP client version by OS, ICDm or SEPM deployment, tenant region and retention, sample submission, roles/MFA/audit, partner access, response and exception controls, updates, tamper protection, Linux module entitlement, Mac extension permissions, and agent offboarding.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T15:50:53Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

Reviewed research published in the past six calendar months as of 2026-12-10:

No six-month report was verified as a vulnerability or adversarial abuse of the SES endpoint agent itself. Broadcom's frequent SEP 'Security Update' pages are protection-content updates, not CVE advisories.
