---
title: Alpemix
slug: alpemix
vendor: Teknopars Bilişim Teknolojileri
website: https://alpemix.com/en/Home
summary: Remote desktop support with attended modules and a Windows unattended service.
category: rmm
supported_os:
- name: Windows
  scope: Current general, customer and unattended service modules.
  source: https://alpemix.com/en/Windows
  source_party: first-party
- name: macOS
  scope: Vendor publishes Intel and Apple Silicon AlpemixPro client builds.
  source: https://www.alpemix.com/en/macosx-files
  source_party: first-party
- name: Linux
  scope: Vendor publishes x86-64 Linux packages for control and receiving connections.
  source: https://www.alpemix.com/en/linux-files
  source_party: first-party
indicators:
  binaries:
  - value: Alpemix.exe
    role: General Windows support/control module
    source: https://alpemix.com/en/Windows
    source_party: first-party
  - value: AlpemixService.exe
    role: Unattended Windows host service
    source: https://alpemix.com/en/Windows
    source_party: first-party
  - value: AlpemixCMX.exe
    role: Branded customer support module
    source: https://alpemix.com/en/Windows
    source_party: first-party
    detect: false
  - value: AlpemixCM.exe
    role: Customer module
    source: https://alpemix.com/en/Windows
    source_party: first-party
    detect: false
  paths:
  - value: C:\AlpemixService.exe
    role: Vendor-documented placement of unattended service installer
    source: https://alpemix.com/en/what-is-alpemix-service-application
    source_party: first-party
  domains:
  - value: alpemix.com
    role: Vendor website and possible service context, not an exclusive agent endpoint
    source: https://lolrmm.io/tools/alpemix/
    source_party: third-party
    detect: false
  certificates: []
recent_research: []
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Alpemix
  scope_note: An exact product CPE was not established in this review; NVD CPE API requests were rate-limited. This
    does not establish zero vulnerabilities.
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
    processes:
    - value: AlpemixPro
      role: Vendor-distributed Mac application filename; executable identity not confirmed
      source: https://www.alpemix.com/en/macosx-files
      source_party: first-party
      detect: false
    paths: []
  Linux:
    processes: []
    paths: []
---

# Alpemix

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Alpemix). An exact product CPE was not established in this review; NVD CPE API requests were rate-limited. This does not establish zero vulnerabilities.

## Application brief

Alpemix provides attended desktop support, customer-branded modules and an unattended service that can reconnect after logoff or user switching. Its Windows download page distinguishes the general executable from the service module; Mac and Linux distributions have separate version tracks.

## Endpoint footprint

On Windows, `Alpemix.exe` is the general module and `AlpemixService.exe` enables unattended access. The vendor service guide tells operators to place the service executable at `C:\` before installation; this is a setup location, not proof every running image remains there. macOS distributes `AlpemixPro`; Linux distributes zipped files, but their resident process names and absolute paths remain unverified.

## Operating system support

- **Windows:** Current general, customer and unattended service modules. ([source](https://alpemix.com/en/Windows), First party).
- **macOS:** Vendor publishes Intel and Apple Silicon AlpemixPro client builds. ([source](https://www.alpemix.com/en/macosx-files), First party).
- **Linux:** Vendor publishes x86-64 Linux packages for control and receiving connections. ([source](https://www.alpemix.com/en/linux-files), First party).

## Network telemetry

LOLRMM lists the alpemix.com domain family; exact relay hostnames are not established. Do not promote the public website to a standalone agent IOC. Validate session-specific connections against a local enrolled client.

## Signing certificates

LOLRMM observed a Windows sample signed by Teknopars Bilişim Teknolojileri. The published sample certificate may differ from current releases; verify the installed binary signature before attribution.

## Company and iconography

The vendor contact page identifies Teknopars in Istanbul and says it has developed Internet communication software since 2006. Alpemix branding and customizable customer module logos appear on its official site; a custom logo can change what an end user sees without changing the underlying product.

## Analyst notes

Distinguish the one-time support module from unattended service mode. Review service installation time, support account, persistent access password, file transfers, and whether the session was approved by the device owner.

## TPRM intake considerations

Unattended support and branded modules create both persistent access and impersonation risk. Obtain controls for technician MFA, persistent passwords, customer consent, third-party branding, relay geography, session recording, file-transfer limits, service removal and support-session export. Verify Linux and Mac privacy permissions separately from Windows UAC behavior.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T13:38:53Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat intelligence or security research article published in the past six months was verified during this review. This is a research gap, not a claim of no abuse.

## Sources and credits

- [Product or indicator evidence](https://alpemix.com/en/Home) (First party)
- [Product or indicator evidence](https://www.alpemix.com/tr/Iletisim) (First party)
- [Product or indicator evidence](https://www.alpemix.com/en/linux-files) (First party)
- [Product or indicator evidence](https://www.alpemix.com/en/macosx-files) (First party)
- [Product or indicator evidence](https://alpemix.com/en/Windows) (First party)
- [Product or indicator evidence](https://alpemix.com/en/what-is-alpemix-service-application) (First party)
- [Product or indicator evidence](https://lolrmm.io/tools/alpemix/) (Third party)
- [LOLRMM Alpemix record](https://lolrmm.io/tools/alpemix/) (Third party; source lead and any attributed indicators)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (Third party)
