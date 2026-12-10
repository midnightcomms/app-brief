---
title: Admin By Request
slug: admin-by-request
category: endpoint-security
summary: FastTrack Software endpoint privilege management, remote support, and workstation access agent for Windows,
  macOS, and Linux.
vendor: FastTrack Software
website: https://www.adminbyrequest.com/
supported_os:
- name: Windows
  scope: Admin By Request endpoint client versions 8.4–8.6 in published file inventory.
  source: https://docs.adminbyrequest.com/support/tech-notes/abr-files-installed.htm
  source_party: first-party
- name: macOS
  scope: Admin By Request Mac client and system extension.
  source: https://docs.adminbyrequest.com/support/tech-notes/abr-files-installed.htm
  source_party: first-party
- name: Linux
  scope: Admin By Request Linux 4.1 client for listed Ubuntu and RHEL-family desktops.
  source: https://docs.adminbyrequest.com/endpoints/Linux/install.htm
  source_party: first-party
indicators:
  binaries:
  - value: AdminByRequest.exe
    role: Windows endpoint client and tray component
    source: https://docs.adminbyrequest.com/support/tech-notes/abr-files-installed.htm
    source_party: first-party
  - value: MessageBus.exe
    role: Windows support service; supplemental
    source: https://docs.adminbyrequest.com/support/tech-notes/abr-files-installed.htm
    source_party: first-party
    detect: false
  - value: Shell.exe
    role: Windows helper; supplemental
    source: https://docs.adminbyrequest.com/support/tech-notes/abr-files-installed.htm
    source_party: first-party
    detect: false
  - value: BrowserExtension.exe
    role: Windows 8.6 browser helper; version-specific
    source: https://docs.adminbyrequest.com/support/tech-notes/abr-files-installed.htm
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files (x86)\FastTrack Software\Admin By Request\AdminByRequest.exe
    role: Windows client image in 8.4–8.6 inventory
    source: https://docs.adminbyrequest.com/support/tech-notes/abr-files-installed.htm
    source_party: first-party
  - value: C:\ProgramData\FastTrack Software\Admin By Request\
    role: Windows updater/data tree; context only
    source: https://docs.adminbyrequest.com/support/tech-notes/abr-files-installed.htm
    source_party: first-party
    detect: false
  domains: []
  certificates: []
windows_process_path_guard: true
platform_indicators:
  macOS:
    processes:
    - value: adminbyrequest
      role: Mac agent support executable
      source: https://docs.adminbyrequest.com/support/tech-notes/abr-files-installed.htm
      source_party: first-party
    - value: abrnotifier
      role: Mac user notification helper
      source: https://docs.adminbyrequest.com/support/tech-notes/abr-files-installed.htm
      source_party: first-party
      detect: false
    - value: abrremote
      role: Mac remote support helper
      source: https://docs.adminbyrequest.com/support/tech-notes/abr-files-installed.htm
      source_party: first-party
      detect: false
    paths:
    - value: /Library/adminbyrequest/adminbyrequest
      role: Mac agent support executable
      source: https://docs.adminbyrequest.com/support/tech-notes/abr-files-installed.htm
      source_party: first-party
    - value: /Applications/Admin By Request.app/
      role: Mac application bundle
      source: https://docs.adminbyrequest.com/support/tech-notes/abr-files-installed.htm
      source_party: first-party
      detect: false
  Linux:
    processes: []
    paths:
    - value: /etc/abr
      role: Linux client configuration directory; context only
      source: https://docs.adminbyrequest.com/endpoints/Linux/install.htm
      source_party: first-party
      detect: false
    - value: /var/log/abr
      role: Linux client logs; context only
      source: https://docs.adminbyrequest.com/endpoints/Linux/install.htm
      source_party: first-party
      detect: false
recent_research:
- title: 'ABR-MAC-26-01: Mac XPC privilege escalation'
  url: https://docs.adminbyrequest.com/security-advisories/abr-mac-26-01.htm
  published_utc: '2026-08-26'
  scope_note: Publisher advisory affects Mac versions before 5.3.
- title: 'ABR-MAC-26-02: Mac sudoers injection'
  url: https://docs.adminbyrequest.com/security-advisories/abr-mac-26-02.htm
  published_utc: '2026-08-26'
  scope_note: Publisher advisory affects Mac versions before 5.3 and depends on the first issue.
updated: '2026-12-10'
updated_utc: '2026-12-10T15:55:48Z'
---

# Admin By Request

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Admin%20By%20Request). No current NVD CPE dictionary record was verified for the cross-platform Admin By Request client. The two Mac CVEs are directly named in first-party advisories.

## Application brief

