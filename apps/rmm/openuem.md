---
title: OpenUEM
slug: openuem
vendor: OpenUEM project
website: https://openuem.eu/
summary: Self-hosted endpoint-management platform with cross-platform agents and remote-support
  functions.
category: rmm
supported_os:
- name: Windows
  scope: Agent installed as a Windows service; remote VNC and SFTP features are configurable.
  source: https://openuem.eu/docs/Installation/Agent/windows/
  source_party: first-party
- name: macOS
  scope: Intel and Apple Silicon agent packages; features vary from Windows.
  source: https://openuem.eu/docs/Installation/Agent/macos/
  source_party: first-party
- name: Linux
  scope: Debian/RPM family agent packages and systemd service.
  source: https://openuem.eu/docs/Installation/Agent/linux/
  source_party: first-party
indicators:
  binaries:
  - value: openuem-agent-setup.exe
    role: Official Windows agent installer; not a persistent process
    source: https://openuem.eu/docs/Installation/Agent/windows/
    source_party: first-party
    detect: false
  - value: openuem-agent.exe
    role: Windows service executable in reviewed agent source
    source: https://github.com/open-uem/openuem-agent
    source_party: first-party
    detect: true
  paths:
  - value: C:\Program Files\OpenUEM Agent\
    role: Windows agent installation directory
    source: https://openuem.eu/docs/Installation/Agent/windows/
    source_party: first-party
    detect: true
  domains: []
  certificates: []
recent_research: []
updated: '2026-12-07'
updated_utc: '2026-12-07T17:08:56Z'
platform_indicators:
  macOS:
    processes: []
    paths:
    - value: /Library/OpenUEMAgent/etc/openuem-agent/openuem.ini
      role: macOS agent configuration
      source: https://openuem.eu/docs/Installation/Agent/macos/
      source_party: first-party
      detect: false
  Linux:
    processes:
    - value: openuem-agent
      role: Linux agent systemd service executable
      source: https://openuem.eu/docs/Installation/Agent/linux/
      source_party: first-party
      detect: true
    paths:
    - value: /etc/openuem-agent/openuem.ini
      role: Linux agent configuration
      source: https://openuem.eu/docs/Installation/Agent/linux/
      source_party: first-party
      detect: false
    - value: /var/log/openuem-agent/openuem-agent.log
      role: Linux agent log
      source: https://lolrmm.io/tools/open-uem/
      source_party: third-party
      detect: false
---

# OpenUEM

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=OpenUEM). No exact current endpoint-product CPE was established during this review.

## Application brief

OpenUEM collects endpoint inventory and exposes managed file browsing, package deployment, settings, and supported remote assistance through a self-hosted console. Agents enter a waiting-for-admission state until an administrator admits them. [Agent model](https://openuem.eu/docs/Introduction/agents/).

## Endpoint footprint

The Windows installer writes the `C:\Program Files\OpenUEM Agent` tree and a service; the project also documents Linux configuration and macOS configuration under `/Library/OpenUEMAgent`. The macOS package is confirmed, but the current macOS executable basename was not verified. OpenUEM's own installation examples use operator-specified domains and ports.

**Windows executable names:** `openuem-agent-setup.exe` (context), `openuem-agent.exe`.  **Windows paths:** `C:\Program Files\OpenUEM Agent\`.  **macOS paths:** `/Library/OpenUEMAgent/etc/openuem-agent/openuem.ini` (context).  **Linux processes:** `openuem-agent`.  **Linux paths:** `/etc/openuem-agent/openuem.ini` (context), `/var/log/openuem-agent/openuem-agent.log` (context).

## Operating system support

- **Windows:** Agent installed as a Windows service; remote VNC and SFTP features are configurable. ([source](https://openuem.eu/docs/Installation/Agent/windows/); first-party).
- **macOS:** Intel and Apple Silicon agent packages; features vary from Windows. ([source](https://openuem.eu/docs/Installation/Agent/macos/); first-party).
- **Linux:** Debian/RPM family agent packages and systemd service. ([source](https://openuem.eu/docs/Installation/Agent/linux/); first-party).

## Network telemetry

The agent uses a configured NATS server and optional SFTP and VNC proxy endpoints. Example domains and port numbers in deployment documentation are configuration examples, not universal indicators. Collect the configured server name, certificate chain, and permitted inbound agent ports for the deployment.

## Signing certificates

The Windows installer documentation says it is digitally signed, but does not establish a stable signer name and certificate fingerprint for the current release. Agent TLS certificates authenticate to the management plane and are not code-signing certificates.

## Company and iconography

The [OpenUEM project](https://openuem.eu/) presents the project's logo and Apache-2.0 open-source identity. A corporate publisher founding year and country are not asserted for this project.

## Analyst notes

Use these artifacts as application-presence leads. Confirm the full image path, installation lineage, signer or package source, management tenant, and an approved support record before attributing an endpoint to authorized use. A name match alone cannot establish enrollment or malicious activity.

## TPRM intake considerations

Self-hosting shifts server security and key custody to the operator. Review agent admission, certificate/private-key distribution, administrator roles, package and script authority, SFTP/VNC exposure, audit exports, and upgrade/rollback procedures.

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

- [https://openuem.eu/docs/Installation/Agent/windows/](https://openuem.eu/docs/Installation/Agent/windows/) (First party)
- [https://openuem.eu/docs/Installation/Agent/macos/](https://openuem.eu/docs/Installation/Agent/macos/) (First party)
- [https://openuem.eu/docs/Installation/Agent/linux/](https://openuem.eu/docs/Installation/Agent/linux/) (First party)
- [https://github.com/open-uem/openuem-agent](https://github.com/open-uem/openuem-agent) (First party)
- [https://lolrmm.io/tools/open-uem/](https://lolrmm.io/tools/open-uem/) (Third party)
- [https://openuem.eu/docs/Introduction/agents/](https://openuem.eu/docs/Introduction/agents/) (First party)
- [https://openuem.eu/](https://openuem.eu/) (First party)
- [https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=OpenUEM](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=OpenUEM) (Third party)
- [https://lolrmm.io/about/](https://lolrmm.io/about/) (Third party)
