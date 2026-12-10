---
title: CrossLoop
slug: crossloop
vendor: CrossLoop Inc.
website: https://www.crossloop.com/
summary: Discontinued remote screen-sharing and support client whose historical Windows package included a background service and VNC components.
category: rmm
updated: '2026-12-10'
updated_utc: '2026-12-10T14:11:34Z'
supported_os:
- name: Windows
  scope: Historical CrossLoop client and service; the account service closed in January 2014.
  source: https://www.shouldiremoveit.com/CrossLoop-88537-program.aspx
  source_party: third-party
- name: macOS
  scope: Historical Mac client existed, but its package-specific process and path were not established in this review.
  source: https://en.wikipedia.org/wiki/Crossloop
  source_party: third-party
indicators:
  binaries:
  - value: CrossLoopService.exe
    role: Windows background controller service in observed CrossLoop 2.75 installation.
    source: https://www.shouldiremoveit.com/CrossLoop-88537-program.aspx
    source_party: third-party
  - value: CrossLoopConnect.exe
    role: Windows attended screen-sharing connection executable in observed 2.75 installation.
    source: https://www.shouldiremoveit.com/CrossLoop-88537-program.aspx
    source_party: third-party
  - value: CrossLoop.exe
    role: Windows user-facing CrossLoop executable in observed 2.75 package.
    source: https://www.shouldiremoveit.com/CrossLoop-88537-program.aspx
    source_party: third-party
  - value: CrossLoopUpdate.exe
    role: Historical Windows updater; may not be running during a session.
    source: https://www.shouldiremoveit.com/CrossLoop-88537-program.aspx
    source_party: third-party
    detect: false
  - value: tvnserver.exe
    role: Bundled TightVNC server in CrossLoop 2.75; this generic executable is not exclusive to CrossLoop.
    source: https://www.shouldiremoveit.com/CrossLoop-88537-program.aspx
    source_party: third-party
    detect: false
  paths:
  - value: C:\Program Files\CrossLoop\
    role: Historical machine-wide Windows client folder observed for CrossLoopConnect.exe.
    source: https://www.processlibrary.com/ja/directory/files/crossloopconnect/479108/
    source_party: third-party
  - value: C:\Users\*\AppData\Local\CrossLoop\
    role: Historical per-user installation location reported for version 2.75; username varies.
    source: https://www.shouldiremoveit.com/CrossLoop-88537-program.aspx
    source_party: third-party
    detect: false
  domains:
  - value: crossloop.com
    role: Retired product website and account service; current DNS traffic is not proof of the historical client.
    source: https://www.theregister.com/off-prem/2014/02/02/another-one-bites-the-dust-avg-kills-its-remote-access-service/
    source_party: third-party
    detect: false
  certificates: []
platform_indicators:
  macOS:
    processes: []
    paths: []
recent_research: []
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=CrossLoop
  scope_note: No exact NVD CPE for the historical CrossLoop desktop client was verified.
cve_snapshot:
  checked_utc: '2026-12-10T13:09:02Z'
  window_start_utc: '2026-06-10'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
---

# CrossLoop

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=CrossLoop). No exact historical CrossLoop desktop-client CPE was verified.

## Application brief

