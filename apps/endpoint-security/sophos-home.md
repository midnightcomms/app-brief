---
title: Sophos Home
slug: sophos-home
category: endpoint-security
summary: Consumer antivirus and web protection for Windows and macOS, managed through a household dashboard.
vendor: Sophos
website: https://home.sophos.com/
updated: '2026-12-10'
updated_utc: '2026-12-10T16:12:34Z'
supported_os:
- name: Windows
  scope: Sophos Home Free or Premium desktop agent; Premium can add exploit and ransomware protection components.
  source: https://support.home.sophos.com/hc/en-us/articles/115005339243-Sophos-Home-system-requirements
  source_party: first-party
- name: macOS
  scope: Sophos Home for Mac; the Mac component set differs from Windows and had a separate 2026 security update.
  source: https://support.home.sophos.com/hc/en-us/articles/115005339243-Sophos-Home-system-requirements
  source_party: first-party
indicators:
  binaries:
  - value: SophosUI.exe
    role: Sophos Home Windows tray/UI process; can be absent when no user session is active, so corroborate services and package identity.
    source: https://www.bleepingcomputer.com/forums/t/816032/i-need-some-help-removing-a-infostealer/
    source_party: third-party
  paths:
  - value: 'C:\Program Files (x86)\Sophos\Sophos Home\'
    role: Sophos Home Windows UI installation folder observed in a recent endpoint log; not the Sophos Central business path.
    source: https://www.bleepingcomputer.com/forums/t/816032/i-need-some-help-removing-a-infostealer/
    source_party: third-party
  domains: []
  certificates: []
windows_process_path_guard: true
platform_indicators:
  macOS:
    processes:
    - value: SophosScanD
      role: Sophos Mac scanning extension shared with Sophos Endpoint; context only, not a Home SKU presence detector.
      source: https://support.home.sophos.com/hc/en-us/articles/30033502512276-Support-for-macOS-15-Sequoia
      source_party: first-party
      detect: false
    paths:
    - value: /Applications/Sophos/Sophos Scan.app/Contents/MacOS/
      role: Sophos Mac scan extension directory shared with Sophos Endpoint; context only until Home package identity is established.
      source: https://support.home.sophos.com/hc/en-us/articles/360059210791-macOS-Troubleshooting-installation-upgrade-issues
      source_party: first-party
      detect: false
recent_research:
- title: Resolved local privilege escalation in Sophos Endpoint and Sophos Home for macOS
  url: https://www.sophos.com/en-us/security-advisories/sophos-sa-20260806-ep-macos-lpe
  published_utc: '2026-08-06'
  scope_note: Sophos Home for macOS 10.11.5 and earlier; fixed in 10.11.6; distinct from Sophos Central agent versions.
---

# Sophos Home

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Sophos%20Home). Historical Sophos Anti-Virus for Sophos Home CPE records do not identify current Home Windows and macOS builds together; the linked 2026 publisher advisory names the affected Mac component directly.

## Application brief

