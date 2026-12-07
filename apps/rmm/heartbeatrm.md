---
title: HeartbeatRM
slug: heartbeatrm
category: rmm
summary: Windows remote-management agent with persistent service and updater.
vendor: HeartbeatRM
website: https://heartbeatrm.com/
supported_os:
- name: Windows
  scope: Installed HeartbeatRM agent service for browser-console remote management.
  source: https://heartbeatrm.com/
  source_party: first-party
indicators:
  binaries:
  - value: hbrm-x64.exe
    role: Windows HeartbeatRM agent service image observed in sandbox firewall command.
    source: https://any.run/report/ed936f514c58abdeac8466e110bad48569f4754ad7bb15aa9a04d9befd4b0af4/881d4299-5668-4250-b29f-a79857b38f97
    source_party: third-party
  paths:
  - value: C:\Program Files (x86)\HeartbeatRM\hbrm-x64.exe
    role: Observed agent image targeted by Windows Firewall rule.
    source: https://any.run/report/ed936f514c58abdeac8466e110bad48569f4754ad7bb15aa9a04d9befd4b0af4/881d4299-5668-4250-b29f-a79857b38f97
    source_party: third-party
  domains:
  - value: heartbeatrm.com
    role: Product service, relay, or distribution host; pair with endpoint process and approved tenant.
    source: https://lolrmm.io/tools/heartbeatrm/
    source_party: third-party
  certificates: []
windows_process_path_guard: true
recent_research: []
updated: '2026-12-07'
updated_utc: '2026-12-07T12:59:08Z'
---

# HeartbeatRM

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=HeartbeatRM). No exact current product mapping was verified in the reviewed NVD keyword search. Family-name and unrelated-product hits were excluded; recheck the dictionary before treating this as a zero-CVE result.

## Application brief

HeartbeatRM is a remote monitoring and management platform with Windows agent deployment. Its agent supports remote control and administrative maintenance. Public forensic reporting has also observed the legitimate agent inside social-engineering campaigns, so the presence signal requires authorization context. [HeartbeatRM](https://heartbeatrm.com/) publishes the product; [LOLRMM](https://lolrmm.io/tools/heartbeatrm/) provides the RMM research lead.

## Endpoint footprint

**Windows processes and executables**

- `hbrm-x64.exe` — Windows HeartbeatRM agent service image observed in sandbox firewall command. ([third party](https://any.run/report/ed936f514c58abdeac8466e110bad48569f4754ad7bb15aa9a04d9befd4b0af4/881d4299-5668-4250-b29f-a79857b38f97))

**Windows folders and paths**

- `C:\Program Files (x86)\HeartbeatRM\hbrm-x64.exe` — Observed agent image targeted by Windows Firewall rule. ([third party](https://any.run/report/ed936f514c58abdeac8466e110bad48569f4754ad7bb15aa9a04d9befd4b0af4/881d4299-5668-4250-b29f-a79857b38f97))

## Operating system support

**Windows** are covered by the linked product support evidence. Scope and install layout can differ by release.

## Network telemetry

The agent uses tenant-specific HeartbeatRM infrastructure over HTTPS. LOLRMM lists heartbeatrm.com and its subdomains; those broad names require correlation with hbrm-x64.exe and the organization tenant. A sandbox observed a TCP 443 firewall allowance for the agent image.

**Reviewed hostname leads**

- `heartbeatrm.com` — Product service, relay, or distribution host; pair with endpoint process and approved tenant. ([third party](https://lolrmm.io/tools/heartbeatrm/))

## Signing certificates

No product-specific signer name or complete leaf certificate was established. Confirm Authenticode or platform code-signing metadata on the installed build before creating signer-based rules.

## Company and iconography

HeartbeatRM markets its product under its own name and icon. Its terms identify Viocle LLC, doing business as HeartbeatRM, as the licensor; its privacy policy gives a Bellingham, Washington, United States address. A founding year was not reliably established from the reviewed material.

## Analyst notes

The sandbox sample came from a suspicious lure, so it proves observed endpoint artifacts, not that the publisher is malicious. Inspect install origin, service and updater creation, operator tenant, initial remote connection and any subsequent tool execution.

## TPRM intake considerations

Ask for legal contracting entity, operating location, console MFA/SSO, session approval and recording, agent privilege, remote command/file capabilities, data processed, retention, security attestations, incident notice, update signing and endpoint offboarding.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T12:59:08Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific malware or security research story published in the six months from 2026-06-07 through 2026-12-07 UTC was verified in this review. This is a research gap, not evidence of no abuse or security issues.

## Credits and sources

- [HeartbeatRM terms](https://heartbeatrm.com/terms-of-use/) (first party; legal entity)
- [HeartbeatRM privacy policy](https://heartbeatrm.com/privacy-policy/) (first party; US address)
- [LOLRMM HeartbeatRM record](https://lolrmm.io/tools/heartbeatrm/) (third party; source lead and contributor credit)
- [LOLRMM contributors and project](https://lolrmm.io/about/) (third party)
- [HeartbeatRM sandbox observation](https://any.run/report/ed936f514c58abdeac8466e110bad48569f4754ad7bb15aa9a04d9befd4b0af4/881d4299-5668-4250-b29f-a79857b38f97) (third party)
