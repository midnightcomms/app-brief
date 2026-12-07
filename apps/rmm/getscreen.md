---
title: Getscreen.me
slug: getscreen
category: rmm
summary: Remote desktop agent for attended and unattended access across Windows, macOS,
  and Linux.
vendor: Point B LTD
website: https://getscreen.me/
supported_os:
- name: Windows
  scope: Portable or installed Getscreen.me agent, with optional permanent access.
  source: https://docs.getscreen.me/user-guides/installation/
  source_party: first-party
- name: macOS
  scope: Getscreen.me Agent App with optional daemon/autorun for permanent access.
  source: https://docs.getscreen.me/user-guides/installation/
  source_party: first-party
- name: Linux
  scope: Getscreen.me package or standalone binary, with optional service installation.
  source: https://docs.getscreen.me/user-guides/installation/
  source_party: first-party
indicators:
  binaries:
  - value: getscreen.exe
    role: Default Windows agent executable; branding can alter filename.
    source: https://docs.getscreen.me/user-guides/installation/
    source_party: first-party
  paths:
  - value: C:\ProgramData\Getscreen.me
    role: Observed Windows agent data and logs directory; context only.
    source: https://sagalabs.dk/blog/getscreen-yet-another-rmm
    source_party: third-party
    detect: false
  - value: C:\Program Files\Getscreen.me
    role: LOLRMM Windows installed-app path; exact release layout can vary.
    source: https://lolrmm.io/tools/getscreen/
    source_party: third-party
    detect: false
  domains:
  - value: getscreen.me
    role: Product service, relay, or distribution host; pair with endpoint process
      and approved tenant.
    source: https://lolrmm.io/tools/getscreen/
    source_party: third-party
  certificates: []
windows_process_path_guard: false
recent_research: []
updated: '2026-12-07'
updated_utc: '2026-12-07T13:08:44Z'
platform_indicators:
  macOS:
    processes:
    - value: Getscreen.me
      role: macOS Agent App process in vendor command example.
      source: https://docs.getscreen.me/user-guides/agent-app-settings/
      source_party: first-party
    paths:
    - value: /Applications/Getscreen.me.app/Contents/MacOS/Getscreen.me
      role: Vendor-documented macOS agent executable.
      source: https://docs.getscreen.me/user-guides/agent-app-settings/
      source_party: first-party
  Linux:
    processes:
    - value: getscreen.me
      role: Linux agent executable in vendor install and register commands.
      source: https://docs.getscreen.me/user-guides/installation/
      source_party: first-party
    paths:
    - value: /etc/getscreen.me/config
      role: Linux agent configuration context; not an image path.
      source: https://docs.getscreen.me/change-log/agent/linux/
      source_party: first-party
      detect: false
---

# Getscreen.me

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Getscreen.me). No exact current product mapping was verified in the reviewed NVD keyword search. Family-name and unrelated-product hits were excluded; recheck the dictionary before treating this as a zero-CVE result.

## Application brief

Getscreen.me supplies a portable or installed remote-desktop agent. An operator can register the agent to a cloud account for unattended access or launch a short-lived session. The installer supports branded builds, which can change the binary name and visible branding. [Point B LTD](https://getscreen.me/) publishes the product; [LOLRMM](https://lolrmm.io/tools/getscreen/) provides the RMM research lead.

## Endpoint footprint

**Windows processes and executables**

- `getscreen.exe` — Default Windows agent executable; branding can alter filename. ([first party](https://docs.getscreen.me/user-guides/installation/))

**Windows folders and paths**

- `C:\ProgramData\Getscreen.me` — Observed Windows agent data and logs directory; context only. ([third party](https://sagalabs.dk/blog/getscreen-yet-another-rmm))
- `C:\Program Files\Getscreen.me` — LOLRMM Windows installed-app path; exact release layout can vary. ([third party](https://lolrmm.io/tools/getscreen/))

**macOS evidence**

- `Getscreen.me` — Agent App executable in the vendor command example. ([first party](https://docs.getscreen.me/user-guides/agent-app-settings/))
- `/Applications/Getscreen.me.app/Contents/MacOS/Getscreen.me` — Vendor-documented macOS app executable. ([first party](https://docs.getscreen.me/user-guides/agent-app-settings/))

**Linux evidence**

- `getscreen.me` — Linux agent binary named in vendor installation and registration commands. ([first party](https://docs.getscreen.me/user-guides/installation/))
- `/etc/getscreen.me/config` — Linux configuration context, not a fixed image path. ([first party](https://docs.getscreen.me/change-log/agent/linux/))

## Operating system support

**Windows**, **macOS**, **Linux** are covered by the linked product support evidence. Scope and install layout can differ by release.

## Network telemetry

Cloud deployments connect to Getscreen.me infrastructure over HTTPS and relay protocols; self-hosted editions use customer-selected hosts. The service domain getscreen.me can also be reached by a browser, so pair network activity with getscreen.exe and tenant registration artifacts. SAGA Labs describes session.inf as a local session record in reviewed Windows installs.

**Reviewed hostname leads**

- `getscreen.me` — Product service, relay, or distribution host; pair with endpoint process and approved tenant. ([third party](https://lolrmm.io/tools/getscreen/))

## Signing certificates

LOLRMM reports **POINT B LTD** as the signer of current Getscreen.me 3.5.0+ Windows builds ([source](https://lolrmm.io/tools/getscreen/)). Its code-signing inventory also lists a separate **Kopetra Ltd.**-signed sample among search names; that sample is not treated as the canonical Getscreen.me publisher. No current installed-build certificate chain, serial, SHA-256 fingerprint and expiry were verified for this brief. Validate the installed file's signature before relying on either name.

## Company and iconography

Point B LTD identifies Getscreen.me as a Cyprus-based company founded in 2018. The official company page supplies product branding and iconography; agent builds can be customized for a customer organization.

## Analyst notes

A portable Getscreen.exe launch can leave a different footprint from an installed service. Investigate process ancestry, launch path, registration flags, account/tenant identity, session.inf records, user consent and the remote operator. The vendor documents the macOS Agent App executable path and Linux agent binary; branded packages can change the name or location.

## TPRM intake considerations

Request a list of approved tenant accounts, attended versus unattended use, session consent and recording, MFA/SSO, technician privileges, file transfer and clipboard controls, relay geography, retention, incident notification, and a way to revoke or uninstall branded agents.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T12:59:08Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific malware or security research story published in the six months from 2026-06-07 through 2026-12-07 UTC was verified in this review. This is a research gap, not evidence of no abuse or security issues.

## Credits and sources

- [Vendor agent settings](https://docs.getscreen.me/user-guides/agent-app-settings/) (first party; macOS image path)
- [LOLRMM Getscreen.me record](https://lolrmm.io/tools/getscreen/) (third party; source lead and contributor credit)
- [LOLRMM contributors and project](https://lolrmm.io/about/) (third party)
- [Agent installation guide](https://docs.getscreen.me/user-guides/installation/) (first party)
- [Company page](https://getscreen.me/en/company/) (first party)
- [Independent agent analysis](https://sagalabs.dk/blog/getscreen-yet-another-rmm) (third party)
