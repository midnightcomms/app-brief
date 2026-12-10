---
title: ThreatLocker Platform Agent
slug: threatlocker-agent
category: endpoint-security
summary: Application allowlisting, privilege, storage, network, and detection controls enforced by a local ThreatLocker agent.
vendor: ThreatLocker
website: https://www.threatlocker.com/
updated: '2026-12-10'
updated_utc: '2026-12-10T15:48:56Z'
windows_process_path_guard: true
supported_os:
- name: Windows
  scope: Local ThreatLocker service and driver for supported Windows endpoints; optional modules vary by license and agent release.
  source: https://threatlocker.kb.help/deploying-threatlocker/
  source_party: first-party
- name: macOS
  scope: Native application and system extensions; management profiles and OS permissions affect enforcement.
  source: https://threatlocker.kb.help/mac-agent-version-11x-release-notes/
  source_party: first-party
- name: Linux
  scope: Native Linux agent with systemd service and kernel or eBPF components on supported distributions.
  source: https://threatlocker.kb.help/linux-agent-installing-and-uninstalling-process/
  source_party: first-party
indicators:
  binaries:
  - value: ThreatLockerService.exe
    role: Core Windows service image listed in SonicWall's application check and a Windows installed-program inventory
    source: https://docs.banyansecurity.io/docs/administer-security-policies/preferred-app/
    source_party: third-party
  - value: HealthService.exe
    role: Optional Windows health and repair service; generic filename, use only with exact path
    source: https://threatlocker.kb.help/working-with-your-existing-antivirus/
    source_party: first-party
    detect: false
  - value: ThreatLockerStub.exe
    role: Deployment stub installer, not proof of an installed agent
    source: https://threatlocker.kb.help/working-with-your-existing-antivirus/
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files\ThreatLocker\
    role: Publisher-documented Windows agent directory used as a guard with the service name
    source: https://threatlocker.kb.help/working-with-your-existing-antivirus/
    source_party: first-party
  - value: C:\Program Files\HealthTLService\HealthService.exe
    role: Separate health service path; context for agent resiliency
    source: https://threatlocker.kb.help/working-with-your-existing-antivirus/
    source_party: first-party
    detect: false
  domains:
  - value: corecdn.threatlocker.com
    role: Windows core-definition delivery; CDN access alone is not installation evidence
    source: https://threatlocker.kb.help/deploying-threatlocker/
    source_party: first-party
  - value: apps.threatlocker.com
    role: Windows application-definition delivery; correlate to the local service
    source: https://threatlocker.kb.help/deploying-threatlocker/
    source_party: first-party
  - value: macapps.threatlocker.com
    role: macOS application-definition delivery; correlate to the Mac agent
    source: https://threatlocker.kb.help/deploying-threatlocker/
    source_party: first-party
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: ThreatLocker
      role: Core macOS application executable in the publisher's bundle inventory
      source: https://threatlocker.kb.help/working-with-your-existing-antivirus/
      source_party: first-party
    - value: ThreatLocker UIAgent
      role: User-session agent, contextual and version-dependent
      source: https://threatlocker.kb.help/working-with-your-existing-antivirus/
      source_party: first-party
      detect: false
    paths:
    - value: /Applications/ThreatLocker.app/Contents/MacOS/ThreatLocker
      role: Exact publisher-documented core Mac executable path
      source: https://threatlocker.kb.help/working-with-your-existing-antivirus/
      source_party: first-party
    - value: /Applications/ThreatLocker.app/Contents/Library/SystemExtensions/com.threatlocker.app.agent.systemextension/
      role: Bundled Mac application control extension; permissions and running state need separate review
      source: https://threatlocker.kb.help/working-with-your-existing-antivirus/
      source_party: first-party
      detect: false
  Linux:
    processes:
    - value: threatlocker-agent
      role: Core Linux service image
      source: https://threatlocker.kb.help/working-with-your-existing-antivirus/
      source_party: first-party
    - value: threatlocker-exec-monitor
      role: Linux execution monitor component; not a standalone product identity
      source: https://threatlocker.kb.help/working-with-your-existing-antivirus/
      source_party: first-party
      detect: false
    paths:
    - value: /usr/local/bin/threatlocker-agent
      role: Exact Linux agent image path in the publisher's exclusions
      source: https://threatlocker.kb.help/working-with-your-existing-antivirus/
      source_party: first-party
    - value: /etc/systemd/system/threatlocker-agent.service
      role: Linux service unit; verify it is active and linked to the agent image
      source: https://threatlocker.kb.help/working-with-your-existing-antivirus/
      source_party: first-party
      detect: false
