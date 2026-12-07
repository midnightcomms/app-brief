---
title: Devolutions Gateway
slug: devolutions-gateway
vendor: Devolutions Inc.
website: https://devolutions.net/gateway/
summary: Self-hosted remote-session relay for RDP, SSH, VNC and related protocols.
category: rmm
supported_os:
- name: Windows
  scope: Gateway server service distributed as MSI and signed binary archive.
  source: https://devolutions.net/download-center/
  source_party: first-party
- name: Linux
  scope: Gateway server packages and containers for Linux.
  source: https://devolutions.net/download-center/
  source_party: first-party
indicators:
  binaries:
  - value: DevolutionsGateway.exe
    role: Windows Gateway server executable staged in official release workflow.
    source: https://github.com/Devolutions/devolutions-gateway/blob/master/.github/workflows/release.yml
    source_party: first-party
  paths:
  - value: C:\ProgramData\Devolutions\Gateway\
    role: Default Windows configuration directory, which may be overridden; context only.
    source: https://github.com/Devolutions/devolutions-gateway/blob/master/README.md
    source_party: first-party
    detect: false
  domains:
  - value: devolutions.net
    role: Publisher website and download origin, not a universal Gateway relay host.
    source: https://devolutions.net/download-center/
    source_party: first-party
    detect: false
  certificates: []
recent_research: []
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Devolutions%20Gateway
  scope_note: No exact Devolutions Gateway application CPE was confirmed during this rate-limited review;
    product-family names are insufficient.
cve_snapshot:
  checked_utc: '2026-12-07T16:59:00Z'
  window_start_utc: '2026-06-07'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
updated: '2026-12-07'
updated_utc: '2026-12-07T16:59:00Z'
platform_indicators:
  Linux:
    processes:
    - value: devolutions-gateway
      role: Linux server binary name in official release packaging.
      source: https://github.com/Devolutions/devolutions-gateway/blob/master/.github/workflows/release.yml
      source_party: first-party
    paths:
    - value: /etc/devolutions-gateway/
      role: Default Linux configuration directory; deployment may override it.
      source: https://github.com/Devolutions/devolutions-gateway/blob/master/README.md
      source_party: first-party
      detect: false
---

# Devolutions Gateway

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Devolutions%20Gateway). No exact Devolutions Gateway application CPE was confirmed during this rate-limited review; product-family names are insufficient.

## Application brief

Devolutions Gateway is a self-hosted relay that brokers remote connections without requiring each operator to reach target networks directly. It supports RDP, SSH, VNC and related protocols and can be paired with Remote Desktop Manager or Devolutions Server. Its server role and installation footprint are separate from the RDM operator console and Devolutions Agent.

## Endpoint footprint

The official release workflow packages `DevolutionsGateway.exe` for Windows and `devolutions-gateway` for Linux. Default configuration directories are `C:\ProgramData\Devolutions\Gateway\` and `/etc/devolutions-gateway/`, but `DGATEWAY_CONFIG_PATH` can override them. These folders are context only; the executable names are the stronger presence leads. The vendor download center does not list a supported macOS Gateway server.

## Operating system support

- **Windows:** Gateway server service distributed as MSI and signed binary archive. ([first-party](https://devolutions.net/download-center/)).
- **Linux:** Gateway server packages and containers for Linux. ([first-party](https://devolutions.net/download-center/)).

## Network telemetry

The Gateway listens at operator-configured addresses and relays authorized traffic to internal targets; it may also use a proxy. No shared Devolutions cloud hostname is required for every self-hosted deployment. Review listener binding, TLS certificate, upstream RDP/SSH/VNC destinations and token issuer when attributing sessions.

## Signing certificates

The project README says signed release binaries are available, but a current Windows signer subject and leaf certificate were not independently observed. Verify the exact release asset and package metadata before signer-based blocking.

## Company and iconography

Devolutions Inc. is a Quebec, Canada company that its press materials date to 2010. Gateway is identified by the Devolutions blue branding and its distinct Gateway product name; a generic Devolutions icon may appear in installer and console views.

## Analyst notes

This is a server-side presence card. A Gateway process can be expected on bastion hosts but unusual on workstations. The default config paths are not guaranteed if the environment variable is set, and a container deployment will have a different host filesystem view.

## TPRM intake considerations

Review internet exposure and TLS, token signing/key rotation, authorized protocols and target networks, admin/approval roles, MFA, session recording and logs, patch support, container provenance, backup of configuration, data residency and incident response. Confirm whether Devolutions Agent tunnels are enabled.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T16:59:00Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No confirmed product-specific attack story published in the six-month window was verified here. The official [2026.3.3 release notes](https://github.com/Devolutions/devolutions-gateway/releases/tag/v2026.3.3) mention a Windows service startup-crash fix; this is maintenance context rather than a CVE claim.

## Sources and credits

- [Gateway source and configuration README](https://github.com/Devolutions/devolutions-gateway/blob/master/README.md) (first-party)
- [Gateway release workflow and binary names](https://github.com/Devolutions/devolutions-gateway/blob/master/.github/workflows/release.yml) (first-party)
- [Official download center and OS support](https://devolutions.net/download-center/) (first-party)
- [Devolutions corporate press fact](https://devolutions.net/company/press-release/devolutions-unveils-enterprise-ready-device-enrollment-and-centralized-software-management-for-it-teams/) (first-party)
