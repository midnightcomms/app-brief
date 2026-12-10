---
title: Parallels Access
slug: parallels-access
vendor: Parallels
website: https://www.parallels.com/
summary: Retired Windows and macOS remote-access host agent that allowed a user to reach a desktop and its applications from a mobile device.
category: rmm
updated: '2026-12-10'
updated_utc: '2026-12-10T13:09:02Z'
supported_os:
- name: Windows
  scope: Historical Parallels Access host agent; the cloud service ceased functioning after 30 April 2024.
  source: https://kb.parallels.com/en/130090
  source_party: first-party
- name: macOS
  scope: Historical Parallels Access host agent; the cloud service ceased functioning after 30 April 2024.
  source: https://kb.parallels.com/Attachments/kcs-35993/Parallels%20Desktop%2010%20User%27s%20Guide.pdf#page=123
  source_party: first-party
indicators:
  binaries:
  - value: prl_deskctl_agent.exe
    role: Windows Access desktop-control agent in observed 6.0 and 7.0 installations.
    source: https://www.advanceduninstaller.com/Parallels-Access-f8187d037ec06dfd521d666e24b73b91-application.htm
    source_party: third-party
  - value: prl_pm_service.exe
    role: Windows Access dispatcher service in observed 6.0 and 7.0 installations.
    source: https://www.advanceduninstaller.com/Parallels-Access-f8187d037ec06dfd521d666e24b73b91-application.htm
    source_party: third-party
  - value: prl_deskctl_wizard.exe
    role: Windows Access setup and control wizard in observed 7.0 installations; not the persistent host service.
    source: https://www.advanceduninstaller.com/Parallels-Access-7d0d24fc3b1eb55973c37b3c99668e9d-application.htm
    source_party: third-party
    detect: false
  paths:
  - value: C:\Program Files (x86)\Parallels\Parallels Access\Application\
    role: Observed Windows 6.0 and 7.0 host-agent directory; architecture and selected installer path vary.
    source: https://www.advanceduninstaller.com/Parallels-Access-f8187d037ec06dfd521d666e24b73b91-application.htm
    source_party: third-party
  - value: C:\Program Files\Parallels\Parallels Access\Application\
    role: Observed Windows 3.1 host-agent directory; older-version context.
    source: https://www.advanceduninstaller.com/Parallels-Access-e10251d4060775edb9f168c5f3c15269-application.htm
    source_party: third-party
  domains:
  - value: parallels.com
    role: Company and account domain, shared with unrelated Parallels products; not a product-specific endpoint destination.
    source: https://www.parallels.com/about/
    source_party: first-party
    detect: false
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: prl_deskctl_agent
      role: macOS Access desktop-control agent confirmed by Parallels staff and observed inside the Access app bundle.
      source: https://forum.parallels.com/threads/mac-firewall-settings.339116/
      source_party: first-party
    - value: prl_pm_service
      role: macOS Access dispatcher observed in historical launchd output; verify exact package version.
      source: https://www.macuser.de/threads/mbp-17-zoll-anmeldebildschirm-streifen.798458/
      source_party: third-party
      detect: false
    paths:
    - value: /Applications/Parallels Access.app/Contents/MacOS/Parallels Access Agent.app/Contents/MacOS/prl_deskctl_agent
      role: Observed historical macOS Access host-agent image path.
      source: https://forum.parallels.com/threads/parallels-crashes-with-dual-monitors.329100/
      source_party: third-party
    - value: /Applications/Parallels Access.app/Contents/MacOS/Parallels Access Dispatcher Service.app/Contents/MacOS/prl_pm_service
      role: Historical Access dispatcher path in a third-party diagnostic log.
      source: https://www.macuser.de/threads/mbp-17-zoll-anmeldebildschirm-streifen.798458/
      source_party: third-party
      detect: false
recent_research: []
cpe:
  status: matched
  identifiers:
  - cpe:2.3:a:parallels:parallels_access:*:*:*:*:*:*:*:*
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Parallels%20Access
  scope_note: NVD lists two version-specific 6.5.4 builds of Parallels Access; this family does not establish coverage of older 3.x, 6.0, or 7.0 agents. Parallels Desktop and RAS are separate products.
cve_snapshot:
  checked_utc: '2026-12-10T13:09:02Z'
  window_start_utc: '2026-06-10'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
---

# Parallels Access

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:parallels:parallels_access:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Parallels%20Access). NVD lists two version-specific 6.5.4 builds of Parallels Access; this family does not establish coverage of older 3.x, 6.0, or 7.0 agents. Parallels Desktop and RAS are separate products.

## Application brief

