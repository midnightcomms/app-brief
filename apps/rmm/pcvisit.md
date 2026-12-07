---
title: pcvisit
slug: pcvisit
summary: Windows and macOS remote-support suite with attended modules and an installed unattended Remote-Host.
vendor: pcvisit Software AG
website: https://www.pcvisit.de/
category: rmm
updated: '2026-12-07'
updated_utc: '2026-12-07T13:44:13Z'
supported_os:
- name: Windows
  scope: Supporter, customer and unattended Remote-Host modules; the Remote-Host service can run as SYSTEM.
  source: https://www.pcvisit.de/kundenbereich/downloads/
  source_party: first-party
- name: macOS
  scope: Supporter, customer and unattended Remote-Host modules are available for macOS 12.7.3 or later in the current
    26.11 release.
  source: https://www.pcvisit.de/kundenbereich/downloads/
  source_party: first-party
indicators:
  binaries:
  - value: pcvisit_service_client.exe
    role: Windows Remote-Host service binary in versioned release tree.
    source: https://labs.infoguard.ch/advisories/cve-2026-0539_pcvisit_local-privilege-escalation/
    source_party: third-party
  - value: pcvisit_client.exe
    role: Windows Remote-Host client and attended customer module; check installation context.
    source: https://pcvisit-wissen.scrollhelp.site/wis/kommandozeilenparameter
    source_party: first-party
  - value: host.exe
    role: Supporter operator module in the pcvisit Support folder; generic filename requires path context.
    source: https://pcvisit-wissen.scrollhelp.site/wis/kommandozeilenparameter
    source_party: first-party
  - value: pcvisit-easysupport.exe
    role: Attended support download named by LOLRMM; package-specific path not verified.
    source: https://lolrmm.io/tools/pcvisit/
    source_party: third-party
    detect: false
  - value: pcvisit.exe
    role: Generic older pcvisit executable in LOLRMM; exact role and path not established.
    source: https://lolrmm.io/tools/pcvisit/
    source_party: third-party
    detect: false
  paths:
  - value: C:\Program Files (x86)\pcvisit Software AG\pcvisit RemoteHost\
    role: Vendor-documented Windows Remote-Host directory including a versioned release subfolder.
    source: https://pcvisit-wissen.scrollhelp.site/wis/wie-kann-ich-den-pcvisit-remote-host-per-softwarev
    source_party: first-party
  - value: C:\Program Files (x86)\pcvisit Software AG\pcvisit Support\host.exe
    role: Vendor-documented Supporter module image path.
    source: https://pcvisit-wissen.scrollhelp.site/wis/kommandozeilenparameter
    source_party: first-party
  - value: C:\ProgramData\pcvisit Software AG\caloa.ini
    role: Remote-Host computer identity and configuration file; not an executable.
    source: https://pcvisit-wissen.scrollhelp.site/wis/anleitung-fernzugriff-auf-unbeaufsichtigte-compute
    source_party: first-party
    detect: false
  domains:
  - value: lb3.pcvisit.de
    role: Documented example connection server; private-server configurations can replace it.
    source: https://pcvisit-wissen.scrollhelp.site/wis/kommandozeilenparameter
    source_party: first-party
    detect: false
  - value: mobile.pcvisit.de
    role: Browser Web App and remote link, not proof of a resident endpoint module.
    source: https://pcvisit-wissen.scrollhelp.site/wis/anleitung-fernzugriff-auf-unbeaufsichtigte-compute
    source_party: first-party
    detect: false
  - value: pcvisitconnect.me
    role: Attended-session invitation and download domain, context only.
    source: https://pcvisit-wissen.scrollhelp.site/wis/wie-kann-ich-mit-der-pcvisit-mobiles
    source_party: first-party
    detect: false
  certificates: []
recent_research: []
platform_indicators:
  macOS:
    processes:
    - value: pcvisit_client
      role: macOS client name exposed in vendor Accessibility permission guidance; exact executable path unverified.
      source: https://pcvisit-wissen.scrollhelp.site/wis/warum-erscheint-bei-macos-immer-die-bedienungshilf
      source_party: first-party
      detect: false
    paths: []
windows_process_path_guard: true
---

# pcvisit

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=pcvisit). No exact product CPE was established for current pcvisit Remote-Host. CVE-2026-0539 is a product-scoped historical advisory published before this six-month window and is documented separately below.

## Application brief

pcvisit provides attended support through customer and Supporter modules and unattended access through an installed Remote-Host. Its Web App can initiate sessions from a browser, but a controlled unattended endpoint must have a Remote-Host installed. The Windows service can run as SYSTEM. A current December 2026 download page shows native macOS modules too; their local image paths need package inspection.

