---
title: WatchGuard Endpoint Security 360 (formerly EPDR)
slug: watchguard-endpoint-security-360
category: endpoint-security
summary: WatchGuard centrally managed endpoint prevention, detection, and response suite formerly named EPDR.
vendor: WatchGuard
website: https://www.watchguard.com/wgrd-products/endpoint-security
updated: '2026-12-10'
updated_utc: '2026-12-10T16:14:53Z'
supported_os:
- name: Windows
  scope: Endpoint Security 360 agent and antivirus service.
  source: https://www.watchguard.com/help/docs/help-center/en-US/Content/en-US/Endpoint-Security/_intro/endpoint-security-about.html
  source_party: first-party
- name: macOS
  scope: WatchGuard agent for Mac; module capability depends on package and policy.
  source: https://www.watchguard.com/help/docs/help-center/en-US/Content/en-US/Endpoint-Security/_intro/endpoint-security-about.html
  source_party: first-party
- name: Linux
  scope: WatchGuard agent for Linux; features vary by distribution and license.
  source: https://www.watchguard.com/help/docs/help-center/en-US/Content/en-US/Endpoint-Security/_intro/endpoint-security-about.html
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: PSANHost.exe
    role: Windows endpoint antivirus service used by WatchGuard Endpoint Security.
    source: https://www.watchguard.com/help/docs/help-center/en-us/Endpoint-Security/troubleshooting/av-prot-errors.html
    source_party: first-party
    detect: true
  paths:
  - value: C:\Program Files (x86)\Panda Security\WAC\
    role: WatchGuard 360 Windows protection root, including PSANHost.exe, in a version 8.00.26.0001 package inventory.
    source: https://www.advanceduninstaller.com/WatchGuard-Endpoint-Security-360-8dd5618711f87abed54eaab8c24c6736-application.htm
    source_party: third-party
    detect: true
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: psanwatchdog
      role: Mac Endpoint Security protection watchdog; confirms protection module family, not 360 license tier.
      source: https://www.watchguard.com/help/docs/help-center/en-US/Content/en-US/Endpoint-Security/installation/deployment-macOS-jamf-pro.html
      source_party: first-party
      detect: true
    - value: AgentSvc
      role: Mac WatchGuard management agent; shared with other WatchGuard endpoint services.
      source: https://www.watchguard.com/help/docs/help-center/en-US/Content/en-US/Endpoint-Security/installation/install-client-software-locally-platforms.html
      source_party: first-party
      detect: false
    paths:
    - value: /Applications/Endpoint-Protection.app/Contents/MacOS/EndpointProtectionService.app/Contents/MacOS/NextLoader.app/Contents/MacOS/psanwatchdog
      role: Exact Mac protection watchdog image in WatchGuard deployment guide.
      source: https://www.watchguard.com/help/docs/help-center/en-US/Content/en-US/Endpoint-Security/installation/deployment-macOS-jamf-pro.html
      source_party: first-party
      detect: true
    - value: /Applications/Management-agent.app/Contents/
      role: Mac WatchGuard management agent bundle, shared across products.
      source: https://www.watchguard.com/help/docs/help-center/en-US/Content/en-US/Endpoint-Security/installation/install-client-software-locally-platforms.html
      source_party: first-party
      detect: false
    - value: /Library/Application Support/Management Agent/
      role: Mac management agent support directory.
      source: https://www.watchguard.com/help/docs/help-center/en-US/Content/en-US/Endpoint-Security/installation/install-client-software-locally-platforms.html
      source_party: first-party
      detect: false
  Linux:
    processes:
    - value: AgentSvc
      role: Linux WatchGuard management agent; shared component, not 360 proof alone.
      source: https://www.watchguard.com/help/docs/help-center/en-US/Content/en-US/Endpoint-Security/installation/install-client-software-locally-platforms.html
      source_party: first-party
      detect: false
    paths:
    - value: /usr/local/management-agent/
      role: Linux WatchGuard management agent root; shared component.
      source: https://www.watchguard.com/help/docs/help-center/en-US/Content/en-US/Endpoint-Security/installation/install-client-software-locally-platforms.html
      source_party: first-party
      detect: false
    - value: /opt/panda-security/endpoint/
      role: Linux Endpoint Security protection directory; exact resident image not established.
      source: https://www.watchguard.com/help/docs/help-center/en-US/Content/en-US/Endpoint-Security/troubleshooting/tshoot-linux.html
      source_party: first-party
      detect: false
recent_research:
- title: CVE-2026-57909 WatchGuard Agent Windows security advisory
  url: https://psirt.watchguard.com/CVE-2026-57909/
  published_utc: '2026-08-25'
  scope_note: Shared WatchGuard Agent component used in 360 deployments; verify the installed Windows version.
- title: CVE-2026-57910 WatchGuard Agent cross-platform security advisory
  url: https://psirt.watchguard.com/CVE-2026-57910/
  published_utc: '2026-08-25'
  scope_note: Shared WatchGuard Agent component; verify affected Windows, Mac, and Linux versions.
---

# WatchGuard Endpoint Security 360 (formerly EPDR)

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=WatchGuard%20Endpoint%20Security%20360%20%28formerly%20EPDR%29). No exact current Endpoint Security 360 CPE was established. The two scoped CVEs are vendor-confirmed shared WatchGuard Agent component issues, not a full 360 CVE count.

