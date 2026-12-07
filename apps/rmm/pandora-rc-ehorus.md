---
title: Pandora RC (eHorus)
slug: pandora-rc-ehorus
vendor: Pandora FMS S.L.U.
website: https://pandorafms.com/en/remote-control/
summary: Cross-platform attended and unattended remote support agent, formerly eHorus.
category: rmm
updated: '2026-12-07'
updated_utc: '2026-12-07T17:07:28Z'
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Pandora%20RC%20%28eHorus%29
  scope_note: An exact product CPE mapping was not established during this review. The NVD API was inaccessible
    from this environment; this is not a claim that no product CVEs exist.
cve_snapshot:
  cves: []
  checked_utc: '2026-12-07T17:07:28Z'
  window_start_utc: '2026-06-07'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
supported_os:
- name: Windows
  scope: Installed Pandora RC Agent service and optional standalone attended client.
  source: https://pandorafms.com/manual/%21current/en/documentation/09_pandora_rc/02_pandora_rc_installation
  source_party: first-party
- name: macOS
  scope: Installed Pandora RC agent with Accessibility and Screen Recording permissions.
  source: https://pandorafms.com/manual/%21current/en/documentation/09_pandora_rc/02_pandora_rc_installation
  source_party: first-party
- name: Linux
  scope: Installed Pandora RC systemd agent service on documented RHEL/Rocky and Debian editions.
  source: https://pandorafms.com/manual/%21current/en/documentation/09_pandora_rc/02_pandora_rc_installation
  source_party: first-party
recent_research:
- title: 'OctLurk and SilkLurk: newly identified tailored backdoors in cyber-espionage campaign in Central Asia'
  url: https://securelist.com/octlurk-silklurk-backdoors-central-asia/120840/
  published_utc: '2026-07-30'
  scope_note: Kaspersky GReAT reports attackers installing Pandora RC agents as a secondary access method through
    a SYSTEM scheduled task; this is abuse of a legitimate product, not a product vulnerability.
indicators:
  binaries:
  - value: ehorus_agent.exe
    role: Historical eHorus Windows agent image reported by LOLRMM; current 2.01 image basename is unverified.
    source: https://lolrmm.io/tools/pandora-rc-ehorus/
    source_party: third-party
    detect: false
  - value: ehorus standalone.exe
    role: Historical attended Windows standalone client, separate from installed agent.
    source: https://lolrmm.io/tools/pandora-rc-ehorus/
    source_party: third-party
    detect: false
  paths:
  - value: C:\Program Files\pandorarc_agent\
    role: 'Version 2.01 Windows agent configuration directory when ProgramFiles expands to the default C: path;
      install folder is customizable.'
    source: https://pandorafms.com/manual/%21current/en/documentation/09_pandora_rc/03_pandora_rc_setup
    source_party: first-party
  - value: C:\Program Files\ehorus_agent\
    role: Historical pre-2.01 Windows configuration directory; retained for legacy inventory only.
    source: https://pandorafms.com/manual/%21782/en/documentation/09_pandora_rc/02_pandora_rc_installation
    source_party: first-party
    detect: false
  domains:
  - value: portal.ehorus.com
    role: Historical hosted portal reported by LOLRMM; customer-hosted deployments can differ.
    source: https://lolrmm.io/tools/pandora-rc-ehorus/
    source_party: third-party
    detect: false
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: pandorarc_agent
      role: Version 2.01 macOS agent executable named by the vendor installation guide.
      source: https://pandorafms.com/manual/%21current/en/documentation/09_pandora_rc/02_pandora_rc_installation
      source_party: first-party
    paths:
    - value: /usr/local/pandorarc_agent/pandorarc_agent
      role: Version 2.01 default macOS executable path; installer permits a different folder.
      source: https://pandorafms.com/manual/%21current/en/documentation/09_pandora_rc/02_pandora_rc_installation
      source_party: first-party
    - value: /usr/local/ehorus_agent/ehorus_agent
      role: Historical pre-2.01 macOS executable path; context only.
      source: https://pandorafms.com/manual/%21782/en/documentation/09_pandora_rc/02_pandora_rc_installation
      source_party: first-party
      detect: false
  Linux:
    processes:
    - value: pandorarc_agent_daemon
      role: Version 2.01 systemd service name; underlying process image basename was not verified.
      source: https://pandorafms.com/manual/%21current/en/documentation/09_pandora_rc/02_pandora_rc_installation
      source_party: first-party
      detect: false
    paths:
    - value: /etc/pandorarc/pandorarc_agent.conf
      role: Version 2.01 Linux agent configuration file; presence should be corroborated with systemd enrollment.
      source: https://pandorafms.com/manual/%21current/en/documentation/09_pandora_rc/03_pandora_rc_setup
      source_party: first-party
    - value: /etc/ehorus/ehorus_agent.conf
      role: Historical pre-2.01 Linux configuration file; context only.
      source: https://pandorafms.com/manual/%21803/en/documentation/09_pandora_rc/03_pandora_rc_setup
      source_party: first-party
      detect: false
---

