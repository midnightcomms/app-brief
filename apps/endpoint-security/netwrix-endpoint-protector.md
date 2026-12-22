---
title: Netwrix Endpoint Protector
slug: netwrix-endpoint-protector
category: endpoint-security
summary: CoSoSys-lineage endpoint DLP for device control, content-aware protection, and discovery.
vendor: Netwrix
website: https://www.netwrix.com/endpoint_protector.html
supported_os:
- name: Windows
  scope: Current Endpoint Protector Client with CoSoSys path lineage.
  source: https://docs.netwrix.com/docs/endpointprotector/requirements/client
  source_party: first-party
- name: macOS
  scope: EndpointProtectorClient bundle.
  source: https://docs.netwrix.com/docs/endpointprotector/requirements/client
  source_party: first-party
- name: Linux
  scope: CoSoSys Endpoint Protector daemon and UI.
  source: https://docs.netwrix.com/docs/endpointprotector/requirements/client
  source_party: first-party
indicators:
  binaries:
  - value: EPPservice.exe
    role: Core Windows DLP service
    source: https://docs.netwrix.com/docs/endpointprotector/requirements/client
    source_party: first-party
  - value: cssguard.exe
    role: Protection watchdog
    source: https://docs.netwrix.com/docs/endpointprotector/requirements/client
    source_party: first-party
  - value: EPPNotifier.exe
    role: Notification UI
    source: https://docs.netwrix.com/docs/endpointprotector/requirements/client
    source_party: first-party
    detect: false
  - value: EppExtensionHost.exe
    role: Browser extension host from version 2601
    source: https://docs.netwrix.com/docs/endpointprotector/requirements/client
    source_party: first-party
    detect: false
  - value: BrowserBroker.exe
    role: Browser broker before version 2601
    source: https://docs.netwrix.com/docs/endpointprotector/requirements/client
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files\CoSoSys\Endpoint Protector\EPPservice.exe
    role: Core Windows DLP service
    source: https://docs.netwrix.com/docs/endpointprotector/requirements/client
    source_party: first-party
  - value: C:\Program Files\CoSoSys\Endpoint Protector\cssguard.exe
    role: Protection watchdog
    source: https://docs.netwrix.com/docs/endpointprotector/requirements/client
    source_party: first-party
  - value: C:\Program Files\CoSoSys\Endpoint Protector\EPPNotifier.exe
    role: Notification UI
    source: https://docs.netwrix.com/docs/endpointprotector/requirements/client
    source_party: first-party
    detect: false
  - value: C:\Program Files\CoSoSys\Endpoint Protector\EppExtensionHost.exe
    role: Browser extension host from version 2601
    source: https://docs.netwrix.com/docs/endpointprotector/requirements/client
    source_party: first-party
    detect: false
  - value: C:\Program Files\CoSoSys\Endpoint Protector\BrowserBroker.exe
    role: Browser broker before version 2601
    source: https://docs.netwrix.com/docs/endpointprotector/requirements/client
    source_party: first-party
    detect: false
  domains: []
  certificates: []
windows_process_path_guard: true
platform_indicators:
  macOS:
    processes:
    - value: EppClient
      role: Core Mac client
      source: https://docs.netwrix.com/docs/endpointprotector/requirements/client
      source_party: first-party
    - value: EndpointProtectorClient
      role: Mac user interface
      source: https://docs.netwrix.com/docs/endpointprotector/requirements/client
      source_party: first-party
      detect: false
    paths:
    - value: /Applications/EndpointProtectorClient.app/Contents/MacOS/EppClient
      role: Core Mac client
      source: https://docs.netwrix.com/docs/endpointprotector/requirements/client
      source_party: first-party
    - value: /Applications/EndpointProtectorClient.app/Contents/MacOS/EndpointProtectorClient
      role: Mac user interface
      source: https://docs.netwrix.com/docs/endpointprotector/requirements/client
      source_party: first-party
      detect: false
    - value: /private/etc/epp/
      role: Mac client configuration
      source: https://docs.netwrix.com/docs/endpointprotector/requirements/client
      source_party: first-party
      detect: false
  Linux:
    processes:
    - value: epp-client-daemon
      role: Core Linux daemon
      source: https://docs.netwrix.com/docs/endpointprotector/requirements/client
      source_party: first-party
    - value: epp-client
      role: Linux user interface
      source: https://docs.netwrix.com/docs/endpointprotector/requirements/client
      source_party: first-party
      detect: false
    paths:
    - value: /opt/cososys/sbin/epp-client-daemon
      role: Core Linux daemon
      source: https://docs.netwrix.com/docs/endpointprotector/requirements/client
      source_party: first-party
    - value: /opt/cososys/bin/epp-client
      role: Linux user interface
      source: https://docs.netwrix.com/docs/endpointprotector/requirements/client
      source_party: first-party
      detect: false
