---
title: Devolutions Agent
slug: devolutions-agent
vendor: Devolutions Inc.
website: https://devolutions.net/agent/
summary: Privileged Windows and Linux background service for Gateway updates, PEDM and remote execution.
category: rmm
supported_os:
- name: Windows
  scope: Windows system service distributed as MSI for x64/ARM64.
  source: https://devolutions.net/agent/
  source_party: first-party
- name: Linux
  scope: Linux background Agent offered as a Debian package; installed executable and service name require validation.
  source: https://devolutions.net/download-center/
  source_party: first-party
indicators:
  binaries:
  - value: DevolutionsAgent.exe
    role: Windows privileged background-service process; current version path reported in Devolutions-owned
      issue tracker.
    source: https://github.com/Devolutions/UniGetUI/issues/5273
    source_party: third-party
  paths:
  - value: C:\Program Files\Devolutions\Agent\DevolutionsAgent.exe
    role: Observed Windows 2026.2.3.0 service image path; verify for installed edition.
    source: https://github.com/Devolutions/UniGetUI/issues/5273
    source_party: third-party
  domains:
  - value: devolutions.net
    role: Publisher/download host; Agent management destination depends on deployment.
    source: https://devolutions.net/agent/
    source_party: first-party
    detect: false
  certificates: []
recent_research: []
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Devolutions%20Agent
  scope_note: No exact Devolutions Agent CPE was confirmed; RDM and Gateway are separate products.
cve_snapshot:
  checked_utc: '2026-12-07T17:01:50Z'
  window_start_utc: '2026-06-07'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
updated: '2026-12-07'
updated_utc: '2026-12-07T17:01:50Z'
---

# Devolutions Agent

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Devolutions%20Agent). No exact Devolutions Agent CPE was confirmed; RDM and Gateway are separate products.

## Application brief

Devolutions Agent is a privileged background service for centralized Devolutions Gateway updates, Privileged Endpoint and Desktop Management (PEDM), remote script execution and related integrations. It is a separate installed product from the Gateway server and the Remote Desktop Manager operator console. The official download center offers a Windows MSI and Linux Debian package.

## Endpoint footprint

A 2026 issue in a Devolutions-owned tracker reports `DevolutionsAgent` running as LocalSystem from `C:\Program Files\Devolutions\Agent\DevolutionsAgent.exe`; the user-supplied observation is version-scoped third-party evidence. The first-party download center confirms Windows and Linux packages. An exact Linux service process/path was not established, so there is no Linux-specific endpoint indicator or detection yet. No macOS Agent package is listed.

## Operating system support

- **Windows:** Windows system service distributed as MSI for x64/ARM64. ([first-party](https://devolutions.net/agent/)).
- **Linux:** Linux background Agent offered as a Debian package; installed executable and service name require validation. ([first-party](https://devolutions.net/download-center/)).

## Network telemetry

The Agent talks to configured Devolutions Server or Devolutions Cloud services and can broker Gateway and package operations. The target hostname is tenant-specific; `devolutions.net` is a publisher context lead. Pair the service process with approved management server configuration, privileged task logs and administrative identity.

## Signing certificates

No current product-specific Authenticode signer or leaf certificate was verified for `DevolutionsAgent.exe`. The first-party product page identifies the publisher, but publisher identity must not be substituted for a cryptographic signer observation.

## Company and iconography

Devolutions Inc. is based in Quebec, Canada and its corporate press materials date company formation to 2010. The Agent uses a distinct Devolutions Agent product mark under the company’s blue branding; Gateway and RDM icons may differ.

## Analyst notes

The reported Windows path is a single observed 2026.2.3.0 deployment, not an invariant installation location. The service can perform privileged actions, so a presence hit should be correlated with approved PEDM/Gateway functions and command audit records.

## TPRM intake considerations

Review Agent deployment scope, LocalSystem privilege, PEDM policy and approval, remote command authorization, Gateway update channels, management-server trust, package-broker rules, audit retention, vendor support, patch SLA, data residency and offboarding. Confirm whether Linux Agent is in the contracted release and independently inventory its host process.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T17:01:50Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

A [2026 UniGetUI issue](https://github.com/Devolutions/UniGetUI/issues/5273) describes Agent Broker interoperability and ACL troubleshooting, but it is a user report rather than a verified security vulnerability or CVE. No product-specific compromise report in the six-month window was verified.

## Sources and credits

- [Official Devolutions Agent product page](https://devolutions.net/agent/) (first-party)
- [Official Agent Windows and Linux packages](https://devolutions.net/download-center/) (first-party)
- [Agent Windows service description](https://devolutions.net/blog/spotlight-introducing-the-devolutions-agent/) (first-party)
- [Observed 2026 Agent service path](https://github.com/Devolutions/UniGetUI/issues/5273) (third-party)
- [Devolutions corporate press fact](https://devolutions.net/company/press-release/devolutions-unveils-enterprise-ready-device-enrollment-and-centralized-software-management-for-it-teams/) (first-party)
