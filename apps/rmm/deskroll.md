---
title: DeskRoll
slug: deskroll
vendor: Damiko Inc.
website: https://deskroll.com/
summary: Browser-controlled remote support with a Windows unattended service, Mac support app, and Linux support beta.
category: rmm
updated: '2026-12-08'
updated_utc: '2026-12-08T22:18:24Z'
supported_os:
- name: Windows
  scope: Attended remote-support app and separately installed unattended-access service.
  source: https://deskroll.com/downloads.php
  source_party: first-party
- name: macOS
  scope: Attended remote-support app downloaded as DeskRoll.dmg; no publisher-documented unattended Mac service.
  source: https://deskroll.com/download.php
  source_party: first-party
- name: Linux
  scope: Remote-support beta only; not recommended by the publisher for production or commercial support.
  source: https://srv01do.deskroll.com/help/article.php?id=60
  source_party: first-party
indicators:
  binaries:
  - value: DeskRollUA.exe
    role: Windows unattended-access service executable; vendor support records a historical default path.
    source: https://discourse.deskroll.com/t/install-to-different-directory-deskroll-unattended-access/139
    source_party: first-party
  - value: DeskRoll.exe
    role: Windows attended remote-support executable observed in independent telemetry; verify current package filename.
    source: https://threatinfo.net/products/DeskRoll%20Remote%20Desktop
    source_party: third-party
    detect: false
  paths:
  - value: C:\Program Files (x86)\DeskRoll Unattended Access\
    role: Historical default Windows service directory documented by DeskRoll support; may vary by deployment.
    source: https://discourse.deskroll.com/t/install-to-different-directory-deskroll-unattended-access/139
    source_party: first-party
  domains:
  - value: deskroll.com
    role: Publisher website and account entry point; product supports self-hosting and variable relay destinations.
    source: https://deskroll.com/help/article.php?id=58
    source_party: first-party
    detect: false
  certificates: []
platform_indicators:
  macOS:
    processes: []
    paths:
    - value: /Applications/DeskRoll.app
      role: Expected attended support app bundle after the publisher's drag-to-Applications step; exact bundle name and executable not independently verified.
      source: https://deskroll.com/download.php
      source_party: first-party
      detect: false
  Linux:
    processes:
    - value: deskroll
      role: Linux remote-support beta command named by publisher; do not interpret as unattended access.
      source: https://srv01do.deskroll.com/help/article.php?id=60
      source_party: first-party
      detect: false
    paths: []
recent_research: []
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=DeskRoll%20Remote%20Desktop
  scope_note: The NVD CPE API was inaccessible during review. A historical Android DeskRoll CVE does not identify the current Windows unattended service or Mac/Linux support app.
cve_snapshot:
  checked_utc: '2026-12-08T21:58:46Z'
  window_start_utc: '2026-06-08'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
---

# DeskRoll

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=DeskRoll%20Remote%20Desktop). The NVD CPE API was inaccessible during review. A historical Android DeskRoll CVE does not identify the current Windows unattended service or Mac/Linux support app.

## Application brief

