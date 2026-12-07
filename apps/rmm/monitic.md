---
title: Monitic
slug: monitic
category: rmm
summary: Remote access, monitoring, backup, and asset operations through a Windows
  endpoint agent.
vendor: Vault Bilişim Sistemleri
website: https://www.monitic.com/
supported_os:
- name: Windows
  scope: Installed primary agent.exe and amon.exe watchdog services in Program Files
    Monitic.
  source: https://www.monitic.com/en/products/remote-access-and-control
  source_party: first-party
indicators:
  binaries:
  - value: agent.exe
    role: Monitic primary agent service; generic filename must be paired with its
      vendor path.
    source: https://lolrmm.io/tools/monitic/
    source_party: third-party
  - value: amon.exe
    role: Monitic watchdog service.
    source: https://lolrmm.io/tools/monitic/
    source_party: third-party
  paths:
  - value: C:\Program Files\Monitic\agent.exe
    role: Primary agent executable observed in reviewed samples.
    source: https://lolrmm.io/tools/monitic/
    source_party: third-party
  - value: C:\Program Files\Monitic\amon.exe
    role: Watchdog service image observed in reviewed samples.
    source: https://lolrmm.io/tools/monitic/
    source_party: third-party
  - value: C:\Program Files\Monitic\conf.json
    role: Agent configuration file; context only.
    source: https://lolrmm.io/tools/monitic/
    source_party: third-party
    detect: false
  domains:
  - value: api.monitic.com
    role: Product service, relay, or distribution host; pair with endpoint process
      and approved tenant.
    source: https://lolrmm.io/tools/monitic/
    source_party: third-party
  - value: app.monitic.com
    role: Web console host; context only, not an agent check-in destination.
    source: https://lolrmm.io/tools/monitic/
    source_party: third-party
    detect: false
  - value: turn.monitic.com
    role: Product service, relay, or distribution host; pair with endpoint process
      and approved tenant.
    source: https://lolrmm.io/tools/monitic/
    source_party: third-party
  certificates: []
windows_process_path_guard: true
recent_research: []
updated: '2026-12-07'
updated_utc: '2026-12-07T13:08:44Z'
---

# Monitic

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Monitic). No exact current product mapping was verified in the reviewed NVD keyword search. Family-name and unrelated-product hits were excluded; recheck the dictionary before treating this as a zero-CVE result.

## Application brief

Monitic combines a management console with remote access, device monitoring and backup. Its Windows installation includes a primary agent and a separate monitor/watchdog service. The main agent embeds remote desktop components and backup functionality, so presence can imply several high privilege capabilities. [Vault Bilişim Sistemleri](https://www.monitic.com/) publishes the product; [LOLRMM](https://lolrmm.io/tools/monitic/) provides the RMM research lead.

## Endpoint footprint

**Windows processes and executables**

- `agent.exe` — Monitic primary agent service; generic filename must be paired with its vendor path. ([third party](https://lolrmm.io/tools/monitic/))
- `amon.exe` — Monitic watchdog service. ([third party](https://lolrmm.io/tools/monitic/))

**Windows folders and paths**

- `C:\Program Files\Monitic\agent.exe` — Primary agent executable observed in reviewed samples. ([third party](https://lolrmm.io/tools/monitic/))
- `C:\Program Files\Monitic\amon.exe` — Watchdog service image observed in reviewed samples. ([third party](https://lolrmm.io/tools/monitic/))
- `C:\Program Files\Monitic\conf.json` — Agent configuration file; context only. ([third party](https://lolrmm.io/tools/monitic/))

## Operating system support

**Windows** are covered by the linked product support evidence. Scope and install layout can differ by release.

## Network telemetry

LOLRMM sample analysis identifies api.monitic.com for check-in and integrity polling, app.monitic.com for console access, and turn.monitic.com for relay. The primary hostname and process pair are more useful than the broad `monitic.com` domain. Validate TLS destinations against the approved tenant.

**Reviewed hostname leads**

- `api.monitic.com` — Product service, relay, or distribution host; pair with endpoint process and approved tenant. ([third party](https://lolrmm.io/tools/monitic/))
- `app.monitic.com` — Web console host; context only, not an agent check-in destination. ([third party](https://lolrmm.io/tools/monitic/))
- `turn.monitic.com` — Product service, relay, or distribution host; pair with endpoint process and approved tenant. ([third party](https://lolrmm.io/tools/monitic/))

## Signing certificates

A reviewed source reports the signer name **VAULT BİLİŞİM SİSTEMLERİ LTD.ŞTİ.** for a product sample ([source](https://lolrmm.io/tools/monitic/)). This is a sample-scoped publisher identity, not a reusable leaf certificate or permission to allow every signed binary. No full leaf certificate chain, serial, SHA-256 fingerprint and expiry were verified for this brief. Validate the installed file's signature before relying on the signer.

## Company and iconography

The product is presented by Turkish technology company Vault Bilişim Sistemleri. An authoritative company founding year was not established in the reviewed sources. Official branding uses the Monitic wordmark and remote-management iconography; the installer signer is a distinct legal-name signal.

## Analyst notes

The filenames agent.exe and amon.exe are generic. Require the Monitic install directory, service metadata, signer and outbound destination before attribution. A backup or remote desktop subprocess can reflect normal product behavior; inspect technician actions and policy when use is unexpected.

## TPRM intake considerations

Request remote-control permission model, unattended access limits, backup data scope and encryption, retention and recovery testing, technician MFA/SSO, API key handling, session logs, incident notification, and removal of the primary agent and watchdog when the service ends.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T12:59:08Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific malware or security research story published in the six months from 2026-06-07 through 2026-12-07 UTC was verified in this review. This is a research gap, not evidence of no abuse or security issues.

## Credits and sources

- [LOLRMM Monitic record](https://lolrmm.io/tools/monitic/) (third party; source lead and contributor credit)
- [LOLRMM contributors and project](https://lolrmm.io/about/) (third party)
- [Monitic remote access product](https://www.monitic.com/en/products/remote-access-and-control) (first party)
