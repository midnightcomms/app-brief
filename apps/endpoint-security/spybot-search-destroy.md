---
title: Spybot Search & Destroy
slug: spybot-search-destroy
category: endpoint-security
summary: Windows anti-spyware and immunization application with edition-dependent antivirus and live protection.
vendor: Safer-Networking Ltd.
website: https://www.safer-networking.org/products/spybot-free-edition/
updated: '2026-12-10'
updated_utc: '2026-12-10T16:25:09Z'
supported_os:
- name: Windows
  scope: Spybot 2.9 Free and paid +Antivirus editions; no supported Mac or Linux app verified.
  source: https://www.safer-networking.org/products/spybot-free-edition/
  source_party: first-party
indicators:
  binaries:
  - value: SDScan.exe
    role: Spybot 2.9 scanning executable corroborated by September 2026 user report.
    source: https://forums.spybot.info/threads/spybot-2-9-85-5-all-0-entries-are-immunized-firefox-immunization-problem.78304/
    source_party: third-party
    detect: true
  - value: SDTray.exe
    role: Tray executable in 2.9.85.5 installed package; version same as current Free release.
    source: https://www.advanceduninstaller.com/Spybot---Search-Destroy-acdca719ddb2fcc4b2b405fbaec136b2-application.htm
    source_party: third-party
    detect: true
  paths:
  - value: C:\Program Files (x86)\Spybot - Search & Destroy 2\
    role: Spybot 2.x package root in installed-file inventory.
    source: https://www.advanceduninstaller.com/Spybot---Search-Destroy-acdca719ddb2fcc4b2b405fbaec136b2-application.htm
    source_party: third-party
    detect: true
  domains: []
  certificates: []
windows_process_path_guard: true
recent_research:
- title: Spybot 2.9.85.5 Firefox immunization field report
  url: https://forums.spybot.info/threads/spybot-2-9-85-5-all-0-entries-are-immunized-firefox-immunization-problem.78304/
  published_utc: '2026-09-01'
  scope_note: User report confirms contemporary SDScan.exe version; it is a troubleshooting account, not a security
    advisory.
---

# Spybot Search & Destroy

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Spybot%20Search%20Destroy). Historical Spybot identifiers are not assumed to map all Free, Professional and +Antivirus features in current 2.9 builds.


## Application brief

[Spybot Search & Destroy 2.9](https://www.safer-networking.org/products/spybot-free-edition/) provides Windows anti-spyware scans and browser/hosts immunization. The vendor’s edition matrix includes antivirus, live protection and automatic update features only for eligible paid editions. Free, Professional and +Antivirus are one product family for presence classification; the local process does not identify which entitlement is active.

## Endpoint footprint

A [2.9.85.5 package inventory](https://www.advanceduninstaller.com/Spybot---Search-Destroy-acdca719ddb2fcc4b2b405fbaec136b2-application.htm) lists SDScan.exe, SDTray.exe and related utilities under C:\Program Files (x86)\Spybot - Search & Destroy 2\. A [September 2026 user report](https://forums.spybot.info/threads/spybot-2-9-85-5-all-0-entries-are-immunized-firefox-immunization-problem.78304/) independently names SDScan.exe 2.9.85.200 on Windows 11. SDScan is a run-on-demand scanner and can be absent from process telemetry; corroborate path, installed app, scheduled tasks, edition and last update.

## Operating system support

The [publisher 2.9 download page](https://www.safer-networking.org/products/spybot-free-edition/) lists Windows versions for 32- and 64-bit installation. No current macOS or Linux Spybot Search & Destroy desktop package was established.

## Network telemetry

Signature and program updates can create outbound traffic; the [publisher update guide](https://www.safer-networking.org/updating/) distinguishes manual weekly Free updates from paid automation. No static hostname was established as a unique installed-agent signal. Join outbound events to the guarded scanner or updater and package identity.

## Signing certificates

The 2.9.85.5 inventory identifies Safer-Networking Ltd. as publisher but does not independently show a current Authenticode certificate on SDScan.exe or SDTray.exe. No certificate serial, expiry or fingerprint is asserted; verify installed binaries before code-signing policy.

## Company and iconography

[Safer-Networking’s history](https://www.safer-networking.org/about-us/) traces the Spybot prototype to 1999; the [company imprint](https://www.safer-networking.org/imprint/) places Safer-Networking Ltd. in Ireland. A separate [company register](https://www.solocheck.ie/Irish-Company/Safer-Networking-Limited-377893) gives 2003 incorporation. Current art uses a stylized white robot/spy silhouette on blue.

## Analyst notes

A Spybot Free scan hit is not proof of resident antivirus. Distinguish Spybot immunization, on-demand scan and +Antivirus engines when assessing endpoint control coverage. Verify edition, scan recency, update status and Windows Security registration.

## TPRM intake considerations

Potential risk includes hosts/browser immunization, registry edits, quarantine and elevated repair actions. Request edition and enabled modules, update channel, signing evidence, detection and false-positive workflow, data and sample handling, admin roles, backup/restore and EDR coexistence.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T16:25:09Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [Spybot 2.9.85.5 Firefox immunization field report](https://forums.spybot.info/threads/spybot-2-9-85-5-all-0-entries-are-immunized-firefox-immunization-problem.78304/) — 2026-09-01; User report confirms contemporary SDScan.exe version; it is a troubleshooting account, not a security advisory.

## Sources

- [Spybot 2.9 Free and edition features](https://www.safer-networking.org/products/spybot-free-edition/) (First Party)
- [Spybot installed files](https://www.advanceduninstaller.com/Spybot---Search-Destroy-acdca719ddb2fcc4b2b405fbaec136b2-application.htm) (Third Party)
- [September 2026 scanner report](https://forums.spybot.info/threads/spybot-2-9-85-5-all-0-entries-are-immunized-firefox-immunization-problem.78304/) (Third Party)
- [Publisher update guide](https://www.safer-networking.org/updating/) (First Party)
- [Safer-Networking history](https://www.safer-networking.org/about-us/) (First Party)
- [Safer-Networking imprint](https://www.safer-networking.org/imprint/) (First Party)
- [Ireland company register](https://www.solocheck.ie/Irish-Company/Safer-Networking-Limited-377893) (Third Party)
