---
title: Apache Guacamole
slug: apache-guacamole
vendor: Apache Software Foundation
website: https://guacamole.apache.org/
summary: Self-hosted browser-based remote desktop gateway with Linux guacd server daemon.
category: rmm
supported_os:
- name: Linux
  scope: Native guacd proxy daemon and servlet web application server; Docker deployment also supported.
  source: https://guacamole.apache.org/doc/gug/installing-guacamole
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
recent_research: []
cpe:
  status: matched
  identifiers:
  - cpe:2.3:a:apache:guacamole:*:*:*:*:*:*:*:*
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Apache%20Guacamole
  scope_note: The CPE represents the Guacamole software family, including server/web components; it does
    not imply a target desktop runs a Guacamole agent.
cve_snapshot:
  checked_utc: '2026-12-07T17:00:34Z'
  window_start_utc: '2026-06-07'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
  count_status: unknown
  count_note: The NVD API rate limit prevented a complete six-month CVE query for this mapped family.
updated: '2026-12-15'
updated_utc: '2026-12-15T20:19:36Z'
platform_indicators:
  Linux:
    processes:
    - value: guacd
      role: Native Guacamole protocol proxy daemon, not a desktop endpoint agent.
      source: https://guacamole.apache.org/doc/gug/guacamole-architecture.html
      source_party: first-party
    paths:
    - value: /etc/guacamole/
      role: Default configuration directory; GUACAMOLE_HOME can override it.
      source: https://guacamole.apache.org/doc/gug/configuring-guacamole.html
      source_party: first-party
      detect: false
    - value: /etc/guacamole/guacd.conf
      role: Default daemon configuration file.
      source: https://guacamole.apache.org/doc/gug/configuring-guacamole.html
      source_party: first-party
      detect: false
---

# Apache Guacamole

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:apache:guacamole:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Apache%20Guacamole). The CPE represents the Guacamole software family, including server/web components; it does not imply a target desktop runs a Guacamole agent.

## Application brief

Apache Guacamole is a clientless remote desktop gateway. Its browser application runs in a servlet container and sends Guacamole protocol traffic to the `guacd` proxy, which connects onward to RDP, VNC, SSH and other configured targets. The managed desktops do not need a Guacamole-specific agent; this card covers the Linux gateway server process.

## Endpoint footprint

A native Linux installation starts the `guacd` background daemon and deploys a Guacamole web application to Tomcat or another servlet container. The default configuration home is `/etc/guacamole/`, with `guacd.conf` there, but environment and container settings can override it. No Guacamole process or folder is asserted on Windows/macOS target endpoints; users connect through a browser.

## Operating system support

- **Linux:** Native guacd proxy daemon and servlet web application server; Docker deployment also supported. ([first-party](https://guacamole.apache.org/doc/gug/installing-guacamole)).

## Network telemetry

By default the web application connects to `guacd` at localhost TCP 4822, while `guacd` connects to configured RDP, VNC or SSH targets. Public browser exposure depends on the administrator’s reverse proxy and domain. The vendor project domain is documentation and distribution context only, not a universal runtime destination.

## Signing certificates

Linux package or container signing depends on the chosen distribution channel. No Windows Authenticode certificate applies to the native `guacd` server process; verify Apache release provenance, package signatures and container digests as appropriate.

## Company and iconography

The Apache Software Foundation is a U.S. nonprofit incorporated in 1999. Guacamole is an Apache open-source project with its own branding, not a standalone incorporated vendor. The product uses an Apache Guacamole wordmark and green/black iconography in project materials.

## Analyst notes

A `guacd` process indicates a possible gateway, not an agent on each remote target. Verify the web application, extension inventory, authentication configuration, protocol target list and access logs. Tomcat alone is too generic to attribute to Guacamole.

## TPRM intake considerations

For self-hosted use, assess ownership of the gateway, internet exposure, reverse-proxy TLS, MFA/SSO, authentication extensions, credential storage, least-privilege access to targets, file transfer and clipboard controls, session recording, logging, patch cadence, backup and incident response. Any managed service provider hosting Guacamole needs its own vendor review.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-15 through 2026-12-15 UTC and associated with the mapped CPE family; checked 2026-12-15T20:09:59Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

The [Apache Guacamole security reports](https://guacamole.apache.org/security/) page lists historical product advisories. No new product-specific advisory or malware-research story published in the six-month window was verified in this pass.

## Sources and credits

- [Apache Guacamole installation modes](https://guacamole.apache.org/doc/gug/installing-guacamole) (first-party)
- [Guacamole architecture and guacd](https://guacamole.apache.org/doc/gug/guacamole-architecture.html) (first-party)
- [Guacamole configuration paths and port](https://guacamole.apache.org/doc/gug/configuring-guacamole.html) (first-party)
- [Apache Guacamole security reports](https://guacamole.apache.org/security/) (first-party)
- [ASF incorporation history](https://www.apache.org/history/) (first-party)
