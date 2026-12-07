---
title: Aspia Host
slug: aspia-host
vendor: Aspia project (Dmitry Chapyshev)
website: https://aspia.org/
summary: Open-source remote desktop host that accepts direct or router-mediated sessions for desktop control, file
  transfer and administration.
supported_os:
- name: Windows
  scope: Host MSI packages are published for x86 and x64 Windows.
  source: https://aspia.org/docs/host.html
  source_party: first-party
- name: macOS
  scope: Universal macOS Host PKG is published.
  source: https://aspia.org/docs/host.html
  source_party: first-party
- name: Linux
  scope: Host DEB and RPM packages are published for Ubuntu and RHEL-compatible Linux.
  source: https://aspia.org/docs/host.html
  source_party: first-party
indicators:
  binaries:
  - value: aspia_host.exe
    role: Windows Aspia Host executable
    source: https://github.com/dchapyshev/aspia/issues/318
    source_party: third-party
    detect: true
  paths:
  - value: C:\Program Files\Aspia\Host\
    role: Windows Aspia Host program directory
    source: https://github.com/dchapyshev/aspia/issues/318
    source_party: third-party
    detect: true
  - value: C:\ProgramData\aspia\secure\
    role: Windows Host credential/key database, not executable root
    source: https://aspia.org/docs/host.html
    source_party: first-party
    detect: false
  domains: []
  certificates: []
recent_research: []
category: rmm
updated: '2026-12-07'
updated_utc: '2026-12-07T13:07:35Z'
windows_process_path_guard: true
platform_indicators:
  macOS:
    processes:
    - value: aspia_host
      role: Mac Host process documented by vendor command syntax
      source: https://aspia.org/docs/host.html
      source_party: first-party
      detect: true
    paths:
    - value: /Library/Application Support/aspia/secure/
      role: Mac Host secure data directory, not executable root
      source: https://aspia.org/docs/host.html
      source_party: first-party
      detect: false
  Linux:
    processes:
    - value: aspia_host
      role: Linux Host process documented by vendor command syntax
      source: https://aspia.org/docs/host.html
      source_party: first-party
      detect: true
    paths:
    - value: /etc/aspia/secure/
      role: Linux Host secure data directory, not executable root
      source: https://aspia.org/docs/host.html
      source_party: first-party
      detect: false
---

# Aspia Host

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Aspia+remote+desktop). The reviewed NVD search did not return an exact current CPE for the Aspia Host endpoint component. This is a mapping gap, not a verified zero-vulnerability claim; sibling products and server components are excluded.

## Application brief

Aspia Host accepts remote connections from Aspia Clients for desktop management. The [Host manual](https://aspia.org/docs/host.html) documents a default incoming TCP port 8050, optional router enrollment, configurable one-time passwords, user permissions, connection confirmation, file transfer and security logging. This is a host-side remote-control component, so installation and listening behavior matter more than a user merely launching the separate Client.

## Endpoint footprint

The [vendor Host documentation](https://aspia.org/docs/host.html) provides Windows MSI, Mac PKG, and Linux DEB/RPM installation paths and uses `aspia_host` for command-line administration. A [maintainer issue](https://github.com/dchapyshev/aspia/issues/318) shows the Windows `C:\Program Files\Aspia\Host\aspia_host.exe` binary. The platform inventory lists the vendor's secure Host databases under ProgramData, `/etc/aspia` and Mac Application Support; these are sensitive configuration artifacts, not executable locations. The exact Mac/Linux executable installation directory is not established and no path rule is generated for it.

## Network telemetry

Aspia Host listens on TCP 8050 by default for direct connections, according to the [Host manual](https://aspia.org/docs/host.html). A configured Aspia Router uses an operator-chosen address and public key. There is no stable, vendor-global agent destination to generate as a DNS or remote-host indicator. Hunt for the host process, unexpected listening socket and router configuration together, then compare with authorized support infrastructure.

## Signing certificates

The Aspia [release site](https://aspia.org/) and [LOLRMM entry](https://lolrmm.io/tools/aspia/) do not provide a product-scoped signer name or full code-signing certificate. Signing is marked not established. Do not infer a signer from the project author or a GitHub account; verify a specific installed package independently.

## Company and iconography

Aspia is a developer-led open-source project rather than a named corporate publisher. Its [change log](https://aspia.org/changelog-1.x.html) dates the first public release to July 2018, and the [project contact page](https://aspia.org/contacts.html) lists developer Dmitry Chapyshev in Chelyabinsk, Russia. The official site supplies current iconography and release branding; no image asset is republished here.

## Analyst notes

Review the Host security log for connection type, user, source address, client version and failed logons; the [manual](https://aspia.org/docs/host.html) says files roll weekly and older logs are removed after 180 days. Check whether connection confirmation is enabled, whether a one-time password is used and whether the router key/address matches an approved environment. Avoid reading the Host database casually: it contains users and a computer key.

## TPRM intake considerations

**Risk scenario.** A reachable Host with weak account controls or unreviewed router registration can enable remote screen, file and administrative access. The local secure database is a sensitive identity and configuration store.

**Intake evidence to request.**

- Inventory exposed TCP 8050 listeners, router locations and public keys; require network segmentation and documented inbound access paths.
- Show Host user roles, one-time-password policy, connection confirmation behavior and administrative controls for configuration export/import.
- Define security-log collection and retention beyond the local 180-day rotation where necessary, plus alerting for failed connections.
- Document package signing verification, update cadence, incident escalation and revocation of host credentials and router registration at offboarding.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T12:58:20Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence or security-research article published in the past six calendar months was verified at review time. This is a research result, not evidence of no abuse.

## Sources and credits

[LOLRMM](https://lolrmm.io/tools/aspia/) supplied the RMM catalog lead. Product-specific endpoint and business facts are linked in the sections above; first-party and third-party provenance is marked in the structured inventory.
