---
title: Naverisk
slug: naverisk
summary: Cross-platform MSP monitoring and remote-management agent with controller check-in.
vendor: Naverisk
website: https://www.naverisk.com/
category: rmm
updated: '2026-12-07'
updated_utc: '2026-12-07T13:37:37Z'
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Naverisk
  scope_note: An NVD keyword search returned no exact product CPE during this review. This does not establish that
    the product has no CVEs; review vendor advisories and later NVD enrichment.
cve_snapshot:
  checked_utc: '2026-12-07T13:37:37Z'
  window_start_utc: '2026-06-07'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
supported_os:
- name: Windows
  scope: Naverisk Agent and Service Monitor on managed devices.
  source: https://kb.naverisk.com/en/articles/2820069-windows-agents
  source_party: first-party
- name: macOS
  scope: Naverisk Agent package with macOS application and launch daemon layout.
  source: https://kb.naverisk.com/en/articles/2833052-file-locations
  source_party: first-party
- name: Linux
  scope: Naverisk Agent with Linux service definition and executable root.
  source: https://kb.naverisk.com/en/articles/2833052-file-locations
  source_party: first-party
recent_research: []
indicators:
  binaries:
  - value: NAS.exe
    role: Naverisk Agent Windows service executable.
    source: https://kb.naverisk.com/en/articles/2820069-windows-agents
    source_party: first-party
  - value: ServiceMonitor.exe
    role: Companion service-monitor process.
    source: https://kb.naverisk.com/en/articles/2820069-windows-agents
    source_party: first-party
  paths:
  - value: C:\Program Files (x86)\Naverisk\Agent\NAS.exe
    role: Vendor-documented agent service path on 64-bit Windows.
    source: https://kb.naverisk.com/en/articles/2820069-windows-agents
    source_party: first-party
  - value: C:\Program Files (x86)\Naverisk\Agent\ServiceMonitor.exe
    role: Companion service path from vendor recovery instructions.
    source: https://kb.naverisk.com/en/articles/2820069-windows-agents
    source_party: first-party
  - value: C:\ProgramData\Naverisk\Agent
    role: Agent configuration and identity data.
    source: https://kb.naverisk.com/en/articles/2833052-file-locations
    source_party: first-party
    detect: false
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes: []
    paths:
    - value: /Applications/Naverisk.app/Contents/MacOS
      role: Vendor-documented application executable root; exact current binary not established.
      source: https://kb.naverisk.com/en/articles/2833052-file-locations
      source_party: first-party
      detect: false
  Linux:
    processes: []
    paths:
    - value: /usr/share/Naverisk
      role: Vendor-documented executable root; exact current binary not established.
      source: https://kb.naverisk.com/en/articles/2833052-file-locations
      source_party: first-party
      detect: false
windows_process_path_guard: true
---

# Naverisk

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Naverisk). An NVD keyword search returned no exact product CPE during this review. This does not establish that the product has no CVEs; review vendor advisories and later NVD enrichment.

## Application brief

Naverisk installs an endpoint Agent that checks in to a controller for monitoring, software tasks and remote support workflows. The vendor documents separate Windows `NaveriskAgent` and `NaveriskServiceMonitor` services, along with device-specific Agent ID and Client ID configuration. The macOS and Linux packages use different filesystem and service layouts; this card does not reuse the Windows process names for those OSs.

## Endpoint footprint

**Windows processes and executables**