## Application brief

WatchGuard [renamed EPDR to Endpoint Security 360](https://techsearch.watchguard.com/KB?SFDCID=kA1Vr000000Flg9KAC). Its combined prevention and response capabilities depend on license and installed modules; the WatchGuard management agent is also used by other WatchGuard products. Keep former EPDR and 360 under one card.

## Endpoint footprint

The [Windows troubleshooting guide](https://www.watchguard.com/help/docs/help-center/en-us/Endpoint-Security/troubleshooting/av-prot-errors.html) identifies `PSANHost.exe` as the antivirus service. A [version 8.00.26.0001 package inventory](https://www.advanceduninstaller.com/WatchGuard-Endpoint-Security-360-8dd5618711f87abed54eaab8c24c6736-application.htm) places it in `C:\Program Files (x86)\Panda Security\WAC\`. The [installation guide](https://www.watchguard.com/help/docs/help-center/en-US/Content/en-US/Endpoint-Security/installation/install-client-software-locally-platforms.html) names Mac/Linux `AgentSvc` and `/Applications/Management-agent.app/Contents/`, `/Library/Application Support/Management Agent/`, and `/usr/local/management-agent/`. A [WatchGuard Mac deployment guide](https://www.watchguard.com/help/docs/help-center/en-US/Content/en-US/Endpoint-Security/installation/deployment-macOS-jamf-pro.html) identifies the protection watchdog `psanwatchdog` at `/Applications/Endpoint-Protection.app/Contents/MacOS/EndpointProtectionService.app/Contents/MacOS/NextLoader.app/Contents/MacOS/psanwatchdog`; this supports a Mac protection-family hunt. `AgentSvc` on Mac/Linux identifies the shared WatchGuard management agent and remains excluded. [Linux troubleshooting](https://www.watchguard.com/help/docs/help-center/en-US/Content/en-US/Endpoint-Security/troubleshooting/tshoot-linux.html) locates protection under `/opt/panda-security/endpoint/`, but no resident Linux image was established. Verify 360 module assignment in the console; the Mac watchdog alone cannot distinguish an EPP-only license. Reviewed 2026-12-10T16:14:53Z UTC.

## Network telemetry

Agent egress targets depend on region and tenant. Review configured WatchGuard Cloud/endpoint service destinations and proxy settings; a shared AgentSvc connection or generic watchguard.com DNS does not prove the 360 license.

## Signing certificates

No current code-signing leaf certificate or exact signer was established for the 360 component. Validate the Windows PSANHost signature and Mac package Team ID from installed artifacts.

## Company and iconography

WatchGuard [states it was founded in 1996](https://www.watchguard.com/wgrd-news/press-releases/vector-capital-acquires-majority-ownership-watchguard-technologies) in the United States and is based in Seattle. Its product page supplies current red shield/wordmark branding. EPDR inherited Panda Security technology; a Panda directory can be legitimate lineage.

## Analyst notes

A WatchGuard Agent CVE is inherited by 360 deployments using the affected shared agent but is not specific to the 360 detection module. Verify the component version and OS; do not equate AgentSvc alone with EPDR/360.

## TPRM intake considerations

**Potential risk.** Privileged management and security policy can quarantine data or reduce protection via exclusions. The August 2026 agent flaws require patch evidence.

**Questions and evidence to request.** Request agent versions by OS, remediation for CVE-2026-57909 and CVE-2026-57910, subscribed 360 modules, tenant region, policy and response roles, MFA/audit, sample sharing, retention, third-party operators, and uninstall controls.

## CVEs published in the past six months

**Vendor-confirmed inherited-component CVEs: at least 2.** These NVD CVEs were published from 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T16:01:32Z. The publisher's linked release notes document fixes in this application, while NVD names the shared component rather than mapping the CVEs to this product. Verify the affected application and component versions before treating an installed build as vulnerable. This is a minimum observed list, not an exhaustive product CVE count.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-57910](https://nvd.nist.gov/vuln/detail/CVE-2026-57910) | 2026-08-25 | Improper authentication in WatchGuard Agent can allow unauthenticated remote code execution. [Vendor confirmation](https://psirt.watchguard.com/CVE-2026-57910/) | 9.3 (v4.0, CRITICAL) |
| [CVE-2026-57909](https://nvd.nist.gov/vuln/detail/CVE-2026-57909) | 2026-08-25 | Path traversal in WatchGuard Agent for Windows can allow unauthenticated remote code execution. [Vendor confirmation](https://psirt.watchguard.com/CVE-2026-57909/) | 9.4 (v4.0, CRITICAL) |

## Threat intelligence and security research

Reviewed research published in the past six calendar months as of 2026-12-10:

- [CVE-2026-57909 WatchGuard Agent Windows security advisory](https://psirt.watchguard.com/CVE-2026-57909/) — 2026-08-25 UTC. Shared WatchGuard Agent component used in 360 deployments; verify the installed Windows version.
- [CVE-2026-57910 WatchGuard Agent cross-platform security advisory](https://psirt.watchguard.com/CVE-2026-57910/) — 2026-08-25 UTC. Shared WatchGuard Agent component; verify affected Windows, Mac, and Linux versions.