[DeskRoll](https://deskroll.com/downloads.php) gives technicians browser-based remote control of a customer computer. Its attended support session requires the user at the remote computer to approve the request. The separately installed Windows Unattended Access component permits later sessions on a machine enrolled to the technician's account. The vendor also offers self-hosted infrastructure and branded support clients; those variants can alter network destinations and executable presentation.

## Endpoint footprint

DeskRoll's [support forum](https://discourse.deskroll.com/t/install-to-different-directory-deskroll-unattended-access/139) identifies the Windows `DeskRollUnattendedAccess` service and `DeskRollUA.exe --action=serve` under `C:\Program Files (x86)\DeskRoll Unattended Access\` in a historical default install. Independent file telemetry names `DeskRoll.exe` for attended Windows support, but its current package filename was not confirmed, so that name is inventory context only. The [Mac download page](https://deskroll.com/download.php) says to move the DeskRoll app from its DMG into Applications; the exact bundle name and native executable were not verified, so the expected bundle path is context only. The [Linux beta guide](https://srv01do.deskroll.com/help/article.php?id=60) documents a `deskroll` command, but the beta is not recommended for production and receives no detection here.

## Operating system support

- **Windows:** Attended support and unattended access ([publisher downloads](https://deskroll.com/downloads.php), first party).
- **macOS:** Attended support from `DeskRoll.dmg`, with user approval ([publisher install steps](https://deskroll.com/download.php), first party).
- **Linux:** Remote support beta only ([publisher beta notes](https://srv01do.deskroll.com/help/article.php?id=60), first party).

## Network telemetry

The [vendor's self-hosting description](https://deskroll.com/help/article.php?id=58) says sessions can use its communication server when direct connections cannot be established; self-hosted customers use their own server. The vendor [security guide](https://srv01do.deskroll.com/help/article.php?id=9) describes brokers that establish or relay remote connections. Consequently, `deskroll.com` is publisher/account context, not a universal endpoint relay indicator. Correlate the Windows service or attended app with outbound destinations and approved tenant/server records.

## Signing certificates

No current `DeskRollUA.exe` Authenticode subject, fingerprint, or Mac Developer ID was independently verified. The vendor legal entity is not itself proof of a binary signature. Validate the installed package's signer and code-signing chain before allowlisting.

## Company and iconography

The current [DeskRoll contact page](https://deskroll.com/contact.php) identifies Damiko Inc. in Florida, United States, and says its backend infrastructure is in the United States. [Terms of service](https://deskroll.com/terms/) identify Damiko Inc. as doing business as DeskRoll. The product previously appeared under Tomsk Inc. branding; older installer records and vendor forum pages can retain that name. [TomskSoft's project page](https://tomsksoft.com/projects.html) says DeskRoll launched in 2015. The current site uses a DeskRoll wordmark and product illustrations; no logo asset is copied here.

## Analyst notes

Distinguish one-time attended support from the persistent Windows Unattended Access service. A shared or branded support client can have a customized name, and the historical install directory can be changed. Check service configuration, account enrollment, session approvals and audit records before attributing access to an operator.

## TPRM intake considerations

Request details of tenant ownership, MFA, technician roles, unattended enrollment approval, customer consent, session logs, file-transfer governance, clipboard controls, recording and retention, subprocessor locations, update signing, and incident notification. Ask whether the organization will use DeskRoll-hosted brokers or a self-hosted server; that determines network boundaries, backup responsibility, and log custody. Include a procedure to remove `DeskRollUnattendedAccess` and revoke shared access at offboarding. Confirm the exact configuration for branded clients.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-08 through 2026-12-08 UTC; checked 2026-12-08T21:58:46Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific security or malware research article published in the preceding six months was independently verified. Generic remote-access-abuse reports do not establish DeskRoll use.

## Sources and credits

- [Publisher download and OS matrix](https://deskroll.com/downloads.php) (First party)
- [Mac support app installation](https://deskroll.com/download.php) (First party)
- [Windows service configuration from vendor support](https://discourse.deskroll.com/t/install-to-different-directory-deskroll-unattended-access/139) (First party)
- [DeskRoll product tutorial](https://deskroll.com/help/article.php?id=132) (First party)
- [Linux beta notes](https://srv01do.deskroll.com/help/article.php?id=60) (First party)
- [Company identity and location](https://deskroll.com/contact.php) (First party)
- [DeskRoll service terms](https://deskroll.com/terms/) (First party)
- [DeskRoll historical launch year](https://tomsksoft.com/projects.html) (First party)
- [Independent DeskRoll filename observation](https://threatinfo.net/products/DeskRoll%20Remote%20Desktop) (Third party)
- [LOLRMM SkyFex lead naming DeskRoll artifacts](https://lolrmm.io/tools/skyfex/) (Third party; predecessor lead only)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (Third party)
