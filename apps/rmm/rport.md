---
title: RPort
slug: rport
vendor: RealVNC Limited
website: https://rport.io/
summary: Self-hosted or managed remote-access client with tunnels and command automation.
category: rmm
supported_os:
- name: Windows
  scope: RPort Windows client service.
  source: https://docs.rport.io/get-started/quick-start/
  source_party: first-party
- name: macOS
  scope: Vendor macOS client with launchd service.
  source: https://docs.rport.io/get-started/install-and-run-rport-client/
  source_party: first-party
- name: Linux
  scope: Vendor Linux client with systemd service.
  source: https://docs.rport.io/get-started/quick-start/
  source_party: first-party
indicators:
  binaries:
  - value: rport.exe
    role: Windows RPort client
    source: https://lolrmm.io/tools/rport/
    source_party: third-party
  paths:
  - value: C:\Program Files\rport\
    role: Recommended Windows client and config directory
    source: https://docs.rport.io/get-started/quick-start/
    source_party: first-party
  domains:
  - value: rport.io
    role: Vendor site; not the configured customer server
    source: https://lolrmm.io/tools/rport/
    source_party: third-party
    detect: false
  certificates: []
recent_research: []
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=RPort
  scope_note: An exact product CPE was not established in this review; NVD CPE API requests were rate-limited. This
    does not establish zero vulnerabilities.
cve_snapshot:
  checked_utc: '2026-12-07T13:44:31Z'
  window_start_utc: '2026-06-07'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
updated: '2026-12-07'
updated_utc: '2026-12-07T13:44:31Z'
platform_indicators:
  macOS:
    processes:
    - value: rport
      role: macOS client executable
      source: https://docs.rport.io/get-started/install-and-run-rport-client/
      source_party: first-party
    paths:
    - value: /usr/local/bin/rport
      role: Vendor macOS client binary path
      source: https://docs.rport.io/get-started/install-and-run-rport-client/
      source_party: first-party
    - value: /etc/rport/rport.conf
      role: Vendor macOS client configuration
      source: https://docs.rport.io/get-started/install-and-run-rport-client/
      source_party: first-party
    - value: /Library/LaunchDaemons/rport.plist
      role: Vendor launchd service definition
      source: https://docs.rport.io/get-started/install-and-run-rport-client/
      source_party: first-party
  Linux:
    processes:
    - value: rport
      role: Linux client executable
      source: https://docs.rport.io/get-started/quick-start/
      source_party: first-party
    paths:
    - value: /usr/local/bin/rport
      role: Vendor Linux client binary path
      source: https://docs.rport.io/get-started/quick-start/
      source_party: first-party
    - value: /etc/rport/rport.conf
      role: Vendor Linux client configuration
      source: https://docs.rport.io/get-started/quick-start/
      source_party: first-party
---

# RPort

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=RPort). An exact product CPE was not established in this review; NVD CPE API requests were rate-limited. This does not establish zero vulnerabilities.

## Application brief

RPort uses a small persistent client to connect to a configured RPort server, then exposes approved tunnels, remote shells and administrative commands. The server may be self-hosted, so deployment-specific configuration is more useful than the vendor website for network detection.

## Endpoint footprint

Vendor documentation places Windows files under `C:\Program Files\rport`, Linux `rport` under `/usr/local/bin` with `/etc/rport/rport.conf`, and macOS `rport` under `/usr/local/bin` with a launchd plist. The server-side `rportd` binary is a different role and is not an endpoint-client indicator.

## Operating system support

- **Windows:** RPort Windows client service. ([source](https://docs.rport.io/get-started/quick-start/), First party).
- **macOS:** Vendor macOS client with launchd service. ([source](https://docs.rport.io/get-started/install-and-run-rport-client/), First party).
- **Linux:** Vendor Linux client with systemd service. ([source](https://docs.rport.io/get-started/quick-start/), First party).

## Network telemetry

The client reads its server FQDN/IP and port from `rport.conf`; there is no universal destination. Compare process-bound connections to the organization’s approved RPort server and check for tunnels/remote command use.

## Signing certificates

LOLRMM observed a Windows `rport.exe` sample signed by RealVNC Ltd. The sample certificate has aged; verify the current installed signature rather than pinning its thumbprint.

## Company and iconography

RealVNC says its founders established the company in Cambridge, United Kingdom, in 2002. RPort is branded as a RealVNC product in its knowledge base, with the RPort wordmark separate from the RealVNC Connect icon.

## Analyst notes

Review `rport.conf` for the configured server, authentication, tunnel mapping and remote-command allow rules. `rport.io` browsing does not prove client enrollment; a persistent `rport` service and expected server connection are the useful pair.

## TPRM intake considerations

Ask whether RPort is self-hosted or vendor-hosted, who controls server keys and client auth, command allow/deny rules, tunnel exposure, credential rotation, audit retention, software signing, server patching, backup/recovery and offboarding. Evaluate both client and server trust boundaries.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T13:44:31Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat intelligence or security research article published in the past six months was verified during this review. This is a research gap, not a claim of no abuse.

## Sources and credits

- [Product or indicator evidence](https://rport.io/) (First party)
- [Product or indicator evidence](https://kb.rport.io/) (First party)
- [Product or indicator evidence](https://www.realvnc.com/en/the-realvnc-story/) (First party)
- [Product or indicator evidence](https://kb.rport.io/need-help/troubleshoot-common-problems/client-is-not-connecting) (First party)
- [Product or indicator evidence](https://docs.rport.io/get-started/quick-start/) (First party)
- [Product or indicator evidence](https://docs.rport.io/get-started/install-and-run-rport-client/) (First party)
- [Product or indicator evidence](https://lolrmm.io/tools/rport/) (Third party)
- [LOLRMM RPort record](https://lolrmm.io/tools/rport/) (Third party; source lead and any attributed indicators)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (Third party)
