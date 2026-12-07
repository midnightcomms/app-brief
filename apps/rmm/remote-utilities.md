---
title: Remote Utilities
slug: remote-utilities
vendor: Remote Utilities Pte. Ltd.
website: https://www.remoteutilities.com/
summary: Remote desktop Viewer, persistent Host and attended Agent with public or self-hosted relay.
category: rmm
supported_os:
- name: Windows
  scope: Viewer, unattended Host and on-demand Agent; RU Server is separate.
  source: https://www.remoteutilities.com/download/
  source_party: first-party
- name: macOS
  scope: Viewer, Host and Agent packages available.
  source: https://www.remoteutilities.com/download/
  source_party: first-party
- name: Linux
  scope: Viewer, Host and Agent packages available.
  source: https://www.remoteutilities.com/download/
  source_party: first-party
indicators:
  binaries:
  - value: rutserv.exe
    role: Persistent Windows Host service
    source: https://www.remoteutilities.com/support/docs/host-parameters/
    source_party: first-party
  - value: rutview.exe
    role: Windows Viewer image observed by LOLRMM
    source: https://lolrmm.io/tools/remote-utilities/
    source_party: third-party
  - value: rfusclient.exe
    role: Attended Windows Agent process named by vendor
    source: https://www.remoteutilities.com/about/csa.php
    source_party: first-party
  paths:
  - value: C:\Program Files\Remote Utilities - Host\
    role: Vendor 32-bit Windows Host directory
    source: https://www.remoteutilities.com/support/docs/installing-and-uninstalling/
    source_party: first-party
  - value: C:\Program Files (x86)\Remote Utilities - Host\
    role: Vendor 64-bit Windows Host directory
    source: https://www.remoteutilities.com/support/docs/installing-and-uninstalling/
    source_party: first-party
  domains:
  - value: internetid.ru
    role: Legacy public relay family reported by LOLRMM; current endpoint not verified
    source: https://lolrmm.io/tools/remote-utilities/
    source_party: third-party
    detect: false
  - value: remoteutilities.com
    role: Vendor website/download domain, context only
    source: https://www.remoteutilities.com/download/
    source_party: first-party
    detect: false
  certificates: []
recent_research: []
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Remote%20Utilities
  scope_note: An exact product CPE was not established in this review; NVD CPE API requests were rate-limited. This
    does not establish zero vulnerabilities.
cve_snapshot:
  checked_utc: '2026-12-07T13:47:34Z'
  window_start_utc: '2026-06-07'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
updated: '2026-12-07'
updated_utc: '2026-12-07T13:49:56Z'
platform_indicators:
  macOS:
    processes: []
    paths: []
  Linux:
    processes: []
    paths: []
---

# Remote Utilities

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Remote%20Utilities). An exact product CPE was not established in this review; NVD CPE API requests were rate-limited. This does not establish zero vulnerabilities.

## Application brief

Remote Utilities separates the technician Viewer, persistent remote Host and attended Agent. Windows, macOS and Linux packages are current, with feature differences by OS and version. Connections can be direct, use the public Internet-ID relay, or use a customer-hosted RU Server.

## Endpoint footprint

The vendor Host guide identifies Windows `rutserv.exe`, and its CSA page names `rfusclient.exe` for the attended Agent. Vendor uninstall documentation gives the Host folders as `C:\Program Files\Remote Utilities - Host` on 32-bit Windows and `C:\Program Files (x86)\Remote Utilities - Host` on 64-bit Windows. LOLRMM records `rutview.exe` as the Viewer. Current Mac/Linux packages are published, but this review did not verify their installed runtime names or paths; do not reuse Windows names for those platforms.

## Operating system support

- **Windows:** Viewer, unattended Host and on-demand Agent; RU Server is separate. ([source](https://www.remoteutilities.com/download/), First party).
- **macOS:** Viewer, Host and Agent packages available. ([source](https://www.remoteutilities.com/download/), First party).
- **Linux:** Viewer, Host and Agent packages available. ([source](https://www.remoteutilities.com/download/), First party).

## Network telemetry

Direct connections target administrator-chosen hosts; public Internet-ID and private RU Server deployments have different destinations. The old `internetid.ru` lead was not corroborated for current releases. Do not treat downloads from `remoteutilities.com` as agent egress.

## Signing certificates

The vendor states that installers and executables use a DigiCert EV code-signing certificate. A vendor support article names Remote Utilities LLC as a signer on its referenced files, while LOLRMM observed Remote Utilities Pte. Ltd. on Windows samples. These legal names may reflect edition or certificate changes; verify the installed leaf subject and version rather than pinning an old sample hash.

## Company and iconography

The vendor privacy notice identifies Remote Utilities Pte. Ltd. at a Singapore address. The exact corporate founding year was not established. The current site shows separate Viewer, Host, Agent and RU Server product iconography.

## Analyst notes

A `rutview.exe` hit means an operator console, while `rutserv.exe` is a persistent host and `rfusclient.exe` an attended support agent. Correlate role, Internet-ID/server choice, account authorization and session logs.

## TPRM intake considerations

Ask for Host unattended-password policy, Viewer address-book encryption, public versus self-hosted relay selection, MFA/consent, file transfer and terminal permissions, session logging, code-signing/update process, support access and RU Server patch ownership.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T13:47:34Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

[Remote Utilities Security Whitepaper](https://www.remoteutilities.com/resources/remote-utilities-security-whitepaper.pdf) (vendor, November 2026) describes current connection encryption, authentication, relay roles and platform-specific controls for Windows 7.9, macOS/Linux 2.1 and RU Server 3.5.6. It is a first-party architecture statement, not an independent security assessment or an abuse report.

## Sources and credits

- [Product or indicator evidence](https://www.remoteutilities.com/) (First party)
- [Product or indicator evidence](https://www.remoteutilities.com/about/privacy-policy.php) (First party)
- [Product or indicator evidence](https://www.remoteutilities.com/resources/remote-utilities-security-whitepaper.pdf) (First party)
- [Product or indicator evidence](https://www.remoteutilities.com/support/docs/network/) (First party)
- [Product or indicator evidence](https://www.remoteutilities.com/download/) (First party)
- [Product or indicator evidence](https://www.remoteutilities.com/support/docs/host-parameters/) (First party)
- [Vendor Host installation and uninstall paths](https://www.remoteutilities.com/support/docs/installing-and-uninstalling/) (First party)
- [Vendor Host and Agent signer explanation](https://www.remoteutilities.com/support/kb/rfusclient-exe-and-rutserv-exe-what-are-they/) (First party; signer name may be version-specific)
- [Product or indicator evidence](https://lolrmm.io/tools/remote-utilities/) (Third party)
- [Product or indicator evidence](https://www.remoteutilities.com/about/csa.php) (First party)
- [LOLRMM Remote Utilities record](https://lolrmm.io/tools/remote-utilities/) (Third party; source lead and any attributed indicators)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (Third party)
