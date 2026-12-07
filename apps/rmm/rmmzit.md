---
title: RMMZit
slug: rmmzit
vendor: RMMZit open-source project
website: https://rmmzit.com/
summary: Self-hosted RMM with Windows and Linux agents for monitoring, remote support,
  patching, and scripts.
category: rmm
supported_os:
- name: Windows
  scope: Windows MSI endpoint agent, 64-bit Windows 10/11 and supported Server releases.
  source: https://github.com/Max-Zit/rmmzit
  source_party: first-party
- name: Linux
  scope: Installable systemd agent for x86-64/ARM64 distributions.
  source: https://github.com/Max-Zit/rmmzit
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
recent_research: []
updated: '2026-12-07'
updated_utc: '2026-12-07T17:08:56Z'
platform_indicators:
  Linux:
    processes:
    - value: rmmzit-agent-linux-amd64
      role: Linux x86-64 agent executable supplied by server; architecture-specific
      source: https://github.com/Max-Zit/rmmzit
      source_party: first-party
      detect: true
    paths: []
---

# RMMZit

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=RMMZit). No exact current endpoint-product CPE was established during this review.

## Application brief

RMMZit is a self-hosted remote-management product with inventory, monitoring, browser-based desktop and terminal, file access, scripts, patching, reports, and per-customer access. Its own documentation says the first release was in October 2026 and describes production-like MSI and Linux agent packages, plus an active release channel.

## Endpoint footprint

The vendor repository documents Windows `rmmzit-agent-x64.msi` and Linux `rmmzit-agent-linux-amd64`; Linux ARM64 uses a different artifact. Agents register as services and dial outbound. No current installed Windows executable basename or fixed folder was verified, so the Windows MSI is a package identity lead rather than a process indicator. macOS is explicitly unsupported.

**Linux processes:** `rmmzit-agent-linux-amd64`.

## Operating system support

- **Windows:** Windows MSI endpoint agent, 64-bit Windows 10/11 and supported Server releases. ([source](https://github.com/Max-Zit/rmmzit); first-party).
- **Linux:** Installable systemd agent for x86-64/ARM64 distributions. ([source](https://github.com/Max-Zit/rmmzit); first-party).

## Network telemetry

The default self-hosted deployment separates console HTTPS/8443 from outbound agent HTTPS/8444, but both ports and hostname can be configured. The agent pins the management server certificate and executes server-signed commands. There is no universal remote domain to hunt.

## Signing certificates

The project documents a signed release/update manifest and server-signed commands, but a Windows Authenticode signer and certificate fingerprint were not verified. These mechanisms must be assessed separately.

## Company and iconography

The [RMMZit repository](https://github.com/Max-Zit/rmmzit) and [product site](https://rmmzit.com/) provide the current name and marks. It is a young AGPLv3 project with optional commercial support; a legal publisher founding date and jurisdiction were not established.

## Analyst notes

Use these artifacts as application-presence leads. Confirm the full image path, installation lineage, signer or package source, management tenant, and an approved support record before attributing an endpoint to authorized use. A name match alone cannot establish enrollment or malicious activity.

## TPRM intake considerations

Remote terminal, file transfer, desktop, scripting, and patching create broad endpoint authority. Review the young project's release provenance, signing keys, support entity, role model, approval/consent settings, server exposure, backup recovery, and update-testing practice before an enterprise rollout.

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

- [https://github.com/Max-Zit/rmmzit](https://github.com/Max-Zit/rmmzit) (First party)
- [https://rmmzit.com/](https://rmmzit.com/) (First party)
- [https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=RMMZit](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=RMMZit) (Third party)
