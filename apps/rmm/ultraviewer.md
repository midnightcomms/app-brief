---
title: UltraViewer
slug: ultraviewer
vendor: ULTRALAB CO., LTD
website: https://www.ultraviewer.net/en/
summary: Windows remote desktop support client and service for attended assistance.
category: rmm
supported_os:
- name: Windows
  scope: Official Windows installer and service deployment guide.
  source: https://www.ultraviewer.net/en/faq.html%3Ffilter%3Dinstallation
  source_party: first-party
indicators:
  binaries:
  - value: UltraViewer_Desktop.exe
    role: Interactive remote-control desktop client.
    source: https://tria.ge/260909-wzm4bs1wcv/behavioral1
    source_party: third-party
  - value: UltraViewer_Service.exe
    role: Persistent Windows helper service.
    source: https://tria.ge/260909-wzm4bs1wcv/behavioral1
    source_party: third-party
  paths:
  - value: C:\Program Files (x86)\UltraViewer\UltraViewer_Desktop.exe
    role: Installed desktop image observed in September 2026 sandbox.
    source: https://tria.ge/260909-wzm4bs1wcv/behavioral1
    source_party: third-party
  - value: C:\Program Files (x86)\UltraViewer\UltraViewer_Service.exe
    role: Installed service image observed in September 2026 sandbox.
    source: https://tria.ge/260909-wzm4bs1wcv/behavioral1
    source_party: third-party
  domains: []
  certificates: []
windows_process_path_guard: true
recent_research: []
updated: '2026-12-07'
updated_utc: '2026-12-07T13:06:26Z'
---

# UltraViewer

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ultraviewer). No exact product CPE was verified from the available NVD query at review time; the API was rate-limited for some searches. This is not evidence of absence or zero CVEs.

## Application brief

UltraViewer is a Windows remote desktop tool for attended support. The installed desktop program exchanges a session ID/password with a helper service so a technician can control the user’s screen and transfer files. [LOLRMM](https://lolrmm.io/) includes this product in its RMM catalog; endpoint details below are separately scoped to their cited sources.

## Endpoint footprint

The vendor documents installation under `%ProgramFiles(x86)%\UltraViewer`; a September 2026 sandbox run independently shows `UltraViewer_Desktop.exe` and `UltraViewer_Service.exe` at the expected 32-bit program path. Red Canary’s remote-admin list also names both processes. No supported macOS/Linux endpoint was verified.

## Operating system support

Windows: Official Windows installer and service deployment guide.

## Network telemetry

The product uses UltraViewer-managed rendezvous infrastructure for session setup; the public download website is not a stable agent-only destination. Network detections require session-specific host validation before use.

## Signing certificates

A current product-specific executable signature with full leaf certificate identity was not verified. The installed image should be inspected locally because filenames alone can be copied by other software.

## Company and iconography

The official UltraViewer site supplies the blue remote-access branding and application icon. Its current contact page names ULTRALAB CO., LTD in Hanoi, Vietnam as the global distributor; older vendor material names DucFabulous. A verified incorporation year for the current entity was not found.

## Analyst notes

An unattended service or support session outside a ticket window warrants investigation. Review install time, connection ID/session logs, user approval, launched child processes and file transfers.

## TPRM intake considerations

Request support-session consent, technician identity/MFA, session recording and retention, unattended mode policy, file-transfer restrictions, relay location, update/signing cadence, incident response and uninstall process.

**Intake evidence requests**

- Who can initiate an UltraViewer session and how is user consent documented?
- What prevents unattended service use outside approved support windows?
- Provide session/file-transfer logs, relay location and retention terms.
- How are service binaries and saved credentials removed after support?

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T13:06:26Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat intelligence or security research article published in the past six months was verified during this review. This is a research gap, not a claim of no abuse.

## Credits and sources

- [UltraViewer installation guide](https://www.ultraviewer.net/en/200000186-deploying-software-installations-through-group-policy-object-gpo-without-msi-file.html) (First Party)
- [UltraViewer contact and company](https://www.ultraviewer.net/en/contact.html) (First Party)
- [September 2026 sandbox run](https://tria.ge/260909-wzm4bs1wcv/behavioral1) (Third Party)
- [Red Canary remote-admin inventory](https://github.com/redcanaryco/surveyor/blob/master/definitions/remote-admin.json) (Third Party)
- [LOLRMM UltraViewer record](https://lolrmm.io/tools/ultraviewer/) (Third Party)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (Third party)
