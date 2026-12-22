---
title: osquery
slug: osquery
category: endpoint-security
summary: Open-source endpoint instrumentation daemon and SQL shell for host-state and security telemetry.
vendor: osquery Foundation
website: https://osquery.io/
supported_os:
- name: Windows
  scope: Current project Windows package; service installation is optional.
  source: https://osquery.readthedocs.io/en/stable/installation/install-windows/
  source_party: first-party
- name: macOS
  scope: Current 5.x app-bundle package; daemon startup requires configuration.
  source: https://osquery.readthedocs.io/en/latest/installation/install-macos/
  source_party: first-party
- name: Linux
  scope: Current project packages across supported distributions.
  source: https://osquery.readthedocs.io/en/stable/installation/install-linux/
  source_party: first-party
indicators:
  binaries:
  - value: osqueryd.exe
    role: Windows daemon executable; may run as the osqueryd service
    source: https://osquery.readthedocs.io/en/stable/installation/install-windows/
    source_party: first-party
  paths:
  - value: C:\Program Files\osquery\osqueryd\
    role: Current Windows daemon program directory
    source: https://osquery.readthedocs.io/en/stable/installation/install-windows/
    source_party: first-party
  domains: []
  certificates: []
windows_process_path_guard: true
platform_indicators:
  macOS:
    processes:
    - value: osqueryd
      role: osquery 5.x macOS daemon image
      source: https://osquery.readthedocs.io/en/latest/installation/install-macos/
      source_party: first-party
    paths:
    - value: /opt/osquery/lib/osquery.app/Contents/MacOS/osqueryd
      role: Current 5.x macOS daemon binary
      source: https://osquery.readthedocs.io/en/latest/installation/install-macos/
      source_party: first-party
    - value: /usr/local/bin/osqueryi
      role: Interactive-shell symlink; context only
      source: https://osquery.readthedocs.io/en/latest/installation/install-macos/
      source_party: first-party
      detect: false
  Linux:
    processes:
    - value: osqueryd
      role: Linux daemon image
      source: https://osquery.readthedocs.io/en/stable/installation/install-linux/
      source_party: first-party
    paths:
    - value: /opt/osquery/bin/osqueryd
      role: Current Linux package daemon image
      source: https://osquery.readthedocs.io/en/stable/installation/install-linux/
      source_party: first-party
    - value: /etc/osquery/
      role: Linux configuration directory; context only
      source: https://osquery.readthedocs.io/en/stable/installation/install-linux/
      source_party: first-party
      detect: false
recent_research:
- title: Heap buffer overflow via authenticode table (Windows)
  url: https://github.com/osquery/osquery/security/advisories/GHSA-hr28-jvpx-68cx
  published_utc: '2026-07-01'
  scope_note: Windows osquery before 5.23.1 can mishandle crafted Authenticode data when that table is queried.
- title: Heap buffer overflow via processes table (Windows)
  url: https://github.com/osquery/osquery/security/advisories/GHSA-4r78-6hg6-33gg
  published_utc: '2026-07-01'
  scope_note: Windows osquery before 5.23.1 can mishandle a crafted process when the processes table is queried.
updated: '2026-12-22'
updated_utc: '2026-12-22T22:31:03Z'
---

# osquery

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:linuxfoundation:osquery:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=osquery). The Linux Foundation osquery CPE identifies the open-source osquery product. NVD records for Fleet, Kolide, and other osquery-based managers are separate products; recently published osquery CVEs may await CPE enrichment.

## Application brief

