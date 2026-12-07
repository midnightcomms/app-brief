---
title: 1E Client
slug: onee-client
vendor: 1E Limited
website: https://www.1e.com/
summary: TeamViewer DEX endpoint agent for real-time diagnostics, remediation, and
  optional content distribution.
category: rmm
supported_os:
- name: Windows
  scope: 1E Client service on supported Windows desktop and server editions.
  source: https://docs.1e.com/en/Content/home/support/supported-platforms.htm
  source_party: first-party
- name: macOS
  scope: 1E Client background service installed from the macOS package; feature set
    differs from Windows.
  source: https://docs.1e.com/en/Content/client/installation/deploying-1e-client-on-macos-mt.htm
  source_party: first-party
- name: Linux
  scope: 1E Client daemon installed from supported RPM/DEB packages; platform features
    only.
  source: https://docs.1e.com/en/Content/client/installation/deploying-1e-client-on-linux.htm
  source_party: first-party
indicators:
  binaries:
  - value: 1E.Client.exe
    role: Core Windows 1E Client service executable
    source: https://docs.1e.com/en/Content/client/requirements/platform-client-requirements-mt.htm
    source_party: first-party
    detect: true
  - value: NomadBranch.exe
    role: Optional Windows content-distribution module; disabled by default in some
      releases
    source: https://www.teamviewer.com/en/global/resources/trust-center/security-bulletins/tv-2026-1001/
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files\1E\Client\
    role: Default Windows client program directory
    source: https://docs.1e.com/en/Content/client/requirements/platform-client-requirements-mt.htm
    source_party: first-party
    detect: true
  - value: C:\ProgramData\1E\Client\
    role: Windows client state/data directory
    source: https://docs.1e.com/en-1/Content/client/requirements/common-client-requirements.htm
    source_party: first-party
    detect: false
  domains: []
  certificates: []
recent_research: []
updated: '2026-12-07'
updated_utc: '2026-12-07T17:08:56Z'
platform_indicators:
  macOS:
    processes:
    - value: 1E.Client
      role: macOS client executable in 1E Client.app
      source: https://docs.1e.com/en/Content/client/installation/deploying-1e-client-on-macos-mt.htm
      source_party: first-party
      detect: true
    paths:
    - value: /Applications/1E Client.app/Contents/MacOS/1E.Client
      role: Typical macOS client executable path
      source: https://docs.1e.com/en/Content/client/installation/deploying-1e-client-on-macos-mt.htm
      source_party: first-party
      detect: true
    - value: /Library/Application Support/1E/Client/
      role: macOS client configuration and support files
      source: https://docs.1e.com/en/Content/client/installation/deploying-1e-client-on-macos-mt.htm
      source_party: first-party
      detect: false
  Linux:
    processes:
    - value: 1E.Client
      role: Linux 1E Client daemon
      source: https://docs.1e.com/en/Content/client/installation/deploying-1e-client-on-linux.htm
      source_party: first-party
      detect: true
    paths:
    - value: /usr/sbin/1E.Client
      role: Linux client executable path in vendor command example
      source: https://docs.1e.com/en/Content/client/installation/deploying-1e-client-on-linux.htm
      source_party: first-party
      detect: true
    - value: /etc/1E/Client/
      role: Linux configuration and client certificate directory
      source: https://docs.1e.com/en/Content/client/installation/deploying-1e-client-on-linux.htm
      source_party: first-party
      detect: false
windows_process_path_guard: true
---

# 1E Client

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=1E%20Client). No exact current NVD CPE for this 1E Client/TeamViewer DEX endpoint package was established; older 1E and other TeamViewer product CPEs are excluded.

## Application brief

The 1E Client is TeamViewer DEX's endpoint execution and data-gathering component. It receives real-time questions and actions and supports selected modules such as content distribution, PXE, software shopping, and wake-up. Features vary by OS and enabled modules; the Linux/macOS packages do not imply Windows-only modules are present. [Client architecture](https://docs.1e.com/en-1/Content/client/introducing-1e-client.htm).

## Endpoint footprint

The vendor documents the Windows `1E.Client.exe` service under `C:\Program Files\1E\Client`, the macOS `1E.Client` binary under `/Applications/1E Client.app/Contents/MacOS`, and the Linux daemon at `/usr/sbin/1E.Client`. Windows client data is under ProgramData; Mac and Linux keep configuration under their respective `/Library/Application Support/1E/Client` and `/etc/1E/Client` trees. Optional `NomadBranch.exe` content distribution requires module/version confirmation. No core macOS or Linux process gap remains, though platform feature parity differs.