## Operating system support

The vendor offers current Windows and macOS Supporter, customer and Remote-Host modules. The macOS download page lists release 26.11.30.1316 and a minimum of macOS 12.7.3. There is no verified native Linux desktop endpoint package in the reviewed material.

## Endpoint footprint

The vendor Windows deployment guide places Remote-Host under C:\Program Files (x86)\pcvisit Software AG\pcvisit RemoteHost, with a versioned release directory. Its command-line guide gives pcvisit_client.exe in the base directory and host.exe in the Supporter directory. Independent research located pcvisit_service_client.exe in the release/version folder and confirmed that the service runs as SYSTEM. The ProgramData caloa.ini file holds the computer identity but is not a standalone session indicator. On macOS the vendor names pcvisit_client in permission settings, but the exact signed bundle path has not been confirmed.

## Network telemetry

Vendor documentation names lb3.pcvisit.de as a connection-server example and allows a private-server gateway override. mobile.pcvisit.de is the Web App and pcvisitconnect.me is an invitation/download site, so these browser hosts are context-only. No fixed mandatory Remote-Host relay hostname was verified; correlate destination with the configured tenant and the pcvisit process.

## Signing certificates

LOLRMM lists pcvisit software ag as an observed signer on sampled files. It also includes an Adobe Systems Incorporated signer that is not attributed to the Remote-Host and is excluded from this card. The current Windows and macOS leaf certificates were not verified; check installed binaries directly.

## Company and iconography

pcvisit says it was founded in Dresden, Germany, in 2004 and remains focused on remote support for IT service providers. The legal notice names pcvisit Software AG in Dresden. Its official site uses the pcvisit wordmark and current product/download artwork; use licensed assets for any reuse.

## Analyst notes

The Remote-Host permits unattended access and should be tied to a named service provider, account and support agreement. CVE-2026-0539 was published April 22, 2026, before this six-month snapshot. It documented writable service-binary permissions in older Windows Remote-Host versions, fixed in 25.12.3.1745. Check installed version and ACL when assessing legacy agents; do not count this older disclosure as a new six-month CVE.

## TPRM intake considerations

Ask about Supporter and customer identity, MFA, unattended password and consent settings, tenant assignment, private-server option, session recording, file transfer, audit export, data location and retention. Verify signed updates and the fleet minimum version against the fixed 25.12.3.1745 release, inspect Windows service-binary ACLs for older builds, and confirm macOS privacy permissions, package signatures, operator revocation and Remote-Host removal.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence or security article published in the past six months was verified. Historical security context: [CVE-2026-0539 local privilege escalation in pcvisit Remote Software](https://labs.infoguard.ch/advisories/cve-2026-0539_pcvisit_local-privilege-escalation/) was published 2026-04-22, outside the six-month window, and the vendor release notes identify its fix.

## Sources and credits

LOLRMM is the lead catalog source for this profile. Endpoint, publisher and security claims are scoped to the linked evidence below.

- [LOLRMM pcvisit record](https://lolrmm.io/tools/pcvisit/) (Third Party)
- [pcvisit current Windows and macOS downloads](https://www.pcvisit.de/kundenbereich/downloads/) (First Party)
- [pcvisit Windows Remote-Host deployment path](https://pcvisit-wissen.scrollhelp.site/wis/wie-kann-ich-den-pcvisit-remote-host-per-softwarev) (First Party)
- [pcvisit command-line modules and connection-server option](https://pcvisit-wissen.scrollhelp.site/wis/kommandozeilenparameter) (First Party)
- [pcvisit Remote-Host identity and Web App links](https://pcvisit-wissen.scrollhelp.site/wis/anleitung-fernzugriff-auf-unbeaufsichtigte-compute) (First Party)
- [pcvisit macOS module names and permissions](https://pcvisit-wissen.scrollhelp.site/wis/warum-erscheint-bei-macos-immer-die-bedienungshilf) (First Party)
- [pcvisit company history](https://www.pcvisit.de/blog/2024/09/26/20-jahre-pcvisit/) (First Party)
- [pcvisit legal publisher](https://www.pcvisit.de/impressum) (First Party)
- [pcvisit fix release notes](https://www.pcvisit.de/kundenbereich/release-notes/) (First Party)
- [InfoGuard CVE-2026-0539 advisory](https://labs.infoguard.ch/advisories/cve-2026-0539_pcvisit_local-privilege-escalation/) (Third Party)
- [NVD CVE-2026-0539 record](https://nvd.nist.gov/vuln/detail/CVE-2026-0539) (Third Party)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (Third Party)
