---
title: Medulla RMM
slug: medulla
vendor: Natsu SASU
website: https://medulla-tech.io/en/
summary: Open-source workstation management, deployment and compliance platform with cross-platform agents.
category: rmm
supported_os:
- name: Windows
  scope: Medulla endpoint agent on Windows 10 and later.
  source: https://github.com/medulla-tech
  source_party: first-party
- name: Linux
  scope: Medulla endpoint agent on supported Debian/Ubuntu-family workstations.
  source: https://github.com/medulla-tech
  source_party: first-party
- name: macOS
  scope: Medulla endpoint agent version 5.6.5 and later on supported macOS 26 devices.
  source: https://docs.medulla-tech.io/books/medulla-faq-u6w/page/installing-the-medulla-agent-on-macos
  source_party: first-party
indicators:
  binaries:
  - value: medulla.exe
    role: Windows Medulla agent process identified in vendor EDR guidance.
    source: https://docs.medulla-tech.io/books/medulla-faq-u6w/page/trend-micro-apex-one-alerts-regarding-paexec-used-by-medulla
    source_party: first-party
  - value: paexec.exe
    role: Bundled remote-execution helper; shared PAExec name is not unique to Medulla.
    source: https://docs.medulla-tech.io/books/medulla-faq-u6w/page/trend-micro-apex-one-alerts-regarding-paexec-used-by-medulla
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files\Medulla\
    role: Default Windows agent root corroborated by publisher log and EDR guidance.
    source: https://docs.medulla-tech.io/books/medulla-faq-u6w/page/trend-micro-apex-one-alerts-regarding-paexec-used-by-medulla
    source_party: first-party
  - value: C:\ProgramData\Medulla\
    role: Windows agent data/queue folder, not a process image path.
    source: https://docs.medulla-tech.io/books/medulla-faq-u6w/page/trend-micro-apex-one-alerts-regarding-paexec-used-by-medulla
    source_party: first-party
    detect: false
  - value: C:\Program Files\Medulla\bin\paexec.exe
    role: Bundled PAExec helper path; legitimate but not sufficient by itself for agent presence.
    source: https://docs.medulla-tech.io/books/medulla-faq-u6w/page/trend-micro-apex-one-alerts-regarding-paexec-used-by-medulla
    source_party: first-party
    detect: false
  domains:
  - value: medulla-tech.io
    role: Publisher website and documentation domain; runtime XMPP relay is tenant-specific.
    source: https://medulla-tech.io/en/
    source_party: first-party
    detect: false
  certificates: []
recent_research: []
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Medulla%20RMM
  scope_note: No exact Medulla RMM agent CPE was confirmed in this review; do not confuse this French
    product with similarly named unrelated software.
cve_snapshot:
  checked_utc: '2026-12-07T17:01:50Z'
  window_start_utc: '2026-06-07'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
updated: '2026-12-07'
updated_utc: '2026-12-07T17:01:50Z'
---

# Medulla RMM

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Medulla%20RMM). No exact Medulla RMM agent CPE was confirmed in this review; do not confuse this French product with similarly named unrelated software.

## Application brief

Medulla manages workstation inventory, software deployment, patching, compliance and remote assistance through an agent and self-hosted or managed server. The platform uses XMPP for real-time agent communication and can integrate Apache Guacamole for remote access. The Windows agent and its bundled PAExec remote-execution helper are distinct components with different evidentiary value.

## Endpoint footprint

The vendor’s EDR FAQ names the Windows `medulla.exe` process and `C:\Program Files\Medulla\` installation root; it also names `paexec.exe` under `bin`, but that helper is context only because PAExec is shared software. Vendor documentation supports Linux and macOS agents, including macOS `.pkg` installers from 5.6.5 onward. A diagnostic guide gives `/opt/Medulla` as a configurable Linux/macOS install-folder example, not a verified universal default; exact Unix process basenames remain a research gap, so no Linux or Mac-specific process hunt is emitted.

## Operating system support

- **Windows:** Medulla endpoint agent on Windows 10 and later. ([first-party](https://github.com/medulla-tech)).
- **Linux:** Medulla endpoint agent on supported Debian/Ubuntu-family workstations. ([first-party](https://github.com/medulla-tech)).
- **macOS:** Medulla endpoint agent version 5.6.5 and later on supported macOS 26 devices. ([first-party](https://docs.medulla-tech.io/books/medulla-faq-u6w/page/installing-the-medulla-agent-on-macos)).

## Network telemetry

Agents connect to the deployment’s Medulla server and XMPP relay; public SaaS and self-hosted deployments can use different hostnames. The publisher website is not a universal agent destination. Match `medulla.exe` with the configured management server, service identity and endpoint registration logs.

## Signing certificates

No product-specific Windows signer or leaf certificate for the current agent build was independently verified. The vendor describes installation via generated tenant packages; validate each downloaded package, hash, signature and update channel before allowing privileged execution.

## Company and iconography

Natsu SASU is a French company and the present Medulla publisher; its site describes taking over and relaunching the open-source Medulla project. An exact founding year for Natsu was not established. The product uses its own Medulla logo in the site and console, distinct from the Natsu company name.

## Analyst notes

A Windows `paexec.exe` hit without the Medulla path and parent process is too generic. The product can run as SYSTEM and execute approved deployment tasks, so endpoint enrollment and administrative authorization matter. Distinguish the Medulla agent from separately installed Guacamole infrastructure.

## TPRM intake considerations

Ask whether deployment is self-hosted, private SaaS or shared SaaS; identify operator and relay geography, XMPP encryption, SSO/MFA and roles, package/script approval, PAExec use, remote-session consent, logging and retention, update package signing, open-source support/SLA, vulnerability response, subcontractors and offboarding controls.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T17:01:50Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No Medulla-specific threat or security-research story published in the six-month window was verified. The vendor’s [EDR exclusion guidance](https://docs.medulla-tech.io/books/medulla-faq-u6w/page/trend-micro-apex-one-alerts-regarding-paexec-used-by-medulla) explains why PAExec can trigger alerts; it does not itself allege compromise.

## Sources and credits

- [Medulla publisher and product scope](https://medulla-tech.io/en/) (first-party)
- [Medulla agent OS matrix](https://github.com/medulla-tech) (first-party)
- [Windows agent and helper paths](https://docs.medulla-tech.io/books/medulla-faq-u6w/page/trend-micro-apex-one-alerts-regarding-paexec-used-by-medulla) (first-party)
- [macOS installer guide](https://docs.medulla-tech.io/books/medulla-faq-u6w/page/installing-the-medulla-agent-on-macos) (first-party)
- [Cross-platform diagnostic and install-folder caveat](https://docs.medulla-tech.io/books/medulla-faq-u6w/page/windows-linux-mac-agent-issue) (first-party)
- [Natsu company identity](https://medulla-tech.io/en/about-natsu/) (first-party)