[osquery](https://osquery.io/) exposes host state as SQL tables for inventory, auditing, and security investigation. The daemon `osqueryd` executes scheduled queries and writes results to local or configured remote loggers; `osqueryi` is an interactive shell. It is an open-source instrumentation framework, not a management server or the distinct Fleet Orbit/fleetd agent.

## Endpoint footprint

The [current Windows install guide](https://osquery.readthedocs.io/en/stable/installation/install-windows/) places `osqueryd.exe` in `C:\Program Files\osquery\osqueryd\` and describes optional `osqueryd` service installation. Older 2.x guides use `C:\ProgramData\osquery`, which is not used as a current detection. The [macOS 5.x guide](https://osquery.readthedocs.io/en/latest/installation/install-macos/) identifies `/opt/osquery/lib/osquery.app/Contents/MacOS/osqueryd` and explicitly says the package does not install an active LaunchDaemon by default. The [Linux package guide](https://osquery.readthedocs.io/en/stable/installation/install-linux/) identifies `/opt/osquery/bin/osqueryd`, `/etc/osquery/`, and the `osqueryd.service` unit. Seeing a package file does not prove the daemon is running.

## Network telemetry

No default osquery cloud endpoint exists. The [configuration documentation](https://osquery.readthedocs.io/en/stable/deployment/configuration/) describes local configuration and logger plugins; an organization may configure TLS to its own fleet server or another osquery manager. Verify the daemon's flag file, TLS hostname, enrollment secrets, and logger plugin before attributing process network events.

## Signing certificates

An [independent inspection of official 5.24.1 Windows binaries](https://malwaretips.com/blogs/osqueryd-exe/) reports the signer `OSQUERY a Series of LF Projects, LLC`. The [project changelog](https://github.com/osquery/osquery/blob/master/CHANGELOG.md) records a move to an osquery-specific Windows signing key in 5.14. The exact signer wording and certificate chain must be checked against the installed version; no complete certificate fingerprint was established. The [macOS process-auditing documentation](https://osquery.readthedocs.io/en/latest/deployment/process-auditing/) shows Apple Team ID `3522FA9PXF` for a signed osquery binary, but that is not a current certificate fingerprint.

## Company and iconography

The [Linux Foundation's 2019 announcement](https://www.linuxfoundation.org/press/press-release/the-linux-foundation-announces-intent-to-form-new-foundation-to-support-osquery-community) says Facebook developed osquery in 2014 and announced a neutral foundation to sustain the project in 2019. The project is governed as open source rather than sold by one conventional software vendor. Use the [official project site](https://osquery.io/) for its current logo; deployed daemons often have no user-facing icon. Contracting entity depends on any separate management service purchased.

## Analyst notes

Separate standalone osquery from Fleet Orbit, Kolide Launcher, Elastic osquery integrations, and other packaged deployments. Confirm the actual binary path, package origin, service state, query packs, logger, and remote server before deciding who manages a host.

## TPRM intake considerations

**Potential risk.** Scheduled SQL can expose sensitive host configuration, process data, and user activity to the chosen logger. Unsafe queries or extensions can consume resources or expand collection scope.

**Questions and evidence to request.** Identify the management product, service operator, query-pack approval, TLS enrollment and secret handling, log destination and retention, role access, extension policy, update method, signed-package verification, and offboarding. A standalone open-source package and a hosted commercial manager require separate vendor intake decisions.

## CVEs published in the past six months

**Verified NVD product mentions: at least 3.** These CVEs were published from 2026-06-22 through 2026-12-22 UTC and mention this product explicitly; checked 2026-12-22T22:30:57Z. Product mentions were reviewed alongside the mapped CPE family, so this is a minimum observed list, not an exhaustive product CVE count. Check the affected edition, OS, and version for each row.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-54001](https://nvd.nist.gov/vuln/detail/CVE-2026-54001) | 2026-07-10 | Windows Authenticode table can heap-overflow on crafted binary metadata when queried, potentially escalating a local user to SYSTEM; fixed in 5.23.1. | 7.0 (v4.0, High) |
| [CVE-2026-54000](https://nvd.nist.gov/vuln/detail/CVE-2026-54000) | 2026-07-10 | Windows processes table can heap-overflow when it queries a crafted process, potentially escalating a local user to SYSTEM; fixed in 5.23.1. | 7.0 (v4.0, High) |
| [CVE-2026-46388](https://nvd.nist.gov/vuln/detail/CVE-2026-46388) | 2026-07-10 | osquery before 5.23.1 creates in-progress file-carve directories without private permissions; a local unprivileged user can read carved content and may access sensitive files when controlling the carve target. | 4.4 (v3.1, MEDIUM) |

## Threat intelligence and security research

Reviewed research published in the past six calendar months as of 2026-12-10:

- [Heap buffer overflow via authenticode table (Windows)](https://github.com/osquery/osquery/security/advisories/GHSA-hr28-jvpx-68cx) — 2026-07-01 UTC. Windows osquery before 5.23.1 can mishandle crafted Authenticode data when that table is queried.
- [Heap buffer overflow via processes table (Windows)](https://github.com/osquery/osquery/security/advisories/GHSA-4r78-6hg6-33gg) — 2026-07-01 UTC. Windows osquery before 5.23.1 can mishandle a crafted process when the processes table is queried.
