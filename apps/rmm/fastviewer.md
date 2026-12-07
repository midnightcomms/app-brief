---
title: Matrix42 FastViewer
slug: fastviewer
summary: Windows and macOS attended-support modules and resident FastViewer Remoted Agent.
vendor: Matrix42 GmbH (FastViewer)
website: https://www.matrix42.com/en/fastviewer
category: rmm
updated: '2026-12-07'
updated_utc: '2026-12-07T13:42:33Z'
supported_os:
- name: Windows
  scope: FastViewer Master and Client modules plus the installed unattended Remoted Agent.
  source: https://docs.matrix42.com/1070257_matrix42-apps/3486787_matrix42-fastviewer
  source_party: first-party
- name: macOS
  scope: FastViewer Master and Client apps plus the Remoted Agent under Application Support.
  source: https://docs.matrix42.com/1070257_matrix42-apps/3486787_matrix42-fastviewer
  source_party: first-party
indicators:
  binaries:
  - value: FastRemoteService.exe
    role: Windows resident remote-support service.
    source: https://www.processchecker.com/file/FastRemoteService.exe.html
    source_party: third-party
  - value: FastTray.exe
    role: Windows Remoted Agent tray utility; optional and may be disabled.
    source: https://docs.matrix42.com/en_US/1048016_fastviewer/3687970_fastviewer-infrastructure-updates
    source_party: first-party
  - value: FastMaster.exe
    role: Windows technician Master module; may be portable.
    source: https://docs.matrix42.com/1070257_matrix42-apps/3486787_matrix42-fastviewer
    source_party: first-party
    detect: false
  - value: FastClient.exe
    role: Windows attended Client module; may be portable.
    source: https://lolrmm.io/tools/fastviewer/
    source_party: third-party
    detect: false
  paths:
  - value: C:\Program Files (x86)\fastviewer Remoted Service\
    role: Vendor-documented Remoted Agent directory for FastTray; observed FastRemoteService builds also use it.
    source: https://docs.matrix42.com/en_US/1048016_fastviewer/3687970_fastviewer-infrastructure-updates
    source_party: first-party
  - value: C:\Program Files\fastviewer Remote-Service\
    role: Version 3.34 silent-install default.
    source: https://docs.matrix42.com/en_US/3933255_version-3340020-win
    source_party: first-party
  - value: C:\Program Files\fastviewer Remote Service\
    role: Version 3.34 very-silent install default; spacing differs from the silent option.
    source: https://docs.matrix42.com/en_US/3933255_version-3340020-win
    source_party: first-party
  domains:
  - value: portal.fastviewer.com
    role: Administrator portal and profile downloads, not a unique agent session destination.
    source: https://docs.matrix42.com/1070257_matrix42-apps/3486787_matrix42-fastviewer
    source_party: first-party
    detect: false
  certificates: []
recent_research: []
platform_indicators:
  macOS:
    processes:
    - value: FastClient
      role: Attended macOS Client app.
      source: https://docs.matrix42.com/1070257_matrix42-apps/3486787_matrix42-fastviewer
      source_party: first-party
    - value: FastMaster
      role: macOS technician Master app.
      source: https://docs.matrix42.com/1070257_matrix42-apps/3486787_matrix42-fastviewer
      source_party: first-party
    paths:
    - value: /Applications/FastClient.app
      role: Vendor-documented attended Client bundle location.
      source: https://docs.matrix42.com/1070257_matrix42-apps/3486787_matrix42-fastviewer
      source_party: first-party
    - value: /Applications/FastMaster.app
      role: Vendor-documented Master bundle location.
      source: https://docs.matrix42.com/1070257_matrix42-apps/3486787_matrix42-fastviewer
      source_party: first-party
    - value: /Library/Application Support/com.fastviewer.remote
      role: Vendor-documented Remoted Agent install tree; exact resident executable name is not established.
      source: https://docs.matrix42.com/1070257_matrix42-apps/3486787_matrix42-fastviewer
      source_party: first-party
      detect: false
windows_process_path_guard: true
---

