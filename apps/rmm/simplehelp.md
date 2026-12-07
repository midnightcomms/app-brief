---
title: SimpleHelp
slug: simplehelp
category: rmm
summary: Self-hosted remote-support server with technician console and persistent Remote Access Service.
vendor: SimpleHelp Ltd
website: https://simple-help.com/
supported_os:
- name: Windows
  scope: Persistent Remote Access Service under ProgramData JWrapper-Remote Access.
  source: https://guides.simple-help.com/kb---locating-the-remote-access-service-installation-folder
  source_party: first-party
- name: macOS
  scope: Persistent Remote Access Service under Library Application Support JWrapper-Remote Access.
  source: https://guides.simple-help.com/kb---locating-the-remote-access-service-installation-folder
  source_party: first-party
- name: Linux
  scope: Persistent Remote Access Service under /opt/JWrapper-Remote Access with 32-bit or 64-bit launchers.
  source: https://guides.simple-help.com/kb---locating-the-remote-access-service-installation-folder
  source_party: first-party
indicators:
  binaries:
  - value: Remote AccessWinLauncher.exe
    role: Windows launcher for the persistent Remote Access Service; vendor removal guide invokes this image.
    source: https://guides.simple-help.com/kb---removing-the-remote-access-service
    source_party: first-party
  - value: SimpleService.exe
    role: Service manager observed with SimpleHelp on Windows.
    source: https://www.processchecker.com/file/SimpleService.exe.html
    source_party: third-party
    detect: false
  paths:
  - value: C:\ProgramData\JWrapper-Remote Access\Remote AccessWinLauncher.exe
    role: RAS launcher beneath documented Windows installation root.
    source: https://guides.simple-help.com/kb---removing-the-remote-access-service
    source_party: first-party
  - value: C:\ProgramData\JWrapper-Remote Access
    role: Persistent RAS installation directory; context only.
    source: https://guides.simple-help.com/kb---locating-the-remote-access-service-installation-folder
    source_party: first-party
    detect: false
  domains: []
  certificates: []
windows_process_path_guard: true
recent_research:
- title: SimpleHelp Authentication Bypass via Missing OIDC JWT Signature Verification
  url: https://horizon3.ai/attack-research/disclosures/cve-2026-48558-simplehelp-authentication-bypass-iocs/
  published_utc: '2026-06-12'
  scope_note: Horizon3.ai analyzes CVE-2026-48558 in OIDC-enabled SimpleHelp servers; this is a server issue, not proof of endpoint RAS compromise.
- title: SimpleHelp Releases Advisory for Authentication Bypass Vulnerability
  url: https://digital.nhs.uk/cyber-alerts/2026/cc-4804
  published_utc: '2026-06-30'
  scope_note: NHS England describes the affected OIDC configurations and notes CISA KEV listing.
updated: '2026-12-07'
updated_utc: '2026-12-07T12:59:08Z'
platform_indicators:
  macOS:
    processes:
    - value: Remote Access Service
      role: Vendor-documented macOS RAS executable.
      source: https://guides.simple-help.com/kb---removing-the-remote-access-service
      source_party: first-party
    paths:
    - value: /Library/Application Support/JWrapper-Remote Access/JWAppsSharedConfig/SimpleGatewayService/Remote Access Service
      role: Vendor documented macOS service image.
      source: https://guides.simple-help.com/kb---removing-the-remote-access-service
      source_party: first-party
  Linux:
    processes:
    - value: Remote AccessLinLauncher64
      role: Documented 64-bit Linux RAS launcher.
      source: https://guides.simple-help.com/kb---removing-the-remote-access-service
      source_party: first-party
    - value: Remote AccessLinLauncher32
      role: Documented 32-bit Linux RAS launcher.
      source: https://guides.simple-help.com/kb---removing-the-remote-access-service
      source_party: first-party
    paths:
    - value: /opt/JWrapper-Remote Access/Remote AccessLinLauncher64
      role: Documented 64-bit Linux service image.
      source: https://guides.simple-help.com/kb---removing-the-remote-access-service
      source_party: first-party
    - value: /opt/JWrapper-Remote Access/Remote AccessLinLauncher32
      role: Documented 32-bit Linux service image.
      source: https://guides.simple-help.com/kb---removing-the-remote-access-service
      source_party: first-party
---

# SimpleHelp

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=SimpleHelp). No exact current product mapping was verified in the reviewed NVD keyword search. Family-name and unrelated-product hits were excluded; recheck the dictionary before treating this as a zero-CVE result.

## Application brief

