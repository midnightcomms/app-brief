---
title: DWService
slug: dwservice
summary: Cross-platform DWAgent host for browser-based remote screen, file, process and shell access.
vendor: DWSNET S.r.l.
website: https://www.dwservice.net/
category: rmm
updated: '2026-12-07'
updated_utc: '2026-12-07T13:42:51Z'
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=DWService
  scope_note: An exact product CPE mapping was not established during this review. The public API was rate limited;
    this is not a claim that no CPE or CVEs exist.
cve_snapshot:
  checked_utc: '2026-12-07T13:42:51Z'
  window_start_utc: '2026-06-07'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
supported_os:
- name: Windows
  scope: Installed or on-the-fly DWAgent for remote access.
  source: https://docs.dwservice.net/docs/site/basic-definitions/path/
  source_party: first-party
- name: macOS
  scope: Installed DWAgent with Accessibility and Screen Recording grants.
  source: https://docs.dwservice.net/docs/site/agent-installation-step-by-step/macos/macos-install-the-agent-with-code/
  source_party: first-party
- name: Linux
  scope: Installed DWAgent system service under the documented default root.
  source: https://docs.dwservice.net/docs/site/troubleshootfaq/how-do-i-manually-remove-the-agent-on-a-linux/
  source_party: first-party
recent_research: []
indicators:
  binaries:
  - value: dwagent.exe
    role: Windows DWAgent component recorded by LOLRMM.
    source: https://lolrmm.io/tools/dw-service/
    source_party: third-party
  - value: dwagsvc.exe
    role: Windows service component recorded by LOLRMM.
    source: https://lolrmm.io/tools/dw-service/
    source_party: third-party
  - value: dwaglnc.exe
    role: Windows launch component; contextual artifact.
    source: https://lolrmm.io/tools/dw-service/
    source_party: third-party
    detect: false
  paths:
  - value: C:\Program Files\DWAgent
    role: Default Windows installed-agent root.
    source: https://docs.dwservice.net/docs/site/basic-definitions/path/
    source_party: first-party
  domains:
  - value: dwservice.net
    role: Service and browser portal namespace.
    source: https://lolrmm.io/tools/dw-service/
    source_party: third-party
    detect: false
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: dwagsvc
      role: Installed DWAgent service binary.
      source: https://docs.dwservice.net/docs/site/troubleshootfaq/how-do-i-manually-remove-the-agent-on-a-linux/
      source_party: first-party
    paths:
    - value: /usr/share/dwagent/native/dwagsvc
      role: Default Linux service executable path.
      source: https://docs.dwservice.net/docs/site/troubleshootfaq/how-do-i-manually-remove-the-agent-on-a-linux/
      source_party: first-party
    - value: /etc/dwagent
      role: Linux service registration file.
      source: https://docs.dwservice.net/docs/site/troubleshootfaq/how-do-i-manually-remove-the-agent-on-a-linux/
      source_party: first-party
      detect: false
  macOS:
    processes: []
    paths:
    - value: /Library/DWAgent/native/DWAgentSvc.app
      role: Native service app bundle requiring macOS privacy grants.
      source: https://docs.dwservice.net/docs/site/agent-installation-step-by-step/macos/macos-install-the-agent-with-code/
      source_party: first-party
    - value: /Library/DWAgent
      role: Default installed-agent root.
      source: https://docs.dwservice.net/docs/site/basic-definitions/path/
      source_party: first-party
      detect: false
windows_process_path_guard: true
---

# DWService

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=DWService). An exact product CPE mapping was not established during this review. The public API was rate limited; this is not a claim that no CPE or CVEs exist.

## Application brief

DWService installs a DWAgent on a managed computer and exposes Screen, Files and Folders, Resources, Shell and log viewing through an authenticated web portal. The agent can be installed persistently or run temporarily. The default Windows, macOS and Linux roots are vendor documented and user-selectable, so a folder match is a scoped indication of an installed deployment, while a temporary run may live under the OS temporary directory.

## Endpoint footprint

**Windows processes and executables**

