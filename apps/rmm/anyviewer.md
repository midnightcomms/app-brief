---
title: AnyViewer
slug: anyviewer
vendor: AOMEI International Network Limited
website: https://www.anyviewer.com/
summary: Remote desktop client and Windows helper service for attended and account-based device access.
category: rmm
supported_os:
- name: Windows
  scope: Windows desktop and server agent/client builds.
  source: https://www.anyviewer.com/help/
  source_party: first-party
- name: macOS
  scope: Separate macOS remote desktop client; exact process and bundle path not verified.
  source: https://www.anyviewer.com/download.html
  source_party: first-party
indicators:
  binaries:
  - value: RCClient.exe
    role: Core Windows remote desktop client
    source: https://www.anyviewer.com/help/install-and-uninstall.html
    source_party: first-party
  - value: RCService.exe
    role: Windows service component
    source: https://www.anyviewer.com/help/install-and-uninstall.html
    source_party: first-party
  - value: AVCore.exe
    role: Core component named in vendor uninstall guidance
    source: https://www.anyviewer.com/help/install-and-uninstall.html
    source_party: first-party
  - value: AnyViewerSetup.exe
    role: Installer only, not a resident service
    source: https://www.manageengine.com/products/desktop-central/software-installation/silent_install_AnyViewer-%285.7.0%29.html
    source_party: third-party
    detect: false
  paths:
  - value: C:\Program Files (x86)\AnyViewer\
    role: Observed standard Windows installation folder
    source: https://mn-media.de/userfiles/downloads/Anleitung%20Fernwartung%20mit%20AnyViewer.pdf
    source_party: third-party
  domains:
  - value: anyviewer.com
    role: Public product and login domain; not agent-specific
    source: https://lolrmm.io/tools/anyviewer/
    source_party: third-party
    detect: false
  certificates: []
recent_research: []
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=AnyViewer
  scope_note: The reviewed exact AnyViewer NVD keyword query returned no CPE records. This is not evidence of zero
    vulnerabilities.
cve_snapshot:
  checked_utc: '2026-12-07T13:38:53Z'
  window_start_utc: '2026-06-07'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
updated: '2026-12-07'
updated_utc: '2026-12-07T13:38:53Z'
platform_indicators:
  macOS:
    processes: []
    paths: []
windows_process_path_guard: true
---

# AnyViewer

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=AnyViewer). The reviewed exact AnyViewer NVD keyword query returned no CPE records. This is not evidence of zero vulnerabilities.

## Application brief

AnyViewer provides interactive remote control and account-based one-click access to registered Windows or Mac devices. Its Windows package separates a desktop client from a helper service; installer filenames alone do not identify a resident installation.

## Endpoint footprint

The vendor uninstall guide explicitly names `RCClient.exe`, `AVCore.exe` and `RCService` as Windows processes. An independent support guide records `C:\Program Files (x86)\AnyViewer` as the install directory and AOMEI as the verified installer publisher. The vendor also offers a macOS build, but no current Mac process or absolute path was confirmed for detection.

## Operating system support

- **Windows:** Windows desktop and server agent/client builds. ([source](https://www.anyviewer.com/help/), First party).
- **macOS:** Separate macOS remote desktop client; exact process and bundle path not verified. ([source](https://www.anyviewer.com/download.html), First party).

## Network telemetry

The official product hostname is context-only because browser visits and downloads share it. No version-stable Windows or Mac relay FQDN was verified; network investigations should start from process-bound connection logs and account/session records.

## Signing certificates

LOLRMM and an independent Windows installation guide identify AOMEI International Network Limited as a signer or verified publisher. Confirm the leaf certificate on the installed version; the name is more durable than an older sample thumbprint.

## Company and iconography

AOMEI International Network Limited is identified in AOMEI licensing text as a Hong Kong company. AOMEI Technology says its broader brand began in 2009, but that date is not treated as the incorporation year of this legal entity. AnyViewer uses AOMEI-associated blue remote-access branding on its official download page.

## Analyst notes

Correlate `RCService.exe` persistence with account enrollment, machine ownership, and remote-session times. A shared installer or website domain is insufficient by itself to establish who initiated a connection.

## TPRM intake considerations

Review how the service handles unattended authorization, MFA, local consent, file transfer, support-account lifecycle, relay location, session recordings and event export. Ask for controls around installer signing, service auto-start and remote access after staff offboarding, and whether Mac controls match Windows.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T13:38:53Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat intelligence or security research article published in the past six months was verified during this review. This is a research gap, not a claim of no abuse.

## Sources and credits

- [Product or indicator evidence](https://www.anyviewer.com/) (First party)
- [Product or indicator evidence](https://www.aomeitech.com/company/eula/aomei-partition-assistant.html) (First party)
- [Product or indicator evidence](https://mn-media.de/userfiles/downloads/Anleitung%20Fernwartung%20mit%20AnyViewer.pdf) (Third party)
- [Product or indicator evidence](https://www.anyviewer.com/help/) (First party)
- [Product or indicator evidence](https://www.anyviewer.com/download.html) (First party)
- [Product or indicator evidence](https://www.anyviewer.com/help/install-and-uninstall.html) (First party)
- [Product or indicator evidence](https://www.manageengine.com/products/desktop-central/software-installation/silent_install_AnyViewer-%285.7.0%29.html) (Third party)
- [Product or indicator evidence](https://lolrmm.io/tools/anyviewer/) (Third party)
- [LOLRMM AnyViewer record](https://lolrmm.io/tools/anyviewer/) (Third party; source lead and any attributed indicators)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (Third party)
