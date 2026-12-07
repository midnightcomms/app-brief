---
title: RuDesktop
slug: rudesktop
summary: Cross-platform remote desktop and UEM client with unattended access and privileged terminal controls.
vendor: Advanced Technologies LLC (RuDesktop)
website: https://rudesktop.ru/
category: rmm
updated: '2026-12-07'
updated_utc: '2026-12-07T13:38:13Z'
supported_os:
- name: Windows
  scope: Installed client, remote desktop, terminal and UEM policy execution; Windows portable build is a separate
    mode.
  source: https://rudesktop.ru/docs/stable3.0/docs/client/admin_guide/setup/overview.html
  source_party: first-party
- name: macOS
  scope: Installed remote-access and UEM client; system permissions are needed for screen control.
  source: https://rudesktop.ru/docs/stable3.0/docs/client/admin_guide/setup/overview.html
  source_party: first-party
- name: Linux
  scope: Installed client on supported distributions; remote terminal can run with root privileges.
  source: https://rudesktop.ru/docs/stable3.0/docs/client/admin_guide/setup/overview.html
  source_party: first-party
indicators:
  binaries:
  - value: rudesktop.exe
    role: Installed Windows remote desktop and UEM client.
    source: https://rudesktop.ru/docs/stable2.7/docs/client/clients_commands/connection/connect.html
    source_party: first-party
  paths:
  - value: C:\Program Files\RuDesktop\rudesktop.exe
    role: Vendor-documented installed Windows client path.
    source: https://rudesktop.ru/docs/stable2.7/docs/client/clients_commands/connection/connect.html
    source_party: first-party
  domains:
  - value: rudesktop.ru
    role: Product documentation and download domain, not a unique client rendezvous destination.
    source: https://rudesktop.ru/about/
    source_party: first-party
    detect: false
  certificates: []
recent_research: []
platform_indicators:
  macOS:
    processes:
    - value: rudesktop
      role: Native RuDesktop client executable.
      source: https://rudesktop.ru/docs/stable2.7/docs/client/clients_commands/connection/connect.html
      source_party: first-party
    paths:
    - value: /Applications/RuDesktop.app/Contents/MacOS/rudesktop
      role: Vendor-documented macOS app executable.
      source: https://rudesktop.ru/docs/stable2.7/docs/client/clients_commands/connection/connect.html
      source_party: first-party
  Linux:
    processes:
    - value: rudesktop
      role: Linux client executable; privileged terminal operations require policy approval.
      source: https://rudesktop.ru/docs/stable2.7/docs/client/clients_commands/connection/connect.html
      source_party: first-party
    paths:
    - value: /usr/bin/rudesktop
      role: Installed Linux client shown in vendor administration guide.
      source: https://1.rz.rudesktop.ru/static/help/html/pdf/RuDesktop-client.pdf#page=99
      source_party: first-party
windows_process_path_guard: true
---

# RuDesktop

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=RuDesktop). No exact product mapping could be confirmed during this review because the NVD API rate-limited the query; this does not establish a zero-CVE count.

## Application brief

RuDesktop combines attended or unattended remote desktop, file transfer, endpoint configuration management and a terminal opened from its management server. The vendor distinguishes cloud and locally hosted servers. A Windows portable build is possible, so an installed-image path match covers the managed client rather than every ad hoc support session.

## Operating system support

Windows, macOS and Linux all have vendor-documented installed clients. The Linux and macOS terminal runs under root when the installed service launches it; Windows uses SYSTEM. Android is also mentioned by the vendor but is outside this desktop endpoint inventory.

## Endpoint footprint

The vendor prints exact client commands for Windows at C:\Program Files\RuDesktop\rudesktop.exe and macOS at /Applications/RuDesktop.app/Contents/MacOS/rudesktop. A vendor client guide shows /usr/bin/rudesktop on Linux. Inspect service registration, package metadata and configured server address to distinguish a managed agent from a copied executable.

## Network telemetry

The client connects to a cloud or customer-hosted RuDesktop server. The vendor command-line reference lets administrators set a server address, so no universal agent destination is placed into detection logic. The public rudesktop.ru host is contextual vendor infrastructure. Correlate observed remote IP/URL with configured server, account and session records.

## Signing certificates

A current product-scoped leaf certificate or stable Windows signer was not verified. The unrelated signer names in the LOLRMM source were not promoted. Inspect the signature and package publisher on the deployed build.

## Company and iconography

Advanced Technologies LLC says it was founded in 2022 and developed the RuDesktop product in Russia. The official site carries the RuDesktop wordmark and blue remote-desktop imagery; use vendor assets and license terms for any reproduction.

## Analyst notes

An installed client enables privileged remote commands and file movement. Unexpected use of the terminal, a new server assignment or an unattended session outside a support ticket should be correlated with console audit logs, user consent and child-process activity.

## TPRM intake considerations

Request the deployment topology and data-flow diagram for cloud versus local servers. Confirm technician MFA, approval gates, role separation, session recording and retention, file-transfer controls, terminal command auditing, update signing, privileged service permissions, and incident notification. Review cross-border data handling, operator access to relay services, and how device enrollment, credentials and local binaries are removed at exit.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence or malware research article published in the past six months was verified in this review. This is a coverage gap, not evidence that the product has never been abused.

## Sources and credits

LOLRMM is the lead catalog source for this profile. Endpoint, publisher and security claims are scoped to the linked evidence below.

- [RuDesktop company history](https://rudesktop.ru/about/) (First Party)
- [RuDesktop platform overview](https://rudesktop.ru/docs/stable3.0/docs/client/admin_guide/setup/overview.html) (First Party)
- [RuDesktop client commands and paths](https://rudesktop.ru/docs/stable2.7/docs/client/clients_commands/connection/connect.html) (First Party)
- [RuDesktop terminal privilege reference](https://rudesktop.ru/docs/stable3.0/docs/client/user_guide/desktop/connection_types/terminal.html) (First Party)
- [LOLRMM RuDesktop record](https://lolrmm.io/tools/rudesktop/) (Third Party)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (Third Party)
