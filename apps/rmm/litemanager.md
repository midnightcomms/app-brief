---
title: LiteManager
slug: litemanager
summary: Windows remote administration suite with a Server host and Viewer/operator roles.
vendor: LiteManager Team
website: https://www.litemanager.com/
category: rmm
updated: '2026-12-07'
updated_utc: '2026-12-07T13:37:37Z'
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=LiteManager
  scope_note: NVD has the exact historical CPE `cpe:2.3:a:litemanager:litemanager:4.5.0:*:*:*:*:*:*:*` and an older
    2019 weak-permissions CVE for that version. A current-release product CPE and reliable six-month product-wide
    CVE count were not established; the 2019 CVE is outside this window.
  historical_only: true
cve_snapshot:
  checked_utc: '2026-12-07T13:37:37Z'
  window_start_utc: '2026-06-07'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
supported_os:
- name: Windows
  scope: LiteManager Server host and Viewer modules; QuickSupport may run without installation.
  source: https://www.litemanager.com/produkts/QuickSupport/
  source_party: first-party
recent_research: []
indicators:
  binaries:
  - value: ROMServer.exe
    role: Remote host/server executable for attended or unattended access.
    source: https://litemanager.com/support/help_en/Manual_installation/
    source_party: first-party
  - value: ROMFUSClient.exe
    role: Fast User Switching helper associated with Server.
    source: https://litemanager.com/support/help_en/Manual_installation/
    source_party: first-party
    detect: false
  - value: ROMViewer.exe
    role: Technician Viewer rather than managed endpoint.
    source: https://lolrmm.io/tools/litemanager/
    source_party: third-party
    detect: false
  paths:
  - value: C:\Windows\System32\romserver\ROMServer.exe
    role: Manual host installation example in the vendor guide.
    source: https://litemanager.com/support/help_en/Manual_installation/
    source_party: first-party
  - value: C:\Windows\System32\romserver\ROMFUSClient.exe
    role: Optional Server helper in the manual procedure.
    source: https://litemanager.com/support/help_en/Manual_installation/
    source_party: first-party
    detect: false
  domains:
  - value: litemanager.com
    role: Publisher website is not an agent-only check-in destination.
    source: https://lolrmm.io/tools/litemanager/
    source_party: third-party
    detect: false
  certificates: []
windows_process_path_guard: true
---

# LiteManager

## CPE and vulnerability identity

NVD CPE: **No current product CPE mapped**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=LiteManager). NVD has the exact historical CPE `cpe:2.3:a:litemanager:litemanager:4.5.0:*:*:*:*:*:*:*` and an older 2019 weak-permissions CVE for that version. A current-release product CPE and reliable six-month product-wide CVE count were not established; the 2019 CVE is outside this window.

## Application brief

LiteManager separates the Server installed on a remote Windows computer from the Viewer used by an operator. Its QuickSupport mode can run a Server executable without normal installation, while the manual installation guide shows how the Server service and helper are placed on disk. The catalog focuses on the remote Server presence, not the mere presence of an operator Viewer.

## Endpoint footprint

**Windows processes and executables**

- `ROMServer.exe` — Remote host/server executable for attended or unattended access. ([first party](https://litemanager.com/support/help_en/Manual_installation/)).
- `ROMFUSClient.exe` — Fast User Switching helper associated with Server. ([first party](https://litemanager.com/support/help_en/Manual_installation/)); context only.
- `ROMViewer.exe` — Technician Viewer rather than managed endpoint. ([third party](https://lolrmm.io/tools/litemanager/)); context only.

**Windows folders and paths**

- `C:\Windows\System32\romserver\ROMServer.exe` — Manual host installation example in the vendor guide. ([first party](https://litemanager.com/support/help_en/Manual_installation/)).
- `C:\Windows\System32\romserver\ROMFUSClient.exe` — Optional Server helper in the manual procedure. ([first party](https://litemanager.com/support/help_en/Manual_installation/)); context only.

The vendor manual documents `ROMServer.exe` in a System32 subfolder as one installation layout. QuickSupport may execute from an arbitrary directory, so a path-guarded detection covers that documented installed case but does not cover all portable sessions.

## Operating system support

- **Windows:** LiteManager Server host and Viewer modules; QuickSupport may run without installation. ([first party](https://www.litemanager.com/produkts/QuickSupport/)).

Only the listed endpoint OS scopes have been reviewed; operator browser and mobile access are separate.

## Network telemetry

Connections can be direct, routed or mediated by the product configuration. The bare publisher domain in LOLRMM is a discovery clue, not proof of an active host relay. Correlate the Server process with local listener/egress activity, the configured relay and technician session evidence.

**Reviewed hostname leads**

- `litemanager.com` — Publisher website is not an agent-only check-in destination. ([third party](https://lolrmm.io/tools/litemanager/)); context only.

## Signing certificates

No current full leaf certificate or signer subject for the LiteManager Server was established in the reviewed sources. Check the local binary signature and edition before treating a signer or unsigned state as a product-wide invariant.

## Company and iconography

The LiteManager Team publishes the product and its blue remote-desktop wordmark on the official site. The project’s corporate incorporation year and country were not independently established in this review; procurement should request the contracting legal entity and jurisdiction.

## Analyst notes

Separate `ROMServer.exe` on a managed endpoint from `ROMViewer.exe` on a technician workstation. Investigate service install, configured access IDs, portable QuickSupport launches, firewall changes and recent sessions. Default-directory detection is high precision but has a deliberate portable-mode gap.

## TPRM intake considerations

Ask how unattended Server access is authorized, whether operator MFA and per-device allowlists are supported, and who can use file transfer, command execution or screen recording. Review relay hosting, encryption, session logs, update trust, vendor support access and removal of portable or installed Server components after termination.

## CVEs published in the past six months

**NVD count: not established.** No current product CPE was mapped for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T13:37:37Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat or security research story published in the past six months was verified in this review. This is a research gap, not evidence of no abuse or vulnerabilities.

## Sources and credits

- [LOLRMM product record](https://lolrmm.io/tools/litemanager/) (third party; research lead and contributor credit)
- [LOLRMM product record](https://lolrmm.io/tools/lite-manager/) (third party; research lead and contributor credit)
- [LOLRMM contributors and project](https://lolrmm.io/about/) (third party)
- [LiteManager manual installation](https://litemanager.com/support/help_en/Manual_installation/) (first party)
- [LiteManager QuickSupport](https://www.litemanager.com/produkts/QuickSupport/) (first party)