# Matrix42 FastViewer

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=FastViewer). An exact current FastViewer product CPE was not established during this review; similarly named Android malware is a separate product.

## Application brief

FastViewer is Matrix42 remote assistance with distinct roles: Master initiates sessions, Client joins attended sessions, and the Remoted Agent supports installed unattended access. The 2026 Windows release added ARM-native agent installers and the ability to install multiple agents with separate serial numbers. This card distinguishes the resident agent from temporary Master and Client modules.

## Operating system support

Windows and macOS are vendor-documented for Master, Client and Remoted Agent deployments. Linux desktop support was not established in the reviewed FastViewer documentation. macOS app bundles and the resident agent tree are documented separately; no exact macOS agent executable name is inferred from a bundle identifier.

## Endpoint footprint

Matrix42 names FastMaster.exe for the Windows operator and FastMaster/FastClient macOS bundles under /Applications. Its 2026 infrastructure note gives the Windows FastTray.exe path, while a third-party process inventory ties FastRemoteService.exe to the same agent directory. Matrix42 release notes identify two current Windows setup defaults whose hyphen/space differ. The Remoted Agent on macOS is under /Library/Application Support/com.fastviewer.remote; inspect launch agents and actual executable metadata for the resident process.

## Network telemetry

The portal.fastviewer.com host is a management/download portal and is deliberately context-only. Sessions may use Matrix42 cloud services or an on-premises WebConference server selected by the tenant. No universal Remoted Agent relay hostname was verified, so network hunting should start with the signed process and the configured tenant/server list.

## Signing certificates

LOLRMM lists FastViewer GmbH as an observed signer on historical samples. Matrix42 macOS management documentation specifies Apple Team ID N646HVZ2KR in code requirements for FastClient, FastMaster and GUI Agent bundles. Those code requirements identify an expected publisher team; they are not a current leaf certificate for every installed build. Verify the Windows Authenticode and macOS notarization state locally.

## Company and iconography

FastViewer was founded in October 2006 in Neumarkt, Germany, according to an archived company brochure. The product is now marketed under Matrix42, which acquired FastViewer; older signed binaries may carry FastViewer GmbH while current publisher paperwork names Matrix42. The product retains the FastViewer name and a blue/orange remote-session visual identity on Matrix42 pages.

## Analyst notes

A resident FastRemoteService.exe or macOS Remoted Agent tree means more than a one-time FastClient launch. Assess tenant serial number, service startup, unattended policy, installed versions, file-transfer and PowerShell/CMD session logs. Matrix42 allows multiple agent instances, so one endpoint may map to several support tenants.

## TPRM intake considerations

Ask for the cloud versus on-premises relay topology, tenant and operator identity controls, MFA, consent and unattended approval, session recording, file-transfer and shell controls, tenant separation for multiple agents, retention, geographic processing, incident notification and support access. Check signed installer provenance, macOS PPPC and screen recording entitlements, and the 2026 agent update and uninstall process.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence or malware research story published in the past six months was verified. An unrelated Android malware family named FastViewer must not be attributed to Matrix42 FastViewer.

## Sources and credits

LOLRMM is the lead catalog source for this profile. Endpoint, publisher and security claims are scoped to the linked evidence below.

- [LOLRMM FastViewer record](https://lolrmm.io/tools/fastviewer/) (Third Party)
- [Matrix42 FastViewer integration, macOS paths and code requirements](https://docs.matrix42.com/1070257_matrix42-apps/3486787_matrix42-fastviewer) (First Party)
- [Matrix42 2026 Windows agent release notes](https://docs.matrix42.com/en_US/3933255_version-3340020-win) (First Party)
- [Matrix42 FastTray installation path](https://docs.matrix42.com/en_US/1048016_fastviewer/3687970_fastviewer-infrastructure-updates) (First Party)
- [Observed FastRemoteService installation variants](https://www.processchecker.com/file/FastRemoteService.exe.html) (Third Party)
- [FastViewer company brochure and founding date](https://www.diehl-software.de/fileadmin/download/fastviewer_produktmappe_de.pdf#page=3) (Third Party)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (Third Party)