**Windows executable names:** `1E.Client.exe`, `NomadBranch.exe` (context).  **Windows paths:** `C:\Program Files\1E\Client\`, `C:\ProgramData\1E\Client\` (context).  **macOS processes:** `1E.Client`.  **macOS paths:** `/Applications/1E Client.app/Contents/MacOS/1E.Client`, `/Library/Application Support/1E/Client/` (context).  **Linux processes:** `1E.Client`.  **Linux paths:** `/usr/sbin/1E.Client`, `/etc/1E/Client/` (context).

## Operating system support

- **Windows:** 1E Client service on supported Windows desktop and server editions. ([source](https://docs.1e.com/en/Content/home/support/supported-platforms.htm); first-party).
- **macOS:** 1E Client background service installed from the macOS package; feature set differs from Windows. ([source](https://docs.1e.com/en/Content/client/installation/deploying-1e-client-on-macos-mt.htm); first-party).
- **Linux:** 1E Client daemon installed from supported RPM/DEB packages; platform features only. ([source](https://docs.1e.com/en/Content/client/installation/deploying-1e-client-on-linux.htm); first-party).

## Network telemetry

Clients connect to a configured 1E/TeamViewer DEX Switch and Background Channel; cloud hostnames include customer-specific names and on-premises servers are operator-defined. The [Linux install guide](https://docs.1e.com/en/Content/client/installation/deploying-1e-client-on-linux.htm) gives port 443 as a current example. Collect the actual `SWITCH` and `BACKGROUNDCHANNELURL` values and validate mTLS/client certificates; do not treat example `acme.local` names as indicators.

## Signing certificates

The vendor says Windows MSIs, EXEs, and DLLs are signed by `1E Limited` using SHA-256 code-signing certificates chained to DigiCert Trusted G4 Code Signing RSA4096 SHA384 2021 CA1. The page does not establish a universal leaf thumbprint. Client authentication PFX certificates on macOS/Linux are deployment identities, not software signing certificates.

## Company and iconography

[Carlyle's sale announcement](https://www.carlyle.com/media-room/news-release-archive/carlyle-agrees-to-sell-1e-to-teamviewer) describes 1E as founded in 1997 and headquartered in London, UK. [TeamViewer's acquisition announcement](https://www.teamviewer.com/en/global/company/press/2024/teamviewer-to-acquire-1e/) identifies the subsequent parent; 1E's current product artwork is on its [site](https://www.1e.com/). Use 1E Limited as the product publisher rather than transferring TeamViewer's founding date to this subsidiary.

## Analyst notes

Use these artifacts as application-presence leads. Confirm the full image path, installation lineage, signer or package source, management tenant, and an approved support record before attributing an endpoint to authorized use. A name match alone cannot establish enrollment or malicious activity.

## TPRM intake considerations

Real-time actions and optional content distribution can execute code or move packages across endpoints. Request module inventory by OS, action approval and role controls, Switch/Background Channel trust and client certificate lifecycle, peer distribution boundaries, script logging, package validation, data residency, update signing, and offboarding/revocation evidence.

**Intake evidence requests**

- Show the managed endpoint installer, exact version, signer, and update provenance.
- Document remote-access authorization, roles, session audit logs, and retention.
- Explain data collected from endpoints, transfer destinations, residency, and deletion.
- Demonstrate offboarding, agent removal, and revocation of unattended access.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T17:08:56Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat or malware research published in the past six months was verified in this review. This is a research gap, not evidence of no abuse.

## Credits and sources

- [https://docs.1e.com/en/Content/home/support/supported-platforms.htm](https://docs.1e.com/en/Content/home/support/supported-platforms.htm) (First party)
- [https://docs.1e.com/en/Content/client/installation/deploying-1e-client-on-macos-mt.htm](https://docs.1e.com/en/Content/client/installation/deploying-1e-client-on-macos-mt.htm) (First party)
- [https://docs.1e.com/en/Content/client/installation/deploying-1e-client-on-linux.htm](https://docs.1e.com/en/Content/client/installation/deploying-1e-client-on-linux.htm) (First party)
- [https://docs.1e.com/en/Content/client/requirements/platform-client-requirements-mt.htm](https://docs.1e.com/en/Content/client/requirements/platform-client-requirements-mt.htm) (First party)
- [https://www.teamviewer.com/en/global/resources/trust-center/security-bulletins/tv-2026-1001/](https://www.teamviewer.com/en/global/resources/trust-center/security-bulletins/tv-2026-1001/) (First party)
- [https://docs.1e.com/en-1/Content/client/requirements/common-client-requirements.htm](https://docs.1e.com/en-1/Content/client/requirements/common-client-requirements.htm) (First party)
- [https://docs.1e.com/en-1/Content/client/introducing-1e-client.htm](https://docs.1e.com/en-1/Content/client/introducing-1e-client.htm) (First party)
- [https://www.carlyle.com/media-room/news-release-archive/carlyle-agrees-to-sell-1e-to-teamviewer](https://www.carlyle.com/media-room/news-release-archive/carlyle-agrees-to-sell-1e-to-teamviewer) (Third party)
- [https://www.teamviewer.com/en/global/company/press/2024/teamviewer-to-acquire-1e/](https://www.teamviewer.com/en/global/company/press/2024/teamviewer-to-acquire-1e/) (First party)
- [https://www.1e.com/](https://www.1e.com/) (First party)
- [https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=1E%20Client](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=1E%20Client) (Third party)