- `NAS.exe` — Naverisk Agent Windows service executable. ([first party](https://kb.naverisk.com/en/articles/2820069-windows-agents)).
- `ServiceMonitor.exe` — Companion service-monitor process. ([first party](https://kb.naverisk.com/en/articles/2820069-windows-agents)).

**Windows folders and paths**

- `C:\Program Files (x86)\Naverisk\Agent\NAS.exe` — Vendor-documented agent service path on 64-bit Windows. ([first party](https://kb.naverisk.com/en/articles/2820069-windows-agents)).
- `C:\Program Files (x86)\Naverisk\Agent\ServiceMonitor.exe` — Companion service path from vendor recovery instructions. ([first party](https://kb.naverisk.com/en/articles/2820069-windows-agents)).
- `C:\ProgramData\Naverisk\Agent` — Agent configuration and identity data. ([first party](https://kb.naverisk.com/en/articles/2833052-file-locations)); context only.

**macOS executable paths and folders**

- `/Applications/Naverisk.app/Contents/MacOS` — Vendor-documented application executable root; exact current binary not established. ([first party](https://kb.naverisk.com/en/articles/2833052-file-locations)); context only.

**Linux executable paths and folders**

- `/usr/share/Naverisk` — Vendor-documented executable root; exact current binary not established. ([first party](https://kb.naverisk.com/en/articles/2833052-file-locations)); context only.

On Windows, `NAS.exe` is the service image and `ServiceMonitor.exe` is its watchdog companion. The ProgramData configuration contains identity keys, so collection and containment should avoid exposing it. Vendor documentation lists macOS and Linux executable roots but does not prove a stable process basename for current releases.

## Operating system support

- **Windows:** Naverisk Agent and Service Monitor on managed devices. ([first party](https://kb.naverisk.com/en/articles/2820069-windows-agents)).
- **macOS:** Naverisk Agent package with macOS application and launch daemon layout. ([first party](https://kb.naverisk.com/en/articles/2833052-file-locations)).
- **Linux:** Naverisk Agent with Linux service definition and executable root. ([first party](https://kb.naverisk.com/en/articles/2833052-file-locations)).

Only the listed endpoint OS scopes have been reviewed; operator browser and mobile access are separate.

## Network telemetry

Naverisk Agent connectivity depends on the customer controller/site configuration. The vendor guide describes initial controller and site contacts on TCP 9202 and 8092 for on-site installations; it does not establish one universal cloud FQDN. Hunt process/path evidence first, then join network flow to the approved controller and client ID.

## Signing certificates

No current Naverisk Windows signer name or full certificate identity was verified in the reviewed product sources. Query the observed file signature at the endpoint and compare publisher, chain, timestamp and path against the installer supplied by the authorized MSP.

## Company and iconography

Naverisk is a New Zealand MSP software company. A third-party 2026 company profile reports a 2007 founding in Auckland; the Naverisk site provides current branding and logo. Verify the contracting legal entity and hosting region during intake rather than treating the country of origin as a data-residency statement.

## Analyst notes

A missing or newly rebuilt Agent can retain its prior device identity, according to the vendor recovery guide. Examine service installation time, controller reassignment, Agent ID/Client ID changes and technician task records. Service names and Windows paths are stronger together than either alone; older 32-bit and new 64-bit builds may differ.

## TPRM intake considerations

Request tenant segregation, operator MFA/SSO, role and approval controls for remote scripts, patching and file transfer, and retention for device check-ins and technician actions. Identify controller placement, telemetry collected from Macs and Linux hosts, update-signing controls, incident notice, and how Agent credentials/IDs are revoked and data exported at offboarding.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T13:37:37Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat or security research story published in the past six months was verified in this review. This is a research gap, not evidence of no abuse or vulnerabilities.

## Sources and credits

- [LOLRMM product record](https://lolrmm.io/tools/naverisk/) (third party; research lead and contributor credit)
- [LOLRMM contributors and project](https://lolrmm.io/about/) (third party)
- [Naverisk Windows Agent recovery](https://kb.naverisk.com/en/articles/2820069-windows-agents) (first party)
- [Naverisk file locations by OS](https://kb.naverisk.com/en/articles/2833052-file-locations) (first party)
- [Naverisk agent connectivity](https://kb.naverisk.com/en/articles/2810571-agent-connectivity) (first party)
- [Naverisk company profile](https://www.itechguides.com/products/naverisk/) (third party)
