---
title: TiFLUX
slug: tiflux
category: rmm
summary: IT service desk and remote agent for asset inventory, command execution,
  screenshots, and remote support.
vendor: TiFLUX
website: https://tiflux.com/
supported_os:
- name: Windows
  scope: TiFLUX MSI agent with TiService SYSTEM service and TiAgent desktop tray process.
  source: https://guia-de-uso.tiflux.com/sistema/recursos/recursos
  source_party: first-party
- name: macOS
  scope: TiFLUX macOS agent package for service-desk and remote-access workflows;
    executable/path unverified.
  source: https://guia-de-uso.tiflux.com/sistema/recursos/recursos
  source_party: first-party
- name: Linux
  scope: TiFLUX Linux agent package; remote access requires supported Xorg and Systemd
    environment.
  source: https://guia-de-uso.tiflux.com/sistema/recursos/recursos
  source_party: first-party
indicators:
  binaries:
  - value: TiService.exe
    role: Windows SYSTEM service for enrolled TiFLUX agent.
    source: https://lolrmm.io/tools/tiflux/
    source_party: third-party
  - value: TiAgent.exe
    role: Interactive user agent in the desktop subdirectory.
    source: https://lolrmm.io/tools/tiflux/
    source_party: third-party
  - value: TiUpdateService.exe
    role: Agent updater; service registration was not independently established.
    source: https://lolrmm.io/tools/tiflux/
    source_party: third-party
    detect: false
  paths:
  - value: C:\Program Files (x86)\TiFLUX\TiService.exe
    role: Service image in reviewed Windows MSI layout.
    source: https://lolrmm.io/tools/tiflux/
    source_party: third-party
  - value: C:\Program Files (x86)\TiFLUX\desktop\TiAgent.exe
    role: User-mode tray agent in reviewed MSI layout.
    source: https://lolrmm.io/tools/tiflux/
    source_party: third-party
  - value: C:\Program Files (x86)\TiFLUX\dependencies\ultravnc
    role: Bundled UltraVNC dependency directory; context only.
    source: https://lolrmm.io/tools/tiflux/
    source_party: third-party
    detect: false
  domains:
  - value: agent.tiflux.com
    role: Product service, relay, or distribution host; pair with endpoint process
      and approved tenant.
    source: https://lolrmm.io/tools/tiflux/
    source_party: third-party
  - value: app.tiflux.com
    role: Web console host; context only unless agent egress is separately verified.
    source: https://lolrmm.io/tools/tiflux/
    source_party: third-party
    detect: false
  certificates: []
windows_process_path_guard: true
recent_research: []
updated: '2026-12-07'
updated_utc: '2026-12-07T13:08:44Z'
---

# TiFLUX

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=TiFLUX). No exact current product mapping was verified in the reviewed NVD keyword search. Family-name and unrelated-product hits were excluded; recheck the dictionary before treating this as a zero-CVE result.

## Application brief

TiFLUX combines a technician ticketing console with an installed remote agent. The agent registers a managed computer to a tenant, records inventory, and can facilitate remote commands, screenshots, and interactive control through a bundled UltraVNC component. The Splashtop integration is optional and should not be confused with the TiFLUX service. [TiFLUX](https://tiflux.com/) publishes the product; [LOLRMM](https://lolrmm.io/tools/tiflux/) provides the RMM research lead.

## Endpoint footprint

**Windows processes and executables**

- `TiService.exe` — Windows SYSTEM service for enrolled TiFLUX agent. ([third party](https://lolrmm.io/tools/tiflux/))
- `TiAgent.exe` — Interactive user agent in the desktop subdirectory. ([third party](https://lolrmm.io/tools/tiflux/))
- `TiUpdateService.exe` — Agent updater; service registration was not independently established. ([third party](https://lolrmm.io/tools/tiflux/))

**Windows folders and paths**

- `C:\Program Files (x86)\TiFLUX\TiService.exe` — Service image in reviewed Windows MSI layout. ([third party](https://lolrmm.io/tools/tiflux/))
- `C:\Program Files (x86)\TiFLUX\desktop\TiAgent.exe` — User-mode tray agent in reviewed MSI layout. ([third party](https://lolrmm.io/tools/tiflux/))
- `C:\Program Files (x86)\TiFLUX\dependencies\ultravnc` — Bundled UltraVNC dependency directory; context only. ([third party](https://lolrmm.io/tools/tiflux/))

**macOS evidence gap.** The publisher supports macOS, but this review did not establish a stable, product-specific resident executable or folder path for that OS. No macOS process/path detection is generated.

**Linux evidence gap.** The publisher supports Linux, but this review did not establish a stable, product-specific resident executable or folder path for that OS. No Linux process/path detection is generated.

## Operating system support

**Windows**, **macOS**, **Linux** are covered by the linked product support evidence. Scope and install layout can differ by release.

## Network telemetry

The reviewed agent uses tenant subdomains under tiflux.com and HTTPS; LOLRMM identifies agent.tiflux.com and app.tiflux.com. An optional Splashtop integration has its own network identity. Pair any destination with the TiFLUX agent process and the customer tenant before attribution.

**Reviewed hostname leads**

- `agent.tiflux.com` — Product service, relay, or distribution host; pair with endpoint process and approved tenant. ([third party](https://lolrmm.io/tools/tiflux/))
- `app.tiflux.com` — Web console host; context only unless agent egress is separately verified. ([third party](https://lolrmm.io/tools/tiflux/))

## Signing certificates

No product-specific signer name or complete leaf certificate was established. Confirm Authenticode or platform code-signing metadata on the installed build before creating signer-based rules.

## Company and iconography

TiFLUX is a Brazilian service-desk vendor based in Joinville. A 2018 company announcement described the business as a little over a year old, placing its start around 2017. The official site supplies its TiFLUX wordmark and agent product icon; tenant branding can vary.

## Analyst notes

A Windows TiFLUX installation can legitimately launch UltraVNC components. Investigate the service install time, signed MSI provenance, tenant registration, and whether the machine is approved for technician access. The vendor documents macOS and Linux packages, but their current resident process and install paths were not independently established here. Linux remote access requires the supported Xorg/Systemd environment.

## TPRM intake considerations

Ask for tenant boundaries, technician MFA/SSO, consent and session recording, command execution permissions, unattended access policy, asset inventory scope, log retention, subprocessor use, and the process for revoking a departed technician. Determine whether optional Splashtop control is enabled and governed by a separate agreement.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T12:59:08Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific malware or security research story published in the six months from 2026-06-07 through 2026-12-07 UTC was verified in this review. This is a research gap, not evidence of no abuse or security issues.

## Credits and sources

- [TiFLUX cross-platform agent installation](https://guia-de-uso.tiflux.com/sistema/recursos/recursos) (first party)
- [LOLRMM TiFLUX record](https://lolrmm.io/tools/tiflux/) (third party; source lead and contributor credit)
- [LOLRMM contributors and project](https://lolrmm.io/about/) (third party)
- [TiFLUX remote agent](https://tiflux.com/agente-inteligente-acesso-remoto/) (first party)
- [Mac agent guide](https://guia-de-uso.tiflux.com/recursos-1/recursos/agente-mac) (first party)
- [Company investment announcement](https://tiflux.com/blog/tiflux-de-joinville-recebe-investimento-da-taonga-para-acelerar-crescimento/) (first party)