# Pandora RC (eHorus)

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Pandora%20RC%20%28eHorus%29). An exact product CPE mapping was not established during this review. The NVD API was inaccessible from this environment; this is not a claim that no product CVEs exist.

## Application brief

Pandora RC, formerly eHorus, registers Windows, macOS and Linux hosts with a remote-support service for browser-mediated desktop control, terminal access and file transfer. The installed agent can provide persistent unattended access; the separate standalone client supports attended sessions. Version 2.01 changed endpoint paths in September 2026, so legacy eHorus indicators must be version-gated.

## Endpoint footprint

Current vendor documentation places the Windows 2.01 configuration under `%ProgramFiles%\pandorarc_agent\` and names the Windows service Pandora RC Agent, but does not establish its executable basename. The macOS 2.01 package `pandorarc_agent.pkg` installs `/usr/local/pandorarc_agent/pandorarc_agent` by default and requires Accessibility and Screen Recording grants; Full Disk Access is optional for file transfer. Linux 2.01 uses `/etc/pandorarc/pandorarc_agent.conf` and the `pandorarc_agent_daemon` systemd service, although that service name does not prove the process basename. Older `ehorus_agent` names remain inventory context only. Windows and Mac install paths are customizable.

## Operating system support

- **Windows:** Installed Pandora RC Agent service and optional standalone attended client. ([source](https://pandorafms.com/manual/%21current/en/documentation/09_pandora_rc/02_pandora_rc_installation), first party).
- **macOS:** Installed Pandora RC agent with Accessibility and Screen Recording permissions. ([source](https://pandorafms.com/manual/%21current/en/documentation/09_pandora_rc/02_pandora_rc_installation), first party).
- **Linux:** Installed Pandora RC systemd agent service on documented RHEL/Rocky and Debian editions. ([source](https://pandorafms.com/manual/%21current/en/documentation/09_pandora_rc/02_pandora_rc_installation), first party).

## Network telemetry

The current vendor setup guide describes an agent connection to the configured Pandora RC server on TCP port 18080, optionally via an HTTP proxy using CONNECT. Optional direct local mode listens on a configurable address and defaults to port 41118, while still contacting the Pandora RC server to validate access. The historical `portal.ehorus.com` lead is not a universal destination. Correlate the approved tenant or self-hosted server with process, DNS, TLS, destination port and session records.

## Signing certificates

The vendor says the current Windows installer is not digitally signed. This is installer-scoped evidence; the installed agent executable signer and certificate chain were not verified. Record the installed file hash and signature state rather than assuming a Pandora FMS signer.

## Company and iconography

Pandora FMS is a Spanish software company whose history dates its formal founding to 2005. Product branding now uses Pandora RC, but pre-2.01 builds retain eHorus file and folder names; icon and tray visibility can also depend on configuration. Confirm the exact build before using visual branding as a presence signal.

## Analyst notes

Kaspersky GReAT reported attackers installing Pandora RC agents through a SYSTEM scheduled task during an espionage campaign disclosed in July 2026. An agent hit does not establish maliciousness; compare enrollment owner, task creation, installation source, approved tenant, service account, macOS permissions and session logs. Treat legacy eHorus artifacts as version-specific and verify current Windows process identity locally.

## TPRM intake considerations

Confirm hosted versus self-hosted topology, country of data storage, administrator roles, MFA/SSO, unattended-access approval, session logs/recording, file transfer and remote command controls. Request an inventory of controller endpoints and current agent binaries. The current Windows installer is documented as unsigned, so obtain independent package hashes and a trusted distribution/update process; review how local mode on port 41118 is secured.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T17:07:28Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [OctLurk and SilkLurk: newly identified tailored backdoors in cyber-espionage campaign in Central Asia](https://securelist.com/octlurk-silklurk-backdoors-central-asia/120840/) (2026-07-30 UTC). Kaspersky GReAT reports attackers installing Pandora RC agents as a secondary access method through a SYSTEM scheduled task; this is abuse of a legitimate product, not a product vulnerability.

## Sources and credits

- [Product or indicator evidence](https://lolrmm.io/tools/pandora-rc-ehorus/) (third party)
- [Product or indicator evidence](https://pandorafms.com/en/pandora-fms-history/) (first party)
- [Product or indicator evidence](https://pandorafms.com/en/remote-control/) (first party)
- [Product or indicator evidence](https://pandorafms.com/en/terms-of-use/) (first party)
- [Product or indicator evidence](https://pandorafms.com/manual/%21782/en/documentation/09_pandora_rc/02_pandora_rc_installation) (first party)
- [Product or indicator evidence](https://pandorafms.com/manual/%21803/en/documentation/09_pandora_rc/03_pandora_rc_setup) (first party)
- [Product or indicator evidence](https://pandorafms.com/manual/%21current/en/documentation/09_pandora_rc/02_pandora_rc_installation) (first party)
- [Product or indicator evidence](https://pandorafms.com/manual/%21current/en/documentation/09_pandora_rc/03_pandora_rc_setup) (first party)
- [Product or indicator evidence](https://securelist.com/octlurk-silklurk-backdoors-central-asia/120840/) (third party)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (Third party)