recent_research: []
updated: '2026-12-22'
updated_utc: '2026-12-22T22:23:02Z'
---

# Netwrix Endpoint Protector

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:cososys:endpoint_protector:5.1.0.2:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Netwrix%20Endpoint%20Protector). This is an older exact-version CoSoSys CPE, not a blanket identity for current Netwrix 2601+ clients. Current version mapping and product-specific six-month count remain unverified.

## Application brief

Endpoint Protector enforces removable-device policy, content-aware DLP, and eDiscovery across three desktop operating systems. The older CoSoSys directory persists after the Netwrix acquisition. Windows and Mac also offer enforced encryption; the vendor says that feature is unavailable on Linux.

## Endpoint footprint

### Windows endpoint files

| Image or path | Role and detection scope | Evidence |
| --- | --- | --- |
| `C:\Program Files\CoSoSys\Endpoint Protector\EPPservice.exe` | Core Windows DLP service | [vendor](https://docs.netwrix.com/docs/endpointprotector/requirements/client) |
| `C:\Program Files\CoSoSys\Endpoint Protector\cssguard.exe` | Protection watchdog | [vendor](https://docs.netwrix.com/docs/endpointprotector/requirements/client) |
| `C:\Program Files\CoSoSys\Endpoint Protector\EPPNotifier.exe` | Notification UI (context only) | [vendor](https://docs.netwrix.com/docs/endpointprotector/requirements/client) |
| `C:\Program Files\CoSoSys\Endpoint Protector\EppExtensionHost.exe` | Browser extension host from version 2601 (context only) | [vendor](https://docs.netwrix.com/docs/endpointprotector/requirements/client) |
| `C:\Program Files\CoSoSys\Endpoint Protector\BrowserBroker.exe` | Browser broker before version 2601 (context only) | [vendor](https://docs.netwrix.com/docs/endpointprotector/requirements/client) |

### macOS endpoint files

| Image or path | Role and detection scope | Evidence |
| --- | --- | --- |
| `/Applications/EndpointProtectorClient.app/Contents/MacOS/EppClient` | Core Mac client | [vendor](https://docs.netwrix.com/docs/endpointprotector/requirements/client) |
| `/Applications/EndpointProtectorClient.app/Contents/MacOS/EndpointProtectorClient` | Mac user interface (context only) | [vendor](https://docs.netwrix.com/docs/endpointprotector/requirements/client) |
| `/private/etc/epp/` | Mac client configuration (context only) | [vendor](https://docs.netwrix.com/docs/endpointprotector/requirements/client) |

### Linux endpoint files

| Image or path | Role and detection scope | Evidence |
| --- | --- | --- |
| `/opt/cososys/sbin/epp-client-daemon` | Core Linux daemon | [vendor](https://docs.netwrix.com/docs/endpointprotector/requirements/client) |
| `/opt/cososys/bin/epp-client` | Linux user interface (context only) | [vendor](https://docs.netwrix.com/docs/endpointprotector/requirements/client) |

## Network telemetry

The client exchanges policy, event records, and potentially shadow copies with a configured Endpoint Protector server or service. Correlate `EPPservice.exe`, `EppClient`, or `epp-client-daemon` with the organization-specific management host, enrollment, and DLP module settings. A generic Netwrix web request is not endpoint evidence.

## Signing certificates

The vendor documents a code-signing transition from CoSoSys to Netwrix, but the reviewed pages do not identify a current exact certificate subject, serial, or fingerprint. Verify the installed build; old and new signing identities may coexist during migration.

## Company and iconography

[Netwrix history](https://netwrix.com/en/about/) says the company began in 2006 and later acquired CoSoSys. [CoSoSys release history](https://www.endpointprotector.com/support/endpoint-protector-release-history) dates that acquisition to 2024. Use the Netwrix Endpoint Protector product page for current iconography; local binaries still use CoSoSys names.

## Analyst notes

BrowserBroker is pre-2601, whereas EppExtensionHost starts at 2601. The DLP client is different from the Endpoint Protector server appliance and from CoSoSys Unify. A shared `sslsplit` name needs the product path to avoid false attribution.

## TPRM intake considerations

**Potential risk.** Device control and content scanning can observe removable media and file contents and may block transfers. Policy outages, shadow-copy storage, and encryption recovery affect availability and privacy.

**Questions and evidence to request.** Request enabled modules per OS, device and content classifications, shadow-copy scope and retention, encryption key escrow, administrator roles/MFA, server location, update and signing migration plan, exception workflow, incident notice, and exit procedure.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-22 through 2026-12-22 UTC and associated with the mapped CPE family; checked 2026-12-22T22:10:05Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

No product-specific security or malware research story was verified in the six-month review window. Recheck current advisories and incident research before treating this as exhaustive.