- `dwagent.exe` — Windows DWAgent component recorded by LOLRMM. ([third party](https://lolrmm.io/tools/dw-service/)).
- `dwagsvc.exe` — Windows service component recorded by LOLRMM. ([third party](https://lolrmm.io/tools/dw-service/)).
- `dwaglnc.exe` — Windows launch component; contextual artifact. ([third party](https://lolrmm.io/tools/dw-service/)); context only.

**Windows folders and paths**

- `C:\Program Files\DWAgent` — Default Windows installed-agent root. ([first party](https://docs.dwservice.net/docs/site/basic-definitions/path/)).

**Linux process names**

- `dwagsvc` — Installed DWAgent service binary. ([first party](https://docs.dwservice.net/docs/site/troubleshootfaq/how-do-i-manually-remove-the-agent-on-a-linux/)).

**Linux executable paths and folders**

- `/usr/share/dwagent/native/dwagsvc` — Default Linux service executable path. ([first party](https://docs.dwservice.net/docs/site/troubleshootfaq/how-do-i-manually-remove-the-agent-on-a-linux/)).
- `/etc/dwagent` — Linux service registration file. ([first party](https://docs.dwservice.net/docs/site/troubleshootfaq/how-do-i-manually-remove-the-agent-on-a-linux/)); context only.

**macOS executable paths and folders**

- `/Library/DWAgent/native/DWAgentSvc.app` — Native service app bundle requiring macOS privacy grants. ([first party](https://docs.dwservice.net/docs/site/agent-installation-step-by-step/macos/macos-install-the-agent-with-code/)).
- `/Library/DWAgent` — Default installed-agent root. ([first party](https://docs.dwservice.net/docs/site/basic-definitions/path/)); context only.

The Windows rule combines the LOLRMM-reported agent/service image names with the vendor default `DWAgent` root. It will miss a relocated installation or on-the-fly execution. The macOS `DWAgentSvc.app` bundle and Linux `dwagsvc` path come from vendor installation and removal guides. Mac process basenames were not independently established; use bundle and privacy-grant events as investigative context.

## Operating system support

- **Windows:** Installed or on-the-fly DWAgent for remote access. ([first party](https://docs.dwservice.net/docs/site/basic-definitions/path/)).
- **macOS:** Installed DWAgent with Accessibility and Screen Recording grants. ([first party](https://docs.dwservice.net/docs/site/agent-installation-step-by-step/macos/macos-install-the-agent-with-code/)).
- **Linux:** Installed DWAgent system service under the documented default root. ([first party](https://docs.dwservice.net/docs/site/troubleshootfaq/how-do-i-manually-remove-the-agent-on-a-linux/)).

Only the listed endpoint OS scopes have been reviewed; operator browser and mobile access are separate.

## Network telemetry

The agent connects to DWService infrastructure, while operators use the website. The `dwservice.net` namespace is shared with login, downloads and documentation, so DNS alone does not establish installed agent presence. Confirm source process, long-lived outbound TLS and the associated DWService account/agent ID.

**Reviewed hostname leads**

- `dwservice.net` — Service and browser portal namespace. ([third party](https://lolrmm.io/tools/dw-service/)); context only.

## Signing certificates

LOLRMM reports **DWSNET srl** on a sampled Windows file with certificate thumbprint `4A13F46DEF2C9427898A46A88A6A2122ED106B37`. This is a sample-scoped signer observation, not a current cross-platform certificate chain. Inspect the local signature and package version.

## Company and iconography

The [publisher identifies itself](https://www.dwservice.net/it/about-us.html) as DWSNET S.r.l., based in Italy, and its legal terms list a Naples registered office. DWService uses a blue/white wordmark and cross-platform device imagery on the official site. Its corporate founding year was not established.

## Analyst notes

Differentiate an enrolled installed agent from an on-the-fly support session. Inspect service registration, `dwagent.log`, account enrollment, Shell access, file transfer and the macOS Accessibility/Screen Recording grants. Removal must account for alternate installation paths and temporary folders.

## TPRM intake considerations

Request DWSNET legal entity and DPA, subprocessors and regional processing locations. Review agent-to-portal authentication, MFA, per-agent grants, Shell and file-transfer policy, screen consent, encryption, session/audit retention, third-party operator access, update signing and offboarding that revokes agent IDs and deletes installed services.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T13:42:51Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat or security research story published in the past six months was verified in this review. This is a research gap, not evidence of no abuse or vulnerabilities.

## Sources and credits

- [LOLRMM product record](https://lolrmm.io/tools/dw-service/) (third party; research lead and contributor credit)
- [LOLRMM contributors and project](https://lolrmm.io/about/) (third party)
- [DWAgent default paths](https://docs.dwservice.net/docs/site/basic-definitions/path/) (first party)
- [DWAgent Linux service removal](https://docs.dwservice.net/docs/site/troubleshootfaq/how-do-i-manually-remove-the-agent-on-a-linux/) (first party)
- [DWAgent macOS privacy installation](https://docs.dwservice.net/docs/site/agent-installation-step-by-step/macos/macos-install-the-agent-with-code/) (first party)
- [DWService product and feature overview](https://www.dwservice.net/en/) (first party)
- [DWSNET company details](https://www.dwservice.net/it/about-us.html) (first party)
