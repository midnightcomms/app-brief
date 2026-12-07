---
title: RemoteCall
slug: remotecall
vendor: RSUPPORT Co., Ltd.
website: https://www.remotecall.com/en/
summary: Attended remote support for PC, mobile and visual troubleshooting sessions.
category: rmm
supported_os:
- name: Windows
  scope: Technician Agent plus customer PC support executable.
  source: https://www.remotecall.com/en/products/requirements/
  source_party: first-party
- name: macOS
  scope: Customer and technician remote support; Mac package names not verified.
  source: https://www.remotecall.com/en/products/requirements/
  source_party: first-party
- name: Linux
  scope: Vendor lists limited Linux customer application/browser support; no current runtime name verified.
  source: https://www.remotecall.com/en/products/requirements/
  source_party: first-party
indicators:
  binaries:
  - value: rcengmgru.exe
    role: Windows session engine allowed by vendor firewall guide
    source: https://help.remotecall.com/hc/en-us/articles/360005189533-Connection-Stops-On-Step-6-6-How-Can-I-Fix-This
    source_party: first-party
  - value: rcuimgru.exe
    role: Windows session UI manager
    source: https://help.remotecall.com/hc/en-us/articles/360005189533-Connection-Stops-On-Step-6-6-How-Can-I-Fix-This
    source_party: first-party
  - value: rcsemgru.exe
    role: Windows session manager
    source: https://help.remotecall.com/hc/en-us/articles/360005189533-Connection-Stops-On-Step-6-6-How-Can-I-Fix-This
    source_party: first-party
  - value: rstextchatu.exe
    role: Windows text-chat component
    source: https://help.remotecall.com/hc/en-us/articles/360005189533-Connection-Stops-On-Step-6-6-How-Can-I-Fix-This
    source_party: first-party
  - value: rcstartsupport.exe
    role: Technician Agent installer documented by vendor
    source: https://files.rsupport.com/en/remotecall/documents/user-guides/RemoteCall-Agent-Quick-Guide-en.pdf
    source_party: first-party
    detect: false
  paths: []
  domains:
  - value: rtc1.remotecall.io
    role: Vendor-documented session TURN host; session presence, not installation
    source: https://help.remotecall.com/hc/en-us/articles/360005128814--RemoteCall-Server-List-For-Firewall
    source_party: first-party
  - value: remotecall.io
    role: Authentication/web domain shared with browser support
    source: https://help.remotecall.com/hc/en-us/articles/360005128814--RemoteCall-Server-List-For-Firewall
    source_party: first-party
    detect: false
  - value: 113366.io
    role: Customer web entry and session family
    source: https://help.remotecall.com/hc/en-us/articles/360005128814--RemoteCall-Server-List-For-Firewall
    source_party: first-party
    detect: false
  certificates: []
recent_research: []
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=RemoteCall
  scope_note: An exact product CPE was not established in this review; NVD CPE API requests were rate-limited. This
    does not establish zero vulnerabilities.
cve_snapshot:
  checked_utc: '2026-12-07T13:47:34Z'
  window_start_utc: '2026-06-07'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
updated: '2026-12-07'
updated_utc: '2026-12-07T13:47:34Z'
platform_indicators:
  macOS:
    processes: []
    paths: []
  Linux:
    processes: []
    paths: []
---

# RemoteCall

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=RemoteCall). An exact product CPE was not established in this review; NVD CPE API requests were rate-limited. This does not establish zero vulnerabilities.

## Application brief

RemoteCall provides help-desk attended support through a technician Agent or browser, with a downloaded customer PC component. It includes screen control, chat and mobile/visual support workflows. Vendor requirements distinguish dedicated desktop applications from browser-based support and give older, narrow Linux customer support ranges.

## Endpoint footprint

The vendor troubleshooting guide lists `rcengmgru.exe`, `rcuimgru.exe`, `rcsemgru.exe` and `rstextchatu.exe` as Windows firewall allowlist images. Its Agent quick guide names `rcstartsupport.exe` as an installer, not a resident agent. No current Mac or Linux executable/path was verified; the Linux version matrix should not be generalized to every distribution.

## Operating system support

- **Windows:** Technician Agent plus customer PC support executable. ([source](https://www.remotecall.com/en/products/requirements/), First party).
- **macOS:** Customer and technician remote support; Mac package names not verified. ([source](https://www.remotecall.com/en/products/requirements/), First party).
- **Linux:** Vendor lists limited Linux customer application/browser support; no current runtime name verified. ([source](https://www.remotecall.com/en/products/requirements/), First party).

## Network telemetry

The official firewall list identifies `rtc1.remotecall.io` as a TURN host; traffic shows a possible session, not necessarily a persistent install. `remotecall.io` and `113366.io` include browser authentication/customer entry, so use them only as context.

## Signing certificates

A current Windows or Mac code-signing subject was not verified. Inspect actual technician and customer components separately because the two roles can ship different packages.

## Company and iconography

RSUPPORT was established in South Korea in 2001 and markets RemoteCall alongside RemoteView. Official guides show the RemoteCall orange R mark; its icon should not be confused with the blue RV RemoteView icon.

## Analyst notes

Correlate a session engine process with an active support ticket, customer acceptance, source technician and TURN connection. A browser-only support session may leave no durable endpoint agent; do not infer persistent deployment from a DNS event.

## TPRM intake considerations

Ask for consent prompts, one-time code expiry, technician MFA and supervision, file transfer and recording controls, regional relay selection, mobile/visual data handling, session log export, installer signing and customer executable cleanup.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T13:47:34Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat intelligence or security research article published in the past six months was verified during this review. This is a research gap, not a claim of no abuse.

## Sources and credits

- [Product or indicator evidence](https://www.remotecall.com/en/) (First party)
- [Product or indicator evidence](https://www.rsupport.com/en-us/company/history/) (First party)
- [Product or indicator evidence](https://files.rsupport.com/en/remotecall/documents/user-guides/RemoteCall-Agent-Quick-Guide-en.pdf) (First party)
- [Product or indicator evidence](https://www.remotecall.com/en/products/requirements/) (First party)
- [Product or indicator evidence](https://help.remotecall.com/hc/en-us/articles/360005189533-Connection-Stops-On-Step-6-6-How-Can-I-Fix-This) (First party)
- [Product or indicator evidence](https://help.remotecall.com/hc/en-us/articles/360005128814--RemoteCall-Server-List-For-Firewall) (First party)
- [LOLRMM RemoteCall record](https://lolrmm.io/tools/remotecall/) (Third party; source lead and any attributed indicators)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (Third party)
