---
title: Supremo
slug: supremo
summary: Cross-platform remote desktop support with unattended Windows service and macOS client.
vendor: Nanosystems S.r.l.
website: https://www.supremocontrol.com/
category: rmm
updated: '2026-12-07'
updated_utc: '2026-12-07T13:38:13Z'
supported_os:
- name: Windows
  scope: Desktop client and optional unattended service.
  source: https://www.supremocontrol.com/support/tutorials/install-supremo-service/
  source_party: first-party
- name: macOS
  scope: Native client and boot-time unattended-access option.
  source: https://www.supremocontrol.com/support/tutorials/install-supremo-service/
  source_party: first-party
- name: Linux
  scope: Vendor-distributed remote desktop client; exact installed process path remains under review.
  source: https://www.supremocontrol.com/download-supremo/
  source_party: first-party
indicators:
  binaries:
  - value: Supremo.exe
    role: Windows interactive remote desktop client.
    source: https://www.supremocontrol.com/support/tutorials/how-to-run-supremo-multiple-instances-terminal-server/
    source_party: first-party
  - value: SupremoService.exe
    role: Windows unattended service process.
    source: https://www.supremocontrol.com/support/tutorials/how-to-run-supremo-multiple-instances-terminal-server/
    source_party: first-party
  paths:
  - value: C:\Program Files (x86)\Supremo\
    role: Vendor-documented Windows install folder.
    source: https://www.supremocontrol.com/support/tutorials/how-to-use-supremo-on-cloned-machines/
    source_party: first-party
  - value: C:\ProgramData\SupremoRemoteDesktop\
    role: Windows configuration and device identity data, not an executable image.
    source: https://www.supremocontrol.com/support/tutorials/how-to-use-supremo-on-cloned-machines/
    source_party: first-party
    detect: false
  domains:
  - value: supremocontrol.com
    role: Public product and support website; session relay is not proven by this host alone.
    source: https://www.supremocontrol.com/
    source_party: first-party
    detect: false
  certificates: []
recent_research: []
platform_indicators:
  macOS:
    processes:
    - value: Supremo
      role: Native macOS remote desktop client.
      source: https://www.supremocontrol.com/support/tutorials/how-to-change-supremo-options-using-a-command-line/
      source_party: first-party
    paths:
    - value: /Applications/Supremo.app/Contents/MacOS/Supremo
      role: Vendor-documented app executable path.
      source: https://www.supremocontrol.com/support/tutorials/how-to-change-supremo-options-using-a-command-line/
      source_party: first-party
  Linux:
    processes: []
    paths: []
windows_process_path_guard: true
---

# Supremo

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Supremo). No exact product CPE could be established while the NVD API was rate-limiting this review; CVE count remains unknown.

## Application brief

Supremo provides attended and unattended remote desktop sessions, file transfer and support workflows. Windows can run a user-session client alongside an optional service at session 0; macOS uses an application bundle and can be configured to start at boot. The vendor also distributes a Linux client, but the exact Linux runtime image and install path were not verified here.

## Operating system support

Windows and macOS process names and paths are documented below. Linux is a supported client platform, but the reviewed public material did not establish a package-specific process and path, so no Linux process detection is emitted.

## Endpoint footprint

The vendor names Supremo.exe and SupremoService.exe as Windows processes and documents C:\Program Files (x86)\Supremo as an install folder. The ProgramData SupremoRemoteDesktop directory stores device identity/configuration, not a safe standalone process indicator. The vendor command-line guide gives /Applications/Supremo.app/Contents/MacOS/Supremo for macOS.

## Network telemetry

Sessions are brokered by the vendor service, but the public support site is not a stable agent-only destination. No fixed per-session relay hostname was verified; network telemetry should be interpreted with connection logs and the assigned device ID rather than matching the product website.

## Signing certificates

LOLRMM reports Nanosystems S.r.l. as a signer on a sampled Windows build. The observed name does not establish the current leaf certificate or every platform package; verify the deployed signature locally.

## Company and iconography

Nanosystems is an Italian software house; an independent case study dates its founding to 1986. The vendor presents Supremo branding with a blue/orange remote desktop mark on its official site and identifies Nanosystems S.r.l. in its license agreement.

## Analyst notes

SupremoService.exe in session 0 can indicate unattended access. Review when it was installed, technician ID and MFA, saved secondary passwords, startup setting, file transfers, and child processes. A copied filename or download-page visit alone is not proof of an active remote session.

## TPRM intake considerations

Ask for technician authentication and MFA, unattended password/allowlist controls, consent workflow, service privileges, session recording and export, data retention, relay geography, software-update signing, incident notification, and offboarding steps. Validate how Nanosystems handles support access to customer session metadata and whether Linux client telemetry can be audited at the same level as Windows and macOS.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific security or malware research article published in the past six months was verified in this review. Treat this as a research gap, not a claim of absence.

## Sources and credits

LOLRMM is the lead catalog source for this profile. Endpoint, publisher and security claims are scoped to the linked evidence below.

- [Supremo Windows and macOS unattended setup](https://www.supremocontrol.com/support/tutorials/install-supremo-service/) (First Party)
- [Supremo process roles](https://www.supremocontrol.com/support/tutorials/how-to-run-supremo-multiple-instances-terminal-server/) (First Party)
- [Supremo install and data folders](https://www.supremocontrol.com/support/tutorials/how-to-use-supremo-on-cloned-machines/) (First Party)
- [Supremo macOS command line](https://www.supremocontrol.com/support/tutorials/how-to-change-supremo-options-using-a-command-line/) (First Party)
- [Supremo license agreement](https://www.supremocontrol.com/eula-en/) (First Party)
- [Nanosystems company history](https://www.besharp.it/en/case-study/nanosystems/) (Third Party)
- [LOLRMM Supremo record](https://lolrmm.io/tools/supremo/) (Third Party)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (Third Party)