[Admin By Request](https://www.adminbyrequest.com/) is a locally installed agent for least-privilege elevation, administrator sessions, and related workstation access features. Its EPM, secure remote access, and workstation access modules can share the same endpoint family, so they are one card; enabled features depend on contract and policy.

## Endpoint footprint

The [publisher's file inventory](https://docs.adminbyrequest.com/support/tech-notes/abr-files-installed.htm) places `AdminByRequest.exe` under `C:\Program Files (x86)\FastTrack Software\Admin By Request\` for Windows 8.4–8.6. It also lists `MessageBus.exe`, `Shell.exe`, and, for 8.6, `BrowserExtension.exe`; these are supplemental and should not independently assert installation. On Mac the same inventory names `/Library/adminbyrequest/adminbyrequest`, the `/Applications/Admin By Request.app/` bundle, and optional `abrnotifier` and `abrremote` helpers. The [Linux installation guide](https://docs.adminbyrequest.com/endpoints/Linux/install.htm) confirms current 4.1 desktop distribution support, packages such as `abr-service`, executable placement under `/usr/bin`, configuration under `/etc/abr`, and logs under `/var/log/abr`. It does not bind a precise executable filename to `/usr/bin`, so no Linux process or broad `/usr/bin` detector is emitted; request a package manifest or inspect a managed host.

## Network telemetry

The [publisher's endpoint communication FAQ](https://docs.adminbyrequest.com/MicroContent/resources/MicroContent/micro-faq-security/which-ip-addresses-are-endpoints-communicating-with.htm) lists regional Windows, Mac, and Linux API hosts over outbound HTTPS 443. Because the host varies by region and platform, record the deployed tenant's actual `api`, `macapi`, or `linuxapi` hostname and correlate it with agent image, certificate, portal inventory, and policy heartbeat. A login to the public website does not prove endpoint installation.

## Signing certificates

The [publisher's Mac Platform SSO profile](https://docs.adminbyrequest.com/support/tech-notes/psso-mac/platform-sso-macos-config.htm) gives Apple Team ID `AU2ALARPUP` for the Admin By Request code requirement. No current Windows Authenticode subject, full Mac certificate fingerprint, serial, or Linux package-signing key was established. Verify installed packages before signer-only detections.

## Company and iconography

[FastTrack Software says](https://www.fasttracksoftware.com/About.aspx) it was founded in Denmark in 2006 and released Admin By Request later. Its offices now span North America and Europe; the founding year/country refer to the publisher, not the product release. The application shows a desktop or menu-bar icon when configured; use the [current product site](https://www.adminbyrequest.com/) for brand art and identify the local agent through package and process evidence.

## Analyst notes

Do not equate the `abr-service` Linux package name with a confirmed process image. Version 5.3 is the Mac fix boundary for two August 2026 local privilege-escalation advisories; neither advisory names Windows or Linux. Verify which modules are licensed and whether remote support is active before assigning data-flow risk.

## TPRM intake considerations

**Potential risk.** The client can grant temporary administrator rights and record privileged actions, and optional remote support changes who can access a device. Identity-provider mapping, approval bypass, and tenant administration have high impact.

**Questions and evidence to request.** Collect platform versions and package manifests, privileged-session approval workflow, IdP/MFA integration, emergency access, remote-support scope, command and screen capture policy, tenant region and API destinations, retention, admin roles, installer signing, update cadence, advisories, subcontractors, and offboarding rollback.

## CVEs published in the past six months

**Publisher advisory CVEs: at least 2.** The publisher's linked advisories assign these CVE IDs in the 2026-06-10 through 2026-12-10 UTC publication window; checked 2026-12-10T15:55:48Z. This list comes from product-scoped publisher advisories rather than a complete NVD CPE association; scores and affected versions come from the advisory when available. Verify the installed version before treating an endpoint as vulnerable. This is a minimum observed list.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-78237](https://docs.adminbyrequest.com/security-advisories/abr-mac-26-02.htm) | 2026-08-26 | Insufficient validation permits sudoers-file injection and persistent root access. [Vendor confirmation](https://docs.adminbyrequest.com/security-advisories/abr-mac-26-02.htm) | 7.8 (v3.1, High) |
| [CVE-2026-78236](https://docs.adminbyrequest.com/security-advisories/abr-mac-26-01.htm) | 2026-08-26 | A spoofed Apple-signed application can access the Mac agent XPC service and gain unauthorized elevation. [Vendor confirmation](https://docs.adminbyrequest.com/security-advisories/abr-mac-26-01.htm) | 8.8 (v3.1, High) |

## Threat intelligence and security research

Product-specific research and security updates reviewed over the six-month window:

- [ABR-MAC-26-01: Mac XPC privilege escalation](https://docs.adminbyrequest.com/security-advisories/abr-mac-26-01.htm) — 2026-08-26 UTC. Publisher advisory affects Mac versions before 5.3.
- [ABR-MAC-26-02: Mac sudoers injection](https://docs.adminbyrequest.com/security-advisories/abr-mac-26-02.htm) — 2026-08-26 UTC. Publisher advisory affects Mac versions before 5.3 and depends on the first issue.
