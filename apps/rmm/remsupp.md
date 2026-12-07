---
title: RemSupp
slug: remsupp
category: rmm
summary: Electron-based attended remote support client with screen sharing and file
  transfer.
vendor: RemSupp
website: https://remsupp.com/
supported_os:
- name: Windows
  scope: Installed Electron remote-desktop client in the current user profile.
  source: https://remsupp.com/downloads/
  source_party: first-party
- name: macOS
  scope: Publisher download packages for Apple Silicon and Intel Macs; resident image/path
    not established.
  source: https://remsupp.com/downloads/
  source_party: first-party
- name: Linux
  scope: Publisher downloads for Debian/Ubuntu and Red Hat/Fedora; resident image/path
    not established.
  source: https://remsupp.com/downloads/
  source_party: first-party
indicators:
  binaries:
  - value: RemSupp.exe
    role: Electron remote-support client observed running from a user install.
    source: https://any.run/report/cfad261a69fbd845d726e0428d47639f21eb465362c50534febd206b4d009be4/90aeb358-465e-4a19-81ca-411ea3f7ba3b
    source_party: third-party
  paths:
  - value: C:\Users\*\AppData\Local\Programs\RemSupp\RemSupp.exe
    role: Per-user installation image; wildcard profile segment is context only for
      path hunting.
    source: https://any.run/report/cfad261a69fbd845d726e0428d47639f21eb465362c50534febd206b4d009be4/90aeb358-465e-4a19-81ca-411ea3f7ba3b
    source_party: third-party
    detect: false
  - value: C:\Users\*\AppData\Roaming\RemSupp
    role: Electron user data directory; context only.
    source: https://any.run/report/cfad261a69fbd845d726e0428d47639f21eb465362c50534febd206b4d009be4/90aeb358-465e-4a19-81ca-411ea3f7ba3b
    source_party: third-party
    detect: false
  domains:
  - value: api.remsupp.com
    role: Product service, relay, or distribution host; pair with endpoint process
      and approved tenant.
    source: https://lolrmm.io/tools/remsupp/
    source_party: third-party
  - value: download.remsupp.com
    role: Installer and update distribution host; context only, not a verified remote-session
      destination.
    source: https://lolrmm.io/tools/remsupp/
    source_party: third-party
    detect: false
  certificates: []
windows_process_path_guard: false
recent_research: []
updated: '2026-12-07'
updated_utc: '2026-12-07T13:08:44Z'
---

# RemSupp

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=RemSupp). No exact current product mapping was verified in the reviewed NVD keyword search. Family-name and unrelated-product hits were excluded; recheck the dictionary before treating this as a zero-CVE result.

## Application brief

RemSupp provides Windows, macOS and Linux remote-support clients. The reviewed Windows build is an Electron desktop application distributed by an installer; its per-user install layout differs from machine-wide SYSTEM-service RMM agents. A helper/updater may run from the user profile during installation and update. [RemSupp](https://remsupp.com/) publishes the product; [LOLRMM](https://lolrmm.io/tools/remsupp/) provides the RMM research lead.

## Endpoint footprint

**Windows processes and executables**

- `RemSupp.exe` — Electron remote-support client observed running from a user install. ([third party](https://any.run/report/cfad261a69fbd845d726e0428d47639f21eb465362c50534febd206b4d009be4/90aeb358-465e-4a19-81ca-411ea3f7ba3b))

**Windows folders and paths**

- `C:\Users\*\AppData\Local\Programs\RemSupp\RemSupp.exe` — Per-user installation image; wildcard profile segment is context only for path hunting. ([third party](https://any.run/report/cfad261a69fbd845d726e0428d47639f21eb465362c50534febd206b4d009be4/90aeb358-465e-4a19-81ca-411ea3f7ba3b))
- `C:\Users\*\AppData\Roaming\RemSupp` — Electron user data directory; context only. ([third party](https://any.run/report/cfad261a69fbd845d726e0428d47639f21eb465362c50534febd206b4d009be4/90aeb358-465e-4a19-81ca-411ea3f7ba3b))

**macOS evidence gap.** The publisher offers Intel and Apple Silicon packages, but a stable resident executable or folder path was not verified here. No macOS process/path detection is generated.

**Linux evidence gap.** The publisher offers Debian/Ubuntu and Red Hat/Fedora packages, but a stable resident executable or folder path was not verified here. No Linux process/path detection is generated.

## Operating system support

**Windows**, **macOS**, **Linux** are covered by the linked product support evidence. Scope and install layout can differ by release.

## Network telemetry

LOLRMM records api.remsupp.com and download.remsupp.com as API and distribution hosts. Browser activity to either host alone is weaker evidence than RemSupp.exe initiating the traffic. Confirm the account and technician tenant.

**Reviewed hostname leads**

- `api.remsupp.com` — Product service, relay, or distribution host; pair with endpoint process and approved tenant. ([third party](https://lolrmm.io/tools/remsupp/))
- `download.remsupp.com` — Installer and update distribution host; context only, not a verified remote-session destination. ([third party](https://lolrmm.io/tools/remsupp/))

## Signing certificates

A reviewed source reports the signer name **RemSupp Michał Zarach** for a product sample ([source](https://lolrmm.io/tools/remsupp/)). This is a sample-scoped publisher identity, not a reusable leaf certificate or permission to allow every signed binary. No full leaf certificate chain, serial, SHA-256 fingerprint and expiry were verified for this brief. Validate the installed file's signature before relying on the signer.

## Company and iconography

The public site brands the product as RemSupp and offers clients for all three desktop OS families. An Apple App Store listing identifies developer Michał Zarach and a Poland address; the corporate founding year remains unverified. The Windows installer has been reported with a signer name containing Michał Zarach. Use the product icon from the official site as visual context, not an executable identifier.

## Analyst notes

Treat a user-profile RemSupp.exe start as an attended-support lead. Check the user who launched it, download source, installed version, session invitation, destination tenant, recent file transfers and whether the session was approved. Electron subprocesses share the same filename.

## TPRM intake considerations

Ask whether use is attended only or persistent, how remote users authenticate, whether consent and session recording are enforced, what files or clipboard data can cross the session, where logs reside, data retention, subprocessor locations, and account offboarding. Require deployment through an approved software channel.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T12:59:08Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific malware or security research story published in the six months from 2026-06-07 through 2026-12-07 UTC was verified in this review. This is a research gap, not evidence of no abuse or security issues.

## Credits and sources

- [RemSupp desktop downloads](https://remsupp.com/downloads/) (first party; OS support)
- [LOLRMM RemSupp record](https://lolrmm.io/tools/remsupp/) (third party; source lead and contributor credit)
- [LOLRMM contributors and project](https://lolrmm.io/about/) (third party)
- [RemSupp sandbox execution](https://any.run/report/cfad261a69fbd845d726e0428d47639f21eb465362c50534febd206b4d009be4/90aeb358-465e-4a19-81ca-411ea3f7ba3b) (third party)