SimpleHelp supplies a server, technician console, attended customer client, and a persistent Remote Access Service (RAS). The RAS is installed on endpoints to make them available to approved technicians even when a user is absent. The server is commonly customer hosted, so agent traffic is not tied to one universal SimpleHelp hostname. [SimpleHelp Ltd](https://simple-help.com/) publishes the product; [LOLRMM](https://lolrmm.io/tools/simplehelp/) provides the RMM research lead.

## Endpoint footprint

**Windows processes and executables**

- `Remote AccessWinLauncher.exe` — Windows launcher for the persistent Remote Access Service; vendor removal guide invokes this image. ([first party](https://guides.simple-help.com/kb---removing-the-remote-access-service))
- `SimpleService.exe` — Service manager observed with SimpleHelp on Windows; context only because its install path may differ from the RAS launcher. ([third party](https://www.processchecker.com/file/SimpleService.exe.html))

**Windows folders and paths**

- `C:\ProgramData\JWrapper-Remote Access\Remote AccessWinLauncher.exe` — RAS launcher beneath documented Windows installation root. ([first party](https://guides.simple-help.com/kb---removing-the-remote-access-service))
- `C:\ProgramData\JWrapper-Remote Access` — Persistent RAS installation directory; context only. ([first party](https://guides.simple-help.com/kb---locating-the-remote-access-service-installation-folder))

**macOS evidence**

- `Remote Access Service` — Vendor-documented macOS RAS executable. ([first party](https://guides.simple-help.com/kb---removing-the-remote-access-service))
- `/Library/Application Support/JWrapper-Remote Access/JWAppsSharedConfig/SimpleGatewayService/Remote Access Service` — Vendor documented macOS service image. ([first party](https://guides.simple-help.com/kb---removing-the-remote-access-service))

**Linux evidence**

- `Remote AccessLinLauncher64` — Documented 64-bit Linux RAS launcher. ([first party](https://guides.simple-help.com/kb---removing-the-remote-access-service))
- `Remote AccessLinLauncher32` — Documented 32-bit Linux RAS launcher. ([first party](https://guides.simple-help.com/kb---removing-the-remote-access-service))
- `/opt/JWrapper-Remote Access/Remote AccessLinLauncher64` — Documented 64-bit Linux service image. ([first party](https://guides.simple-help.com/kb---removing-the-remote-access-service))
- `/opt/JWrapper-Remote Access/Remote AccessLinLauncher32` — Documented 32-bit Linux service image. ([first party](https://guides.simple-help.com/kb---removing-the-remote-access-service))

## Operating system support

**Windows**, **macOS**, **Linux** are covered by the linked product support evidence. Scope and install layout can differ by release.

## Network telemetry

The RAS connects to the organization-selected SimpleHelp server. The approved server URL is held in local RAS configuration, so simple-help.com is a publisher website rather than a universal endpoint telemetry marker. Hunt new TLS destinations from the RAS launcher and compare with the approved server and certificate.

## Signing certificates

A reviewed source reports the signer name **SimpleHelp Ltd** for a product sample ([source](https://lolrmm.io/tools/simplehelp/)). This is a sample-scoped publisher identity, not a reusable leaf certificate or permission to allow every signed binary. No full leaf certificate chain, serial, SHA-256 fingerprint and expiry were verified for this brief. Validate the installed file's signature before relying on the signer.

## Company and iconography

SimpleHelp Ltd says it was founded in October 2007 by Antony Miguel and George Christelis. UK Companies House records its 2007 Scottish incorporation. Its official product site provides the SimpleHelp name and logo; operators can brand client downloads.

## Analyst notes

Ransomware actors have abused legitimate SimpleHelp deployments and server vulnerabilities. Investigate the server version, exposed access path, technician account/MFA configuration, RAS installation source, recent remote sessions and commands. A server CVE does not automatically mean the installed endpoint RAS is vulnerable.

## TPRM intake considerations

Request server owner and hosting location, external exposure, authentication architecture including OIDC signature validation, privileged technician roles, MFA, session recording, file transfer and shell policy, customer consent, retention, patch cadence, and evidence of endpoint offboarding. Verify remediation of CVE-2026-48558 where OIDC was configured.

## CVEs published in the past six months

**Verified NVD product mentions: at least 1.** These CVEs were published from 2026-06-07 through 2026-12-07 UTC and mention this product explicitly; checked 2026-12-07T12:59:08Z. No current product CPE is mapped, so this is a minimum observed list, not an exhaustive product CVE count. Check the affected edition, OS, and version for each row.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-48558](https://nvd.nist.gov/vuln/detail/CVE-2026-48558) | 2026-06-12 | OIDC-enabled SimpleHelp servers through 5.5.15 or 6.0 prereleases before RC2 can accept forged unsigned identity tokens, allowing a remote attacker to obtain technician access. | 9.5 (v4.0, CRITICAL) |

## Threat intelligence and security research

- [SimpleHelp Authentication Bypass via Missing OIDC JWT Signature Verification](https://horizon3.ai/attack-research/disclosures/cve-2026-48558-simplehelp-authentication-bypass-iocs/) (2026-06-12 UTC) — Horizon3.ai analyzes CVE-2026-48558 in OIDC-enabled SimpleHelp servers; this is a server issue, not proof of endpoint RAS compromise.
- [SimpleHelp Releases Advisory for Authentication Bypass Vulnerability](https://digital.nhs.uk/cyber-alerts/2026/cc-4804) (2026-06-30 UTC) — NHS England describes the affected OIDC configurations and notes CISA KEV listing.

The [publisher runtime notice](https://guides.simple-help.com/kb---security-vulnerabilities-11-2026.html) also describes CVE-2026-114938 in a bundled server runtime on qualifying x86-64/AVX-512 systems. It states that the Technician Console and RAS need no update. Because the NVD record targets OpenJDK rather than a SimpleHelp product CPE, that inherited-component issue is excluded from the product-specific CVE count above.

## Credits and sources

- [LOLRMM SimpleHelp record](https://lolrmm.io/tools/simplehelp/) (third party; source lead and contributor credit)
- [LOLRMM contributors and project](https://lolrmm.io/about/) (third party)
- [RAS folder guide](https://guides.simple-help.com/kb---locating-the-remote-access-service-installation-folder) (first party)
- [RAS removal guide](https://guides.simple-help.com/kb---removing-the-remote-access-service) (first party)
- [SimpleHelp company](https://simple-help.com/about) (first party)
- [Companies House](https://find-and-update.company-information.service.gov.uk/company/SC331902) (third party)
- [Server runtime security notice](https://guides.simple-help.com/kb---security-vulnerabilities-11-2026.html) (first party)