[Sophos Home](https://home.sophos.com/) is a household endpoint security product that provides malware, web and ransomware protection with a web dashboard for family devices; Premium adds feature and device-count allowances. Its [2026 Windows documentation](https://support.home.sophos.com/hc/en-us/articles/360039617192-You-are-not-protected-Service-Failure-Sophos-Home-is-experiencing-problems) lists services including Sophos File Scanner, Sophos MCS Agent and Client, Sophos System Protection and, for Premium, HitmanPro.Alert. These are installed Home components, but several service names overlap Sophos business agents. The centrally managed Sophos Intercept X/Endpoint product has a separate card.

## Endpoint footprint

**Windows:** A [recent product-labeled endpoint log](https://www.bleepingcomputer.com/forums/t/816032/i-need-some-help-removing-a-infostealer/) records the `Sophos Home UI` startup entry pointing to `C:\Program Files (x86)\Sophos\Sophos Home\SophosUI.exe`, with Sophos Ltd publisher attribution. The [vendor's service-failure guide](https://support.home.sophos.com/hc/en-us/articles/360039617192-You-are-not-protected-Service-Failure-Sophos-Home-is-experiencing-problems) is first-party confirmation of the current Home service family. `SophosUI.exe` is a session/UI lead, not proof of running protection; check those services and the installed Home package.

**macOS:** [Sophos Home's 2026 Sequoia guidance](https://support.home.sophos.com/hc/en-us/articles/30033502512276-Support-for-macOS-15-Sequoia) names `SophosScanD` among the product's Mac processes. Its [installation troubleshooting guide](https://support.home.sophos.com/hc/en-us/articles/360059210791-macOS-Troubleshooting-installation-upgrade-issues) locates the scanning extension in `/Applications/Sophos/Sophos Scan.app/Contents/MacOS/`. The same name and directory occur in Sophos Endpoint, so both are context-only and cannot establish the Home subscription. Confirm the Home package, account and version. The [August 2026 advisory](https://www.sophos.com/en-us/security-advisories/sophos-sa-20260806-ep-macos-lpe) names Home for Mac and its fixed version 10.11.6.

## Operating system support

The [vendor's current requirements](https://support.home.sophos.com/hc/en-us/articles/115005339243-Sophos-Home-system-requirements) list Windows and macOS and explicitly say Sophos Home does not support Linux or ChromeOS. Mobile protection is a separate Intercept X for Mobile app rather than a Sophos Home desktop agent.

## Network telemetry

Sophos Home uses its web dashboard and update services; [Sophos describes](https://support.home.sophos.com/hc/en-us/articles/39333680333716-Component-Sophos-System-Protection-SSP) the Windows System Protection component's SXL4 lookups over HTTPS. No fixed Home-agent-only hostname was verified. Correlate signed Home components and services with outbound events and account/tenant configuration; a visit to home.sophos.com cannot prove installation.

## Signing certificates

The [endpoint log](https://www.bleepingcomputer.com/forums/t/816032/i-need-some-help-removing-a-infostealer/) attributes its Windows `SophosUI.exe` to **Sophos Ltd / Sophos Limited**. The log is a third-party product-scoped observation, not a verified current leaf certificate. No serial, fingerprint, expiry, or Mac signing team was established; validate the local Authenticode or Apple signing chain before trust policy.

## Company and iconography

A [Sophos hosted company event](https://events.sophos.com/jumpstart-your-success-with-sophos-july-2025/) says Sophos has operated since **1985**; [Sophos's legal information](https://www.sophos.com/en-us/legal/sophos-company-information) identifies its UK company and Abingdon address. The official Home site uses the Sophos shield mark. The household dashboard and Sophos Central business administration are separate procurement, data-flow and licensing contexts.

## Analyst notes

The UI process may disappear in headless or logged-out sessions. A service failure can leave installed files without active protection. Verify Windows Security registration, Sophos Home account and health, updates, exclusions, and Mac extension permissions before treating an installed agent as effective. Separate Home from Intercept X using display name and dashboard tenant.

## TPRM intake considerations

**Potential risk:** privileged file and browser inspection, cloud reputation lookups, family-account administration and Mac system extensions. **Intake evidence:** request the Home Free/Premium edition, permitted use on corporate devices, dashboard administrator roles and MFA, malware sample and URL telemetry terms, retention and region, subprocessors, update and incident process, exceptions, uninstall/deletion, and interaction with existing business EDR. The Mac 2026 advisory makes version reporting important in intake.

## CVEs published in the past six months

**Publisher advisory CVEs: at least 1.** The publisher's linked advisories assign these CVE IDs in the 2026-06-10 through 2026-12-10 UTC publication window; checked 2026-12-10T15:46:24Z. This list comes from product-scoped publisher advisories rather than a complete NVD CPE association; scores and affected versions come from the advisory when available. Verify the installed version before treating an endpoint as vulnerable. This is a minimum observed list.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-18367](https://www.sophos.com/en-us/security-advisories/sophos-sa-20260806-ep-macos-lpe) | 2026-08-06 | Local privilege escalation in Sophos Home for macOS before 10.11.6 could let a local user execute arbitrary code as root; enterprise Endpoint for Mac is separately affected. [Vendor confirmation](https://www.sophos.com/en-us/security-advisories/sophos-sa-20260806-ep-macos-lpe) | 9.3 (v3.1, CRITICAL) |

## Threat intelligence and security research

- [Resolved local privilege escalation in Sophos Endpoint and Sophos Home for macOS](https://www.sophos.com/en-us/security-advisories/sophos-sa-20260806-ep-macos-lpe) — 2026-08-06; vendor advisory for CVE-2026-18367 with explicit Home version scope.

## Sources

- [Sophos Home product](https://home.sophos.com/) (First Party)
- [Sophos Home OS requirements](https://support.home.sophos.com/hc/en-us/articles/115005339243-Sophos-Home-system-requirements) (First Party)
- [Sophos Home Windows service inventory](https://support.home.sophos.com/hc/en-us/articles/360039617192-You-are-not-protected-Service-Failure-Sophos-Home-is-experiencing-problems) (First Party)
- [Sophos Home Windows UI process observation](https://www.bleepingcomputer.com/forums/t/816032/i-need-some-help-removing-a-infostealer/) (Third Party)
- [Sophos Home Mac processes](https://support.home.sophos.com/hc/en-us/articles/30033502512276-Support-for-macOS-15-Sequoia) (First Party)
- [Sophos Home Mac scan extension path](https://support.home.sophos.com/hc/en-us/articles/360059210791-macOS-Troubleshooting-installation-upgrade-issues) (First Party)
- [Sophos Home Mac CVE advisory](https://www.sophos.com/en-us/security-advisories/sophos-sa-20260806-ep-macos-lpe) (First Party)
- [AV-Comparatives 2026 Windows consumer cohort](https://av-comparatives.org/tests/real-world-protection-test-july-october-2026/) (Third Party)
