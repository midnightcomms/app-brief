---
title: Fortinet FortiEDR Collector
slug: fortiedr-collector
category: endpoint-security
summary: Fortinet's FortiEDR endpoint collector for prevention, telemetry, and incident response on Windows, macOS, and Linux.
vendor: Fortinet
website: https://www.fortinet.com/products/endpoint-security/fortiedr
updated: '2026-12-10'
updated_utc: '2026-12-10T15:35:16Z'
windows_process_path_guard: true
supported_os:
- name: Windows
  scope: FortiEDR Collector for supported Windows desktop and server builds; features and supported releases vary by Collector version.
  source: https://docs.fortinet.com/document/fortiedr/6.2.0/collector-system-requirements/633631/supported-operating-systems
  source_party: first-party
- name: macOS
  scope: FortiEDR Collector for supported macOS releases; v6.0+ has the nested application executable path recorded below.
  source: https://docs.fortinet.com/document/fortiedr/7.2.3/administration-guide/589820/installing-a-fortiedr-collector-on-macos
  source_party: first-party
- name: Linux
  scope: 64-bit Collector on supported distributions and kernels; not every FortiEDR protection feature is available on Linux.
  source: https://docs.fortinet.com/document/fortiedr/6.2.0/collector-system-requirements/633631/supported-operating-systems
  source_party: first-party
indicators:
  binaries:
  - value: FortiEDRCollectorService.exe
    role: Windows Collector service executable, observed in Fortinet support instructions
    source: https://community.fortinet.com/fortiendpoint-71/technical-tip-what-to-provide-when-opening-a-fortiendpoint-ticket-with-tac-224416
    source_party: first-party
  - value: FortiEDRCollector.exe
    role: Additional Windows Collector component listed in Fortinet antivirus-exclusion guidance; not required for this presence hunt
    source: https://community.fortinet.com/fortiedr-20/technical-tip-paths-to-exclude-antivirus-exceptions-in-3rd-party-antivirus-100482
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files\Fortinet\FortiEDR\
    role: Default Windows Collector install directory containing the service; custom deployment paths require separate baseline
    source: https://community.fortinet.com/fortiendpoint-71/technical-tip-what-to-provide-when-opening-a-fortiendpoint-ticket-with-tac-224416
    source_party: first-party
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: FortiEDRCollector
      role: Mac Collector native executable in the v6.0+ nested bundle
      source: https://community.fortinet.com/fortiedr-20/technical-tip-how-to-gather-fortiedr-collector-logs-locally-100524
      source_party: first-party
    paths:
    - value: /Applications/FortiEDR.app/Contents/MacOS/FortiEDRCollector.app/Contents/MacOS/FortiEDRCollector
      role: Fortinet-documented Mac v6.0+ Collector executable; older releases have a different layout
      source: https://community.fortinet.com/fortiedr-20/technical-tip-how-to-gather-fortiedr-collector-logs-locally-100524
      source_party: first-party
  Linux:
    processes:
    - value: FortiEDRCollector
      role: Linux Collector executable under the FortiEDR product prefix
      source: https://community.fortinet.com/fortiendpoint-71/technical-tip-what-to-provide-when-opening-a-fortiendpoint-ticket-with-tac-224416
      source_party: first-party
    paths:
    - value: /opt/FortiEDRCollector/bin/FortiEDRCollector
      role: Fortinet-documented Linux Collector executable path
      source: https://community.fortinet.com/fortiendpoint-71/technical-tip-what-to-provide-when-opening-a-fortiendpoint-ticket-with-tac-224416
      source_party: first-party
recent_research: []
---

# Fortinet FortiEDR Collector

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:fortinet:fortiedr:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=FortiEDR). NVD contains older FortiEDR suite CPEs through the 5.x line and a separate FortiEDR Manager CPE. It does not identify the current 6.x or 7.x endpoint Collector as a separate CPE. Do not apply suite or manager findings to an installed Collector without a product-specific affected-version statement.

## Application brief