CrossLoop was an attended remote-support and screen-sharing service. A helper and recipient installed the client, exchanged a session code, and connected through a central service rather than requiring the recipient to configure a router. A paid Pro/remote-access line added technician features. An independent [contemporary review](https://www.technibble.com/repair-tool-of-the-week-crossloop/) describes the consent flow and outbound service connection. AVG acquired CrossLoop assets in 2012 and [shut down the service and product access on 31 January 2014](https://www.theregister.com/off-prem/2014/02/02/another-one-bites-the-dust-avg-kills-its-remote-access-service/). This profile is a legacy presence and removal reference.

## Endpoint footprint

A [Windows 2.75 installation inventory](https://www.shouldiremoveit.com/CrossLoop-88537-program.aspx) lists `CrossLoopService.exe`, `CrossLoopConnect.exe`, `CrossLoop.exe`, and `CrossLoopUpdate.exe` in a per-user `AppData\Local\CrossLoop` package, along with bundled VNC components. The background `CrossLoop Service` and attended `CrossLoopConnect.exe` are the most useful CrossLoop-specific names. `tvnserver.exe`, `vncviewer.exe`, and `winvnc.exe` are shared VNC component names and must not be treated as exclusive CrossLoop proof. A [separate process catalog](https://www.processlibrary.com/ja/directory/files/crossloopconnect/479108/) records `CrossLoopConnect.exe` under `C:\Program Files\CrossLoop\` in another historical deployment. Installation mode and version affect the path.

Historical macOS support is [recorded separately](https://en.wikipedia.org/wiki/Crossloop), but a Mac executable and bundle path were not independently verified, so no macOS-specific detection is issued. No Linux client was established.

## Operating system support

- **Windows:** Historical client and background service ([installed-file inventory](https://www.shouldiremoveit.com/CrossLoop-88537-program.aspx); third party).
- **macOS:** Historical client, with package-specific endpoint indicators still unverified ([product history](https://en.wikipedia.org/wiki/Crossloop); third party).

## Network telemetry

The [contemporary product review](https://www.technibble.com/repair-tool-of-the-week-crossloop/) describes both parties making outbound connections to CrossLoop's central server. No durable endpoint relay hostname, port set, or present-day service address was verified. The old `crossloop.com` account site was [closed in 2014](https://www.theregister.com/off-prem/2014/02/02/another-one-bites-the-dust-avg-kills-its-remote-access-service/), so the domain is historical context only.

## Signing certificates

A [third-party archived Windows installer inventory](https://download.org/windows/crossloop) reports a sample signed by **CrossLoop, Inc.**, with a certificate validity ending in December 2013. That sample-level signer does not verify the leaf certificate of `CrossLoopService.exe` or every deployed build. Check the installed file's signature and hash before attributing it to the historic vendor.

## Company and iconography

CrossLoop Inc. was a Monterey, California remote-support company [reported as founded in 2006](https://app.dealroom.co/companies/crossloop). Its historical product used the CrossLoop name and screen-sharing branding shown in the [contemporary review](https://www.technibble.com/repair-tool-of-the-week-crossloop/). AVG acquired product assets in 2012; that acquisition does not turn legacy `CrossLoop*.exe` files into AVG-signed files. The present-day Crossloop consumer-electronics brand is unrelated.

## Analyst notes

Treat a hit as an obsolete installation or artifact, not as evidence of a working support session. CrossLoop's central service is unavailable, and VNC components can occur in unrelated packages. Confirm the full path, version, signer, service registration, install date, and approved software inventory before attributing it.

## TPRM intake considerations

The service has been unavailable since 2014, so new use should not pass vendor intake. For a legacy finding, document the business owner, remove client and service components, check for leftover VNC services and firewall exceptions, and migrate any retained remote-support workflow to a supported product. Determine whether historical screen sharing exposed regulated or sensitive data and whether any session logs or customer records remain under a successor's custody.

**Intake evidence requests**

- Provide installer hash, exact version, binary signatures, and affected endpoint list.
- Reconcile the background service, VNC components, firewall rules, and uninstall evidence.
- Identify historical session-approval, file-transfer, logging, and retention controls.
- Document replacement, credential revocation, and endpoint cleanup ownership.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T13:09:02Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No CrossLoop-specific malware or security-research story published in the preceding six months was independently verified. Historic remote-support articles explain product function but are outside this time window.

## Sources and credits

- [CrossLoop 2.75 installed files and services](https://www.shouldiremoveit.com/CrossLoop-88537-program.aspx) (Third party)
- [CrossLoopConnect.exe folder observation](https://www.processlibrary.com/ja/directory/files/crossloopconnect/479108/) (Third party)
- [Contemporary technician review](https://www.technibble.com/repair-tool-of-the-week-crossloop/) (Third party)
- [AVG service shutdown reporting](https://www.theregister.com/off-prem/2014/02/02/another-one-bites-the-dust-avg-kills-its-remote-access-service/) (Third party)
- [Installer signer observation](https://download.org/windows/crossloop) (Third party)
- [CrossLoop company history](https://app.dealroom.co/companies/crossloop) (Third party)
- [LOLRMM source lead](https://lolrmm.io/tools/crossloop/) (Third party; source-list context)
