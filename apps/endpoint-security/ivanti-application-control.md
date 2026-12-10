---
title: Ivanti Application Control
slug: ivanti-application-control
category: endpoint-security
summary: Windows Application Control agent for process, application, and privilege policy enforcement.
vendor: Ivanti
website: https://www.ivanti.com/products/application-control
supported_os:
- name: Windows
  scope: Application Control 2026 agent as a Windows MSI service with filter drivers; includes x64 and ARM builds.
  source: https://help.ivanti.com/ap/help/en_US/am/2026/Content/Application_Manager/Whatsnew.htm
  source_party: first-party
indicators:
  binaries:
  - value: AMAgent.exe
    role: Windows Application Control agent service image
    source: https://help.ivanti.com/ap/LegacyPDFs/UWM/AppSense%20DesktopNow%2010.0%20Install%20and%20Configure%20Guide.pdf
    source_party: first-party
  paths:
  - value: C:\Program Files\AppSense\Application Manager\Agent\AMAgent.exe
    role: Observed Ivanti Application Control image path through 2023.1; verify current install location
    source: https://www.processchecker.com/file/AmAgent.exe.html
    source_party: third-party
  - value: C:\ProgramData\AppSense\Application Manager\Configuration
    role: Local policy configuration; context only
    source: https://help.ivanti.com/ap/help/en_US/am/2026/Content/Application_Manager/Configuration.htm
    source_party: first-party
    detect: false
  domains: []
  certificates: []
windows_process_path_guard: true
recent_research: []
updated: '2026-12-10'
updated_utc: '2026-12-10T15:55:48Z'
---

# Ivanti Application Control

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Ivanti%20Application%20Control). Historical NVD CPE rows exist for named 2023.x Application Control versions, but a current version-agnostic product CPE was not independently confirmed in the accessible NVD dictionary. No six-month count is asserted.

## Application brief

[Ivanti Application Control](https://www.ivanti.com/products/application-control) installs a Windows endpoint agent to evaluate execution against local policy. [Current architecture documentation](https://help.ivanti.com/ap/help/en_US/am/2026/Content/Application_Manager/Product_Architecture.htm) describes the Windows service, file-system filter driver, kernel driver, hooks, browser extensions, and local MSI configuration. This product is distinct from the Application Control module of Ivanti Endpoint Security and from Ivanti Application Control for Linux; neither is inferred from this Windows agent.

## Endpoint footprint

An [Ivanti installation guide](https://help.ivanti.com/ap/LegacyPDFs/UWM/AppSense%20DesktopNow%2010.0%20Install%20and%20Configure%20Guide.pdf) names the running `AMAgent.exe` process. [Independent file observations](https://www.processchecker.com/file/AmAgent.exe.html) place Ivanti Application Control builds through 2023.1 at `C:\Program Files\AppSense\Application Manager\Agent\AMAgent.exe`. The [2026 product guide](https://help.ivanti.com/ap/help/en_US/am/2026/Content/Application_Manager/Whatsnew.htm) confirms a current Windows MSI agent and default-install-location changes, but does not print the full current executable path. Treat the legacy path as a version-scoped detector and request a 2026 installer manifest before generalizing. The [configuration guide](https://help.ivanti.com/ap/help/en_US/am/2026/Content/Application_Manager/Configuration.htm) identifies the `C:\ProgramData\AppSense\Application Manager\Configuration` policy tree; it is contextual because a stale policy file can outlive the running agent.

## Network telemetry

The [architecture guide](https://help.ivanti.com/ap/help/en_US/am/2026/Content/Application_Manager/Product_Architecture.htm) says policy configurations can be distributed by the organization's deployment system or Management Center and continue working offline. Thus there is no universal Application Control cloud hostname or continuous network session. Check the configured management/deployment service, MSI distribution, policy update event, and agent process rather than searching all `ivanti.com` traffic.

## Signing certificates

No current Authenticode signer subject, serial, SHA-256 fingerprint, or issuing chain was verified for a 2026 Application Control agent. A file-version vendor string in a third-party process catalog is not equivalent to a verified signature. Collect signature metadata from the deployed MSI and `AMAgent.exe` before creating signer-only hunts.

## Company and iconography

[Ivanti's merger announcement](https://www.ivanti.com/en-gb/company/press-releases/2017/landesk-and-heat-are-now-ivanti) dates the Ivanti corporate name to January 2017, when LANDESK and HEAT combined in the United States. AppSense branding remains in the agent folder despite the Ivanti product name. The [current product page](https://www.ivanti.com/products/application-control) gives the modern logo; endpoint operation is a Windows service and may not have a unique desktop icon.

## Analyst notes

`AMAgent.exe` also occurs in Automox and AhnLab environments, as the [independent image list](https://www.processchecker.com/file/AmAgent.exe.html) shows. Always combine the filename with the AppSense Application Manager folder, installed product name, and validated signer. The vendor's 2026 documentation describes Windows; no macOS or Linux support is claimed for this specific product. A distinct Ivanti Linux control product warrants a separate identity review.

## TPRM intake considerations

**Potential risk.** Application Control uses kernel and file-system components at the execution boundary; policy errors can block business software or permit an unsafe executable. Management Center and the software distribution channel affect endpoint integrity.

**Questions and evidence to request.** Confirm current agent and driver versions, signed installer manifest, policy ownership and approval, emergency exceptions, offline/fail-open behavior, browser extension inventory, Management Center architecture, role/MFA controls, event retention, update cadence, support access, rollback, and security advisory process.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T15:55:48Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific security or malware story was verified in the six-month review window. Recheck current advisories before relying on this inventory.