recent_research:
- title: ThreatLocker Mac Agent 11.3.0 peer-validation security improvement
  url: https://threatlocker.kb.help/mac-agent-version-11x-release-notes/
  published_utc: '2026-11-05'
  scope_note: First-party release notes say the Mac peer-validation authentication process was hardened against potential replay attacks; no CVE or active exploitation is claimed.
---

# ThreatLocker Platform Agent

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ThreatLocker). The reviewed NVD CPE keyword search returned no exact ThreatLocker endpoint agent product identifier. A company-name match or an unrelated product CPE would not establish an agent vulnerability association.

## Application brief

[ThreatLocker](https://www.threatlocker.com/company) began with deny-by-default application allowlisting and expanded the local agent to Ringfencing, privilege elevation, storage and network control, and detection modules. The [deployment guide](https://threatlocker.kb.help/deploying-threatlocker/) says a cloud-managed policy requires a local endpoint agent; the service and kernel-level components make enforcement possible even when a user has administrative access. This is a privileged **prevention and policy enforcement** platform, not a passive inventory utility. Installed modules, learning versus secure mode, and agent capabilities vary by subscription, OS, and version.

## Operating system support

The publisher documents [Windows and Mac deployment](https://threatlocker.kb.help/deploying-threatlocker/) and a [separate Linux installation flow](https://threatlocker.kb.help/linux-agent-installing-and-uninstalling-process/). On macOS, [version 11 release notes](https://threatlocker.kb.help/mac-agent-version-11x-release-notes/) require managed profiles for the core system extension, Full Disk Access, login items, and optional network extension. Linux uses a systemd service and distribution-specific kernel or eBPF compatibility. A package present without service health, permissions, current policies, or check-in does not establish effective protection.

## Endpoint footprint

The [publisher's exclusion inventory](https://threatlocker.kb.help/working-with-your-existing-antivirus/) places Windows agent images under `C:\Program Files\ThreatLocker\`, with a separate `C:\Program Files\HealthTLService\HealthService.exe` repair service and a driver under `C:\Windows\System32\drivers\`. [SonicWall's application check](https://docs.banyansecurity.io/docs/administer-security-policies/preferred-app/) names `ThreatLockerService.exe` as the Windows service process; the generated Windows process hunt requires the ThreatLocker directory because the service name is corroborated by a third party. The health executable and installation stub are context only.

The same [first-party inventory](https://threatlocker.kb.help/working-with-your-existing-antivirus/) identifies the macOS image `/Applications/ThreatLocker.app/Contents/MacOS/ThreatLocker`, a UI agent and system extensions, and Linux `/usr/local/bin/threatlocker-agent` plus execution monitor and broker components. The Mac and Linux generated path searches use their exact agent images. Check the installed package, version, service or extension state, and agent registration after a match.

## Network telemetry

The [deployment guidance](https://threatlocker.kb.help/deploying-threatlocker/) names `corecdn.threatlocker.com` and `apps.threatlocker.com` for Windows definition downloads and `macapps.threatlocker.com` for macOS. These hosts are **content delivery**, so a DNS request by a browser or other machine is weak presence evidence. The management portal and relay destination can differ by organization; correlate the agent process or package with configured tenant, TLS flow, and portal check-in. No fixed Linux-specific hostname was established in the reviewed documentation.

## Signing certificates

No current product-scoped Windows Authenticode subject, macOS Team ID, Linux package signer, or certificate fingerprint was established from the reviewed sources. A displayed company name is not a code-signing observation. Capture signature chains from a current deployment before using signer-based detections or allowlists.

## Company and iconography

ThreatLocker's [company history](https://www.threatlocker.com/company) dates incorporation and the Allowlisting launch to **2017**. A [publisher statement](https://www.threatlocker.com/press-release/threatlocker-ceo-danny-jenkins-receives-objs-most-influential-leader-award) says it was founded in Orlando, United States. The [2026 application-control white paper](https://static.threatlocker.com/whitepapers/ThreatLocker_Application%20Control_Whitepaper_2026.pdf#page=10) shows a navy-and-white circular lock mark and reports an Orlando headquarters and more than 70,000 organizations; that reach is vendor-reported, not an independent popularity ranking. Use the current publisher artwork for visual recognition, never as an endpoint authenticity signal.

## Analyst notes

The [health service](https://threatlocker.kb.help/how-to-temporarily-disable-threatlocker/) can revive the Windows core service, and tamper protection prevents ordinary stopping or uninstalling. A missing process may indicate a supported maintenance mode, an installation issue, or interference; inspect policy and agent health rather than immediately assuming removal. Review learning mode before enforcing deny-by-default: an incomplete baseline can block business software. Verify the local tenant, allowed applications, elevation policy, and audit retention against your organization's approved deployment.

## TPRM intake considerations

**Potential risk.** The agent can observe executed files and certificate metadata, enforce application and network policy, grant elevation, and potentially interrupt critical workflows. The cloud management plane and administrators can change policies across the fleet. The [publisher's data-collection page](https://threatlocker.kb.help/threatlocker-application-control-agent-data-collection/) describes hostnames, users, file paths, hashes, signers, and action times collected for Application Control; optional modules collect different fields.

**Questions and evidence to request.** Confirm modules and feature parity by OS, collection and retention for each module, data region and subprocessors, console access and MFA, role separation and change approval, break-glass and offline policy behavior, software allowlisting exceptions, agent update channels and rollback, extension and kernel compatibility, outage recovery, incident notification, assurance reports, and offboarding. Obtain sample Windows, macOS, and Linux inventories including package version, service state, signer, tenant, and last successful check-in.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T15:48:56Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

The [ThreatLocker Mac Agent 11.3.0 release notes](https://threatlocker.kb.help/mac-agent-version-11x-release-notes/) dated **November 5, 2026** describe a peer-validation authentication change intended to prevent potential replay attacks. The note does not assign a CVE or say the issue was exploited. The [December 8 Mac release](https://threatlocker.kb.help/mac-agent-version-11x-release-notes/) also resolved a condition where a root `vmmap` command could stop the agent. Intake should check deployed Mac agent versions and configuration; do not translate these release notes into an unverified CVE count.

## Sources

- [ThreatLocker deployment guide](https://threatlocker.kb.help/deploying-threatlocker/) (First party; local agent, Windows and Mac content hosts)
- [Three-platform agent exclusions](https://threatlocker.kb.help/working-with-your-existing-antivirus/) (First party; exact process paths, services, extensions, and directories)
- [Linux installation guide](https://threatlocker.kb.help/linux-agent-installing-and-uninstalling-process/) (First party; current Linux agent identity)
- [Mac version 11 release notes](https://threatlocker.kb.help/mac-agent-version-11x-release-notes/) (First party; permissions and recent security fixes)
- [SonicWall application check](https://docs.banyansecurity.io/docs/administer-security-policies/preferred-app/) (Third party; Windows service image)
- [ThreatLocker data collection](https://threatlocker.kb.help/threatlocker-application-control-agent-data-collection/) (First party; telemetry fields)
- [ThreatLocker company history](https://www.threatlocker.com/company) (First party; founding year and product history)
- [ThreatLocker founder statement](https://www.threatlocker.com/press-release/threatlocker-ceo-danny-jenkins-receives-objs-most-influential-leader-award) (First party; U.S. origin)
- [2026 application-control white paper](https://static.threatlocker.com/whitepapers/ThreatLocker_Application%20Control_Whitepaper_2026.pdf#page=10) (First party; current iconography, headquarters, vendor-stated adoption)
- [NVD ThreatLocker CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ThreatLocker) (Third party; no exact CPE at review)