[FortiEDR](https://www.fortinet.com/products/endpoint-security/fortiedr) deploys a **Collector** to endpoints for execution prevention, behavioral detection, event collection, and response under a centrally managed policy. Fortinet describes protection that can operate when a host is offline, while the manager or cloud service handles policy and incident workflows. The Collector is a different component from the FortiEDR Manager, FortiClient VPN, and FortiGate products. Fortinet's [administration guidance](https://community.fortinet.com/fortiedr-20/technical-tip-best-practices-for-configuring-fortiedr-227606) identifies execution, exfiltration, ransomware, playbook, and communication-control policy shields; actual enabled shields vary by tenant and OS.

## Operating system support

Fortinet's [Collector system requirements](https://docs.fortinet.com/document/fortiedr/6.2.0/collector-system-requirements/633631/supported-operating-systems) list Windows desktop/server, macOS, and 64-bit Linux, while noting feature differences and Linux kernel restrictions. Confirm both Collector build and OS patch level against the current support matrix. On macOS 11 and later, the [installation guide](https://docs.fortinet.com/document/fortiedr/7.2.3/administration-guide/589820/installing-a-fortiedr-collector-on-macos) requires system-extension, network-extension, and Full Disk Access approval for complete protection; a bundle alone does not prove those approvals were granted.

## Endpoint footprint

Fortinet's [support inventory](https://community.fortinet.com/fortiendpoint-71/technical-tip-what-to-provide-when-opening-a-fortiendpoint-ticket-with-tac-224416) names the Windows service image at `C:\Program Files\Fortinet\FortiEDR\FortiEDRCollectorService.exe` and the Linux image at `/opt/FortiEDRCollector/bin/FortiEDRCollector`. Its [macOS log-collection guidance](https://community.fortinet.com/fortiedr-20/technical-tip-how-to-gather-fortiedr-collector-logs-locally-100524) gives the nested v6.0+ `FortiEDRCollector` executable path inside `/Applications/FortiEDR.app`. The Windows generated process rule requires the Fortinet directory; the Mac and Linux path hunts use exact images. Ancillary scanners and drivers in Fortinet's [exclusion list](https://community.fortinet.com/fortiedr-20/technical-tip-paths-to-exclude-antivirus-exceptions-in-3rd-party-antivirus-100482) may be policy- or version-dependent and are not treated as mandatory presence processes. Verify installed version and service health before deciding coverage.

## Network telemetry

Collector installers are customized for the tenant's **Aggregator address** and registration secret, as shown in Fortinet's [Mac installation guide](https://docs.fortinet.com/document/fortiedr/7.2.3/administration-guide/589820/installing-a-fortiedr-collector-on-macos). No stable, product-exclusive public hostname was established for all deployments, so this card generates no domain selector. Correlate the Collector process with the tenant-configured Aggregator destination, TLS and proxy logs, enrollment state, and expected management region. A connection to a Fortinet website by a browser does not identify a running Collector.

## Signing certificates

The reviewed product documentation gives image paths but no current leaf certificate fingerprint or Mac Team ID for the Collector. A vendor name in the UI is not a code-signing observation. Inspect the installed Windows Authenticode chain, Mac code signature and system extensions, and Linux package repository signature before creating a signer-based allowlist or hunt.

## Company and iconography

[Fortinet says](https://www.fortinet.com/corporate/about-us/about-us) it was founded in **2000 in the San Francisco Bay Area, United States**. Fortinet [acquired enSilo in 2019](https://www.fortinet.com/uk/corporate/about-us/newsroom/press-releases/2019/fortinet-acquires-advanced-endpoint-security-company-ensilo-), explaining historical `enSilo` Collector references in support material. Current FortiEDR branding and iconography are shown on the [FortiEDR product page](https://www.fortinet.com/products/endpoint-security/fortiedr); older enSilo names can remain in logs or process guidance, so confirm the executable and package rather than relying on an icon.

## Analyst notes

This is a privileged prevention and response agent. A detected executable shows execution, not successful registration, current policy, active shields, or healthy extensions. Investigate unexpected service stops, stale Collector versions, isolation actions, and tenant changes with change records and manager audit logs. Fortinet products often share the publisher and update channels; avoid attributing FortiClient or FortiGate traffic to FortiEDR without the Collector process and enrollment evidence.

## TPRM intake considerations

**Potential risk.** The Collector can inspect files and processes, block execution or network communication, and send endpoint telemetry to a managed service. Policy mistakes can disrupt business systems; management compromise can alter protection broadly. Data residency and subcontracting may depend on hosted versus customer-managed deployment.

**Questions and evidence to request.** Obtain the licensed modules and OS feature matrix, Collector and kernel compatibility policy, management architecture and Aggregator location, telemetry fields and retention, privileged operator and isolation permissions, MFA/SSO and audit trails, update and rollback controls, false-positive response procedure, independent assurance reports, vulnerability and incident notification commitments, and full uninstall/offboarding evidence. Ask for sample signer, service, and extension inventories by OS and confirm the product's relationship to legacy enSilo components.

## CVEs published in the past six months

**NVD count for mapped CPE: not established.** The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T15:35:16Z. No CVE published in the six-month window matched the older FortiEDR CPE family in the reviewed NVD query, but current Collector versions lack an exact CPE mapping; a product-specific count is therefore not established. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific vulnerability or malware research published in the reviewed six-month window was verified as affecting this **Collector**. Findings for FortiEDR Manager, FortiClient, or FortiGate are separate product scopes. The older FortiEDR CPE family does not by itself establish a current Collector CVE count; monitor [Fortinet PSIRT](https://fortiguard.fortinet.com/psirt) and the installed Collector release notes.

## Sources

- [FortiEDR product overview](https://www.fortinet.com/products/endpoint-security/fortiedr) (First party; function and iconography)
- [FortiEDR Collector system requirements](https://docs.fortinet.com/document/fortiedr/6.2.0/collector-system-requirements/633631/supported-operating-systems) (First party; supported OS and feature caveats)
- [Mac installation guide](https://docs.fortinet.com/document/fortiedr/7.2.3/administration-guide/589820/installing-a-fortiedr-collector-on-macos) (First party; extension approval and tenant configuration)
- [Fortinet TAC collector paths](https://community.fortinet.com/fortiendpoint-71/technical-tip-what-to-provide-when-opening-a-fortiendpoint-ticket-with-tac-224416) (First party; process paths by OS)
- [Mac v6.0+ native Collector image](https://community.fortinet.com/fortiedr-20/technical-tip-how-to-gather-fortiedr-collector-logs-locally-100524) (First party; Mac image path)
- [FortiEDR antivirus-exclusion inventory](https://community.fortinet.com/fortiedr-20/technical-tip-paths-to-exclude-antivirus-exceptions-in-3rd-party-antivirus-100482) (First party; ancillary components)
- [Fortinet company history](https://www.fortinet.com/corporate/about-us/about-us) (First party; founding and origin)
- [Fortinet acquisition of enSilo](https://www.fortinet.com/uk/corporate/about-us/newsroom/press-releases/2019/fortinet-acquires-advanced-endpoint-security-company-ensilo-) (First party; naming history)
- [NVD FortiEDR CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=FortiEDR) (Third party; broad family scope)
