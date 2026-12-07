---
title: Remote.It
slug: remote-it
vendor: remot3.it, Inc.
website: https://www.remote.it/
summary: Cross-platform outbound connectivity agent and desktop/CLI for private remote access.
category: rmm
supported_os:
- name: Windows
  scope: CLI or Desktop package includes service agent; no standalone Device Package.
  source: https://docs.remote.it/introduction/get-started/platforms-and-packages
  source_party: first-party
- name: macOS
  scope: CLI or Desktop package includes service agent.
  source: https://docs.remote.it/introduction/get-started/platforms-and-packages
  source_party: first-party
- name: Linux
  scope: Device Package, CLI and Desktop variants include service agent.
  source: https://docs.remote.it/introduction/get-started/platforms-and-packages
  source_party: first-party
indicators:
  binaries:
  - value: remoteit.exe
    role: Windows CLI documented by vendor
    source: https://docs.remote.it/software/cli/overview
    source_party: first-party
  - value: remote.it.exe
    role: Windows desktop image observed by LOLRMM; verify edition
    source: https://lolrmm.io/tools/remoteit/
    source_party: third-party
    detect: false
  paths: []
  domains:
  - value: remote.it
    role: Service and public website family; process correlation required
    source: https://docs.remote.it/software/device-package/usage
    source_party: first-party
    detect: false
  certificates: []
recent_research: []
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Remote.It
  scope_note: An exact product CPE was not established in this review; NVD CPE API requests were rate-limited. This
    does not establish zero vulnerabilities.
cve_snapshot:
  checked_utc: '2026-12-07T13:47:34Z'
  window_start_utc: '2026-06-07'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
updated: '2026-12-07'
updated_utc: '2026-12-07T13:47:34Z'
platform_indicators:
  macOS:
    processes:
    - value: remoteit
      role: Mac CLI command documented by vendor
      source: https://docs.remote.it/software/cli/overview
      source_party: first-party
    paths: []
  Linux:
    processes:
    - value: connectd
      role: Linux Device Package service agent/diagnostic binary
      source: https://docs.remote.it/software/device-package/usage
      source_party: first-party
    - value: remoteit
      role: Linux CLI command documented by vendor
      source: https://docs.remote.it/software/cli/overview
      source_party: first-party
    paths:
    - value: /usr/share/remoteit/connectd
      role: Vendor Linux Device Package binary
      source: https://docs.remote.it/software/device-package/usage
      source_party: first-party
---

# Remote.It

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Remote.It). An exact product CPE was not established in this review; NVD CPE API requests were rate-limited. This does not establish zero vulnerabilities.

## Application brief

Remote.It creates outbound-mediated access to registered services without opening an inbound public port. The vendor distinguishes a headless Linux Device Package, a CLI and a Desktop app; each larger package includes a service agent. Windows and Mac hosts use CLI/Desktop packaging rather than the Linux-only Device Package.

## Endpoint footprint

The vendor CLI guide names `remoteit.exe` on Windows and `remoteit` on Mac/Linux. The Device Package guide names Linux `/usr/share/remoteit/connectd`; it is also used for local network diagnostics. LOLRMM lists a Windows desktop image `remote.it.exe`, but its edition/version is unverified. Do not treat browser portal access as proof of local package installation.

## Operating system support

- **Windows:** CLI or Desktop package includes service agent; no standalone Device Package. ([source](https://docs.remote.it/introduction/get-started/platforms-and-packages), First party).
- **macOS:** CLI or Desktop package includes service agent. ([source](https://docs.remote.it/introduction/get-started/platforms-and-packages), First party).
- **Linux:** Device Package, CLI and Desktop variants include service agent. ([source](https://docs.remote.it/introduction/get-started/platforms-and-packages), First party).

## Network telemetry

Remote.It can use peer-to-peer or proxy connections depending on package and client. The public `remote.it` family is shared with portal traffic, and the vendor diagnostics show example IPs rather than stable IOCs; investigate process-bound destinations and account device-registration records.

## Signing certificates

The reviewed sources did not establish current Windows/Mac signer subjects or complete certificates. Verify the downloaded package signatures locally before building signer-specific detections.

## Company and iconography

Remote.It’s current legal definitions identify remot3.it, Inc. as a Delaware, United States corporation, with a California contact address. The exact founding year was not verified. Official branding uses the `remote.it` wordmark and device-connectivity imagery.

## Analyst notes

Differentiate `connectd` on a managed target from `remoteit` CLI on an operator machine. Review registered services, device ownership, proxy versus peer-to-peer mode and process-bound network activity; broad portal DNS is insufficient.

## TPRM intake considerations

Ask for device enrollment and revoke controls, service exposure policy, identity/MFA, proxy traffic processing, peer-to-peer security, account logs, API tokens, package signing, tenant data retention and incident notification. Confirm whether an IoT/headless fleet requires different controls than desktop users.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T13:47:34Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat intelligence or security research article published in the past six months was verified during this review. This is a research gap, not a claim of no abuse.

## Sources and credits

- [Product or indicator evidence](https://www.remote.it/) (First party)
- [Product or indicator evidence](https://remote.it/legal/legal-definitions-and-terms/) (First party)
- [Product or indicator evidence](https://remote.it/contact/) (First party)
- [Product or indicator evidence](https://docs.remote.it/introduction/get-started/platforms-and-packages) (First party)
- [Product or indicator evidence](https://docs.remote.it/software/cli/overview) (First party)
- [Product or indicator evidence](https://lolrmm.io/tools/remoteit/) (Third party)
- [Product or indicator evidence](https://docs.remote.it/software/device-package/usage) (First party)
- [LOLRMM Remote.It record](https://lolrmm.io/tools/remoteit/) (Third party; source lead and any attributed indicators)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (Third party)
