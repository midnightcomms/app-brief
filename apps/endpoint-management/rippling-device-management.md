---
title: Rippling Device Management
slug: rippling-device-management
vendor: Rippling
website: https://www.rippling.com/products/it/device-management
summary: Workforce-linked device management for enrolled Windows and macOS computers, including software and policy deployment.
category: endpoint-management
updated: '2026-12-08'
updated_utc: '2026-12-08T22:18:24Z'
supported_os:
- name: Windows
  scope: Rippling Agent for managed Windows desktops; the publisher lists Windows 11 Pro, Enterprise, and Education in current guidance.
  source: https://www.rippling.com/products/it/device-management
  source_party: first-party
- name: macOS
  scope: Rippling Agent and Apple MDM for managed Macs; the current native executable and installation path were not verified.
  source: https://www.rippling.com/products/it/device-management
  source_party: first-party
indicators:
  binaries:
  - value: daemon.exe
    role: Windows Rippling management agent observed by Huntress in a 2026 incident; generic basename requires the Rippling directory path.
    source: https://www.huntress.com/blog/attackers-turn-mdm-into-remote-access
    source_party: third-party
  paths:
  - value: C:\Rippling\daemon.exe
    role: Windows Rippling management agent full path observed by Huntress; installation variant may change.
    source: https://www.huntress.com/blog/attackers-turn-mdm-into-remote-access
    source_party: third-party
  domains: []
  certificates: []
windows_process_path_guard: true
platform_indicators:
  macOS:
    processes: []
    paths: []
recent_research:
- title: 'Managed for Malice: How Attackers Turn MDM into Remote Access'
  url: https://www.huntress.com/blog/attackers-turn-mdm-into-remote-access
  published_utc: '2026-10-28'
  scope_note: Huntress observed unauthorized enrollment into an attacker-controlled Rippling tenant and later rogue ScreenConnect deployment. It did not report a vulnerability in Rippling.
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Rippling%20Device%20Management
  scope_note: The NVD CPE API was inaccessible during this review. An exact agent CPE and product-specific six-month CVE count were not established.
cve_snapshot:
  checked_utc: '2026-12-08T22:11:37Z'
  window_start_utc: '2026-06-08'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
---

# Rippling Device Management

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Rippling%20Device%20Management). The NVD CPE API was inaccessible during this review. No exact agent CPE or product-specific six-month CVE count was verified.

## Application brief

[Rippling Device Management](https://www.rippling.com/products/it/device-management) enrolls Apple and Windows computers against a workforce record so administrators can apply software, OS updates, encryption and password policies, and remote lock or wipe actions through one console. The publisher describes an installed **Rippling Agent** for both desktop platforms. Its [device-management technical brief](https://go.rippling.com/rs/345-FHM-674/images/Rippling-Device-Management.pdf) says the Mac agent is launched by LaunchDaemons and the Windows agent by Task Scheduler. This is a privileged management channel, not an indicator that remote desktop is active on every enrolled device.

## Endpoint footprint

[Huntress observed](https://www.huntress.com/blog/attackers-turn-mdm-into-remote-access) the Windows agent installed with SYSTEM permissions as `C:\Rippling\daemon.exe` after an unauthorized device enrollment. The generic `daemon.exe` basename is useful only with the product directory and enrollment record. Huntress also saw an MSI staged under `C:\Windows\System32\config\systemprofile\AppData\Local\mdm\`, but that shared Windows enrollment staging path is not a Rippling-specific indicator and is excluded from detection templates. The publisher confirms Mac agent support; a current Mac executable basename or stable path was not verified, so no Mac process hunt is generated.

## Operating system support

- **Windows:** Rippling Agent for managed PCs; current [publisher product guidance](https://www.rippling.com/products/it/device-management) covers Windows desktops.
- **macOS:** Rippling Agent for managed Macs and Apple MDM enrollment; [publisher technical brief](https://go.rippling.com/rs/345-FHM-674/images/Rippling-Device-Management.pdf) describes LaunchDaemon persistence. Exact Mac agent process and path require local package validation.

## Network telemetry

The agent communicates with the organization's Rippling management tenant for enrollment and tasks. The [publisher product page](https://www.rippling.com/products/it/device-management) does not publish a universal agent relay hostname or fixed network port suitable for product-specific detection. `rippling.com` is a business website and tenant entry point, not proof of an installed agent. Record the enrolled tenant and correlate process-originated outbound traffic with that approved tenancy rather than treating all Rippling web traffic as endpoint management.

## Signing certificates

No product-specific Windows Authenticode signer, leaf certificate fingerprint, or macOS Developer ID was independently verified for a current Rippling Agent release. The company's name is a business identity, not evidence of the signer on `daemon.exe`. Inspect a local package and installed process signature before using signer-based policy.

## Company and iconography

[Rippling's company page](https://www.rippling.com/company/about) places the company in San Francisco, United States. [Y Combinator's company profile](https://www.ycombinator.com/companies/rippling) dates its founding to **2016** (third party). Rippling markets HR, IT, finance, and identity products under one brand; its [device-management page](https://www.rippling.com/products/it/device-management) shows a stylized triple-R app icon on a yellow square. This icon is visual product context, not a binary signing attribute, and no image is copied into the catalog.

## Analyst notes

[Huntress documented](https://www.huntress.com/blog/attackers-turn-mdm-into-remote-access) a 2026 case where a deceptive link enrolled a Windows computer into an attacker-controlled Rippling tenant; the operator subsequently deployed rogue ScreenConnect as SYSTEM. Huntress stated this was misuse of legitimate MDM, not a Rippling software flaw. The decisive question for a presence hit is whether the endpoint belongs to the organization's authorized tenant. A removed remote-support client can be reinstalled while the unauthorized management agent remains.

## TPRM intake considerations

Ask how Rippling's HR identity record maps to device ownership and administrative roles; review MFA, conditional access, enrollment approval, tenant separation, remote lock and wipe safeguards, software deployment authorization, script execution, audit retention and export, data residency, subprocessors, update signing, incident notice, and offboarding. Confirm whether payroll or employee data shares a control plane or administrators with device management. Require a tested process for revoking an unauthorized enrollment and preventing redeployment of a removed remote-access tool.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-08 through 2026-12-08 UTC; checked 2026-12-08T22:11:37Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [Managed for Malice: How Attackers Turn MDM into Remote Access](https://www.huntress.com/blog/attackers-turn-mdm-into-remote-access) — Huntress, 2026-10-28. Unauthorized Rippling tenant enrollment preceded deployment of rogue ScreenConnect; no product vulnerability was alleged.

## Sources and credits

- [Rippling Device Management product and supported desktop platforms](https://www.rippling.com/products/it/device-management) (First party)
- [Rippling Device Management technical brief](https://go.rippling.com/rs/345-FHM-674/images/Rippling-Device-Management.pdf) (First party)
- [Rippling company information](https://www.rippling.com/company/about) (First party)
- [Y Combinator Rippling company profile](https://www.ycombinator.com/companies/rippling) (Third party)
- [Huntress MDM abuse incident and Windows agent path](https://www.huntress.com/blog/attackers-turn-mdm-into-remote-access) (Third party)