Parallels Access installed a host agent on a Windows PC or Mac so an account holder could operate that desktop and its applications remotely from an iOS or Android device. This was a separate service from Parallels Desktop virtualization and from Parallels RAS. The [Parallels user guide](https://kb.parallels.com/Attachments/kcs-35993/Parallels%20Desktop%2010%20User%27s%20Guide.pdf#page=123) describes the Mac host-agent install and mobile client. Parallels [ended sales in March 2024 and all service functionality after 30 April 2024](https://kb.parallels.com/en/130090). This brief is for legacy artifact hunting and removal, not current deployment approval.

## Endpoint footprint

Historical Windows installations under `C:\Program Files (x86)\Parallels\Parallels Access\Application\` contained `prl_deskctl_agent.exe` and `prl_pm_service.exe`; older 3.1 builds were also observed under `C:\Program Files\Parallels\Parallels Access\Application\`. `prl_deskctl_wizard.exe` is a setup/control component, so it is listed as context rather than a stand-alone presence rule. These observations come from [version 6.0](https://www.advanceduninstaller.com/Parallels-Access-f8187d037ec06dfd521d666e24b73b91-application.htm), [version 7.0](https://www.advanceduninstaller.com/Parallels-Access-7d0d24fc3b1eb55973c37b3c99668e9d-application.htm), and [version 3.1](https://www.advanceduninstaller.com/Parallels-Access-e10251d4060775edb9f168c5f3c15269-application.htm) file inventories.

On macOS, [Parallels staff](https://forum.parallels.com/threads/mac-firewall-settings.339116/) identify `prl_deskctl_agent` and the dispatcher as Access communications components. A [historical diagnostic log](https://forum.parallels.com/threads/parallels-crashes-with-dual-monitors.329100/) places the agent at `/Applications/Parallels Access.app/Contents/MacOS/Parallels Access Agent.app/Contents/MacOS/prl_deskctl_agent`. A separate [system report](https://www.macuser.de/threads/mbp-17-zoll-anmeldebildschirm-streifen.798458/) records the dispatcher bundle and launchd entries. macOS detections should combine the process with the Access bundle path because some `prl_` names also occur in other Parallels products. No Linux Access host agent was established.

## Operating system support

- **Windows:** Historical native host agent, retired with the service ([Parallels lifecycle notice](https://kb.parallels.com/en/130090); first party).
- **macOS:** Historical native host agent, retired with the service ([Parallels user guide](https://kb.parallels.com/Attachments/kcs-35993/Parallels%20Desktop%2010%20User%27s%20Guide.pdf#page=123); first party).

## Network telemetry

The old service needed account-mediated remote connectivity, but no stable, product-exclusive relay hostname or current endpoint destination was verified. `parallels.com` covers multiple active Parallels products and is inventory context only. After the 2024 shutdown, current traffic to that domain cannot be attributed to Access without process and path evidence.

## Signing certificates

[Red Canary's remote-administration definitions](https://github.com/redcanaryco/surveyor/blob/master/definitions/remote-admin.json) list **Parallels International GmbH** as a digital-signature publisher for a Parallels Access observation. The exact leaf certificate and signer of each listed Windows or macOS agent binary remain unverified. Treat the publisher name as a sample-level lead and inspect the installed file before trusting it.

## Company and iconography

[Parallels](https://www.parallels.com/about/) is the software company behind Access, Desktop, and RAS. Its founding is recorded as 1999, with Russian origins, in the catalog's existing [historical company source](https://public.dhe.ibm.com/software/data/bp-solutions/programs/SolutionGuideDB2_reduced.pdf#page=37). The current Parallels logo and product portfolio do not imply that Access remains supported; the [Access-specific lifecycle notice](https://kb.parallels.com/en/130090) controls that distinction.

## Analyst notes

An agent hit indicates a legacy installation or leftover component, not a working remote session. Verify full path, file version, installer origin, signature, service registration, and any remaining launchd entries. Do not fold Parallels Desktop, RAS Client, or Transporter artifacts into this product identity.

## TPRM intake considerations

Parallels Access ceased operating in 2024 and is unsuitable for new vendor intake. A legacy exception review should identify each remaining Windows or Mac host, confirm removal of the Access agent and stored account credentials, check any residual privileged service or launchd item, and document a supported replacement. Assess historical [Access-agent privilege-escalation CVEs](https://www.openadvisories.org/vendor/parallels/access) only against the installed version; they are outside the six-month reporting window.

**Intake evidence requests**

- Provide installer provenance, exact host-agent version, verified signer, and an offboarding/removal procedure.
- Show historical administrator privileges, remote-session consent, account ownership, and audit-log retention.
- Identify data exposed through remote desktop, clipboard, file access, and any retained service data.
- Provide replacement approval and proof the discontinued service is no longer relied upon.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-10 through 2026-12-10 UTC and associated with the mapped CPE family; checked 2026-12-10T13:09:02Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

No Access-specific malware or security-research story published in the preceding six months was independently verified. Recent Parallels Desktop advisories are a separate product scope.

## Sources and credits

- [Parallels Access lifecycle notice](https://kb.parallels.com/en/130090) (First party)
- [Parallels Desktop 10 guide describing Access](https://kb.parallels.com/Attachments/kcs-35993/Parallels%20Desktop%2010%20User%27s%20Guide.pdf#page=123) (First party)
- [Parallels staff process explanation](https://forum.parallels.com/threads/mac-firewall-settings.339116/) (First party)
- [Windows version 6.0 installed files](https://www.advanceduninstaller.com/Parallels-Access-f8187d037ec06dfd521d666e24b73b91-application.htm) (Third party)
- [Windows version 7.0 installed files](https://www.advanceduninstaller.com/Parallels-Access-7d0d24fc3b1eb55973c37b3c99668e9d-application.htm) (Third party)
- [macOS agent path observation](https://forum.parallels.com/threads/parallels-crashes-with-dual-monitors.329100/) (Third party)
- [Parallels Access source lead](https://lolrmm.io/tools/parallels-access/) (Third party; source-list context)
