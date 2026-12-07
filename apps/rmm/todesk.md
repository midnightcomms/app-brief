---
title: ToDesk
slug: todesk
vendor: Hainan Youqu Technology Co., Ltd.
website: https://www.todesk.com/
summary: Cross-platform remote desktop and unattended access client with a Linux daemon.
category: rmm
supported_os:
- name: Windows
  scope: Vendor desktop download and Windows service/client family.
  source: https://www.todesk.com/download
  source_party: first-party
- name: macOS
  scope: Separate macOS package; exact installed process and bundle path not verified.
  source: https://www.todesk.com/download
  source_party: first-party
- name: Linux
  scope: Vendor DEB and RPM packages; todeskd systemd service.
  source: https://docs.todesk.com/linux.html
  source_party: first-party
indicators:
  binaries:
  - value: todesk.exe
    role: Windows desktop client observed by LOLRMM
    source: https://lolrmm.io/tools/todesk/
    source_party: third-party
  - value: ToDesk_Service.exe
    role: Windows unattended service observed by LOLRMM
    source: https://lolrmm.io/tools/todesk/
    source_party: third-party
  - value: ToDesk_Setup.exe
    role: Windows installer, not standing agent
    source: https://lolrmm.io/tools/todesk/
    source_party: third-party
    detect: false
  paths: []
  domains:
  - value: todesk.com
    role: Website and service family, not agent-exclusive
    source: https://lolrmm.io/tools/todesk/
    source_party: third-party
    detect: false
  certificates: []
recent_research: []
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ToDesk
  scope_note: An exact product CPE was not established in this review; NVD CPE API requests were rate-limited. This
    does not establish zero vulnerabilities.
cve_snapshot:
  checked_utc: '2026-12-07T13:42:29Z'
  window_start_utc: '2026-06-07'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
updated: '2026-12-07'
updated_utc: '2026-12-07T13:42:29Z'
platform_indicators:
  macOS:
    processes: []
    paths: []
  Linux:
    processes:
    - value: todesk
      role: Linux desktop launcher command
      source: https://docs.todesk.com/linux.html
      source_party: first-party
    - value: todeskd
      role: Linux systemd service name
      source: https://docs.todesk.com/linux.html
      source_party: first-party
    paths:
    - value: /opt/todesk/config/
      role: Linux client configuration folder
      source: https://docs.todesk.com/linux.html
      source_party: first-party
    - value: /var/log/todesk/
      role: Linux service log directory
      source: https://docs.todesk.com/linux.html
      source_party: first-party
      detect: false
---

# ToDesk

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ToDesk). An exact product CPE was not established in this review; NVD CPE API requests were rate-limited. This does not establish zero vulnerabilities.

## Application brief

ToDesk offers remote control, device enrollment and file-transfer features for desktop clients. The vendor distributes separate Windows, macOS and Linux builds. Linux documentation distinguishes the graphical `todesk` launcher from the `todeskd` system service, which is relevant to unattended persistence.

## Endpoint footprint

LOLRMM records `todesk.exe` and `ToDesk_Service.exe` on Windows and an installer filename that should be treated as deployment context. The Linux vendor instructions run `todesk`, restart `todeskd.service`, and show `/opt/todesk/config/config.ini` plus service logs under `/var/log/todesk`. The macOS client is supported, but its current executable and install path were not independently confirmed.

## Operating system support

- **Windows:** Vendor desktop download and Windows service/client family. ([source](https://www.todesk.com/download), First party).
- **macOS:** Separate macOS package; exact installed process and bundle path not verified. ([source](https://www.todesk.com/download), First party).
- **Linux:** Vendor DEB and RPM packages; todeskd systemd service. ([source](https://docs.todesk.com/linux.html), First party).

## Network telemetry

LOLRMM lists the ToDesk domain family but does not establish a version-stable, agent-exclusive relay FQDN. DNS to the public website is context only; bind connections to the Windows service or Linux daemon and assess remote session timing.

## Signing certificates

A current Windows or macOS leaf code-signing certificate was not verified in the reviewed sources. Inspect the installed release signature and reconcile its legal name with the Hainan operator before signer-based attribution.

## Company and iconography

Third-party Chinese business records identify Hainan Youqu Technology Co., Ltd. as the ToDesk operator and list a 2019 registration in Hainan, China. The official ToDesk site displays its blue remote-control wordmark; a lookalike `to-desks.com.cn` site was excluded from company evidence.

## Analyst notes

Differentiate the installer from the persistent service. Investigate `ToDesk_Service.exe` or `todeskd` together with account/device enrollment, user consent, file-transfer events and process-bound egress; the parent domain alone is too broad.

## TPRM intake considerations

Ask for unattended-access policy, technician MFA and roles, device enrollment/revocation, session recording, clipboard/file-transfer controls, relay/data residency, agent update signatures, Linux service privilege and macOS privacy permissions. Verify whether tenant logs can be exported for investigations.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T13:42:29Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat intelligence or security research article published in the past six months was verified during this review. This is a research gap, not a claim of no abuse.

## Sources and credits

- [Product or indicator evidence](https://www.todesk.com/) (First party)
- [Product or indicator evidence](https://www.todesk.com/about.html) (First party)
- [Product or indicator evidence](https://www.maigoo.com/company/694402.html) (Third party)
- [Product or indicator evidence](https://www.todesk.com/download) (First party)
- [Product or indicator evidence](https://docs.todesk.com/linux.html) (First party)
- [Product or indicator evidence](https://lolrmm.io/tools/todesk/) (Third party)
- [LOLRMM ToDesk record](https://lolrmm.io/tools/todesk/) (Third party; source lead and any attributed indicators)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (Third party)
