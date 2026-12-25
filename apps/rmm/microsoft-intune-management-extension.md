---
title: Microsoft Intune Management Extension
slug: microsoft-intune-management-extension
summary: Windows device-management service that receives Intune app, script, remediation, and policy assignments.
vendor: Microsoft
website: https://learn.microsoft.com/en-us/intune/device-management/tools/management-extension-windows
category: rmm
updated: '2026-12-25'
updated_utc: '2026-12-25T16:43:13Z'
supported_os:
- name: Windows
  scope: The Intune Management Extension service installs automatically on eligible Intune-managed Windows devices
    when a supported assignment requires it; this is separate from other Intune platform agents.
  source: https://learn.microsoft.com/en-us/intune/device-management/tools/management-extension-windows
  source_party: first-party
indicators:
  binaries:
  - value: Microsoft.Management.Services.IntuneWindowsAgent.exe
    role: Windows service image; Microsoft documents the installed configuration file beside this executable.
    source: https://learn.microsoft.com/en-us/intune/device-management/tools/management-extension-windows
    source_party: first-party
  - value: AgentExecutor.exe
    role: Helper that executes assigned PowerShell scripts; its presence alone is not proof of active Intune enrollment.
    source: https://www.techtarget.com/news/Using-the-Intune-management-extension-for-PowerShell-scripts/848123/
    source_party: third-party
    detect: false
  paths:
  - value: C:\Program Files (x86)\Microsoft Intune Management Extension\Microsoft.Management.Services.IntuneWindowsAgent.exe
    role: Windows service executable path supported by Microsoft installation documentation and independent troubleshooting.
    source: https://www.prajwaldesai.com/microsoft-intune-management-extension-logs/
    source_party: third-party
  - value: C:\ProgramData\Microsoft\IntuneManagementExtension\Logs\
    role: Intune Management Extension logs, including agent check-ins and script execution; data, not an executable path.
    source: https://learn.microsoft.com/en-us/intune/device-management/tools/management-extension-windows
    source_party: first-party
    detect: false
  - value: C:\Windows\IMECache\
    role: Workload content cache shared by IME assignments; package-specific files inside are not the IME binary.
    source: https://learn.microsoft.com/en-us/intune/app-management/deployment/troubleshoot-win32
    source_party: first-party
    detect: false
  domains:
  - value: imeswda-afd-primary.manage.microsoft.com
    role: North America IME service endpoint example; tenant region and service role must be confirmed before use.
    source: https://learn.microsoft.com/en-us/intune/fundamentals/endpoints
    source_party: first-party
    detect: false
  certificates: []
recent_research: []
cpe:
  status: matched
  identifiers:
  - cpe:2.3:a:microsoft:intune_management_extension:-:*:*:*:*:*:*:*
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Intune%20Management%20Extension
  scope_note: NVD has an exact Intune Management Extension product CPE. Historical 2021 CVEs are version-scoped
    and do not establish a current Windows agent vulnerability.
cve_snapshot:
  checked_utc: '2026-12-07T16:57:56Z'
  window_start_utc: '2026-06-07'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
  count_status: unknown
  count_note: The product-scoped NVD CVE API request returned HTTP 404 during this review, so the complete six-month count was not verified.
windows_process_path_guard: true
---

# Microsoft Intune Management Extension

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:microsoft:intune_management_extension:-:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Intune%20Management%20Extension). NVD has an exact Intune Management Extension product CPE. Historical 2021 CVEs are version-scoped and do not establish a current Windows agent vulnerability.

## Application brief

Microsoft Intune Management Extension (IME) is a Windows service that supplements MDM enrollment. It retrieves and applies assigned Win32 apps, PowerShell scripts, remediation scripts, custom compliance tasks, and other workloads. Microsoft says the service installs automatically when applicable assignments reach a managed Windows device and checks in independently of the standard MDM channel. It can run workloads with elevated local privileges, so process presence is a fleet-management lead, not evidence that a particular script was authorized or executed. [Microsoft's IME documentation](https://learn.microsoft.com/en-us/intune/device-management/tools/management-extension-windows) distinguishes the service from the Intune admin console and Company Portal.

## Endpoint footprint

**Windows processes and executables**

- Microsoft.Management.Services.IntuneWindowsAgent.exe — Intune Management Extension service image. ([first party](https://learn.microsoft.com/en-us/intune/device-management/tools/management-extension-windows)).
- AgentExecutor.exe — script-execution helper; context only because it is a workload child rather than the persistent service. ([third party](https://www.techtarget.com/news/Using-the-Intune-management-extension-for-PowerShell-scripts/848123/)).

**Windows folders and paths**

- C:\Program Files (x86)\Microsoft Intune Management Extension\Microsoft.Management.Services.IntuneWindowsAgent.exe — installed service image; use with the process name for a Windows presence hunt. ([third party](https://www.prajwaldesai.com/microsoft-intune-management-extension-logs/)).
- C:\ProgramData\Microsoft\IntuneManagementExtension\Logs\ — check-in, app-workload, and script logs; context only. ([first party](https://learn.microsoft.com/en-us/intune/device-management/tools/management-extension-windows)).
- C:\Windows\IMECache\ — assigned content cache, not an IME executable; context only. ([first party](https://learn.microsoft.com/en-us/intune/app-management/deployment/troubleshoot-win32)).

The Windows process hunt is path guarded. Confirm the service ImagePath, device enrollment, tenant identity, and recent IME logs before treating a hit as an active management relationship. The service is not the same as every Microsoft Intune client or the cloud admin portal.

## Operating system support

- **Windows:** This specific Management Extension runs on enrolled Windows devices with qualifying assignments. ([first party](https://learn.microsoft.com/en-us/intune/device-management/tools/management-extension-windows)).

Intune manages macOS and Linux through different platform components. No macOS or Linux process or folder is attributed to this Windows extension.

## Network telemetry

Microsoft publishes a region-dependent [Intune endpoint list](https://learn.microsoft.com/en-us/intune/fundamentals/endpoints). The North America IME hostname below is a tenant-region example, not a universal or product-exclusive beacon. Validate destination, TLS, device identity, and tenant region against the organization before using it in a hunt.

**Reviewed hostname leads**

- imeswda-afd-primary.manage.microsoft.com — North America IME service example; context only, not an emitted network detection. ([first party](https://learn.microsoft.com/en-us/intune/fundamentals/endpoints)).

## Signing certificates

Microsoft's App Control managed-installer example includes a publisher rule for the IME executable under **Microsoft Corporation**. This supports the signer name for the cited file version; it does not pin a current leaf certificate serial or fingerprint. Verify the deployed binary's Authenticode chain. ([first party](https://learn.microsoft.com/en-us/windows/security/application-security/application-control/app-control-for-business/design/configure-authorized-apps-deployed-with-a-managed-installer)).

## Company and iconography

Microsoft was founded in 1975 in the United States. The Intune product uses Microsoft's Intune wordmark and endpoint-management branding; this extension has no separately verified corporate origin. The founding fact comes from [Microsoft's company facts](https://news.microsoft.com/facts-about-microsoft/), while the [Intune documentation](https://learn.microsoft.com/en-us/intune/device-management/tools/management-extension-windows) establishes the product relationship. No icon filename is used as an endpoint indicator.

## Analyst notes

Correlate the IME process with the IntuneManagementExtension service, enrollment state, tenant, assigned app or script, and logs. AgentExecutor.exe and IMECache may appear during legitimate deployments; use parent process, command line, timing, and policy assignment to distinguish routine management from misuse. Absence of IME does not imply the device is unmanaged because the extension installs only for qualifying workloads.

## TPRM intake considerations

Request the Intune tenant's RBAC and MFA model, approval and audit controls for remote scripts and app deployment, service principal lifecycle, device enrollment and offboarding procedures, signed-update verification, data residency, log export, and retention. Confirm whether administrators can deliver arbitrary code to endpoints, what approval gates protect that capability, and how the organization responds to compromised management credentials.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-25 through 2026-12-25 UTC and associated with the mapped CPE family; checked 2026-12-25T16:29:28Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

No product-specific security or malware research story about this Windows extension published in the past six months was verified for this review. General Intune or Microsoft abuse stories should not be attributed to the extension without the executable or service being in scope.

## Sources and credits

- [Microsoft Intune Management Extension guide](https://learn.microsoft.com/en-us/intune/device-management/tools/management-extension-windows) (first party; service lifecycle, OS scope, logs, and workload behavior)
- [Microsoft Intune network endpoints](https://learn.microsoft.com/en-us/intune/fundamentals/endpoints) (first party; tenant-region network scope)
- [Microsoft App Control managed-installer publisher example](https://learn.microsoft.com/en-us/windows/security/application-security/application-control/app-control-for-business/design/configure-authorized-apps-deployed-with-a-managed-installer) (first party; product-scoped signer observation)
- [IME executable and log-path walkthrough](https://www.prajwaldesai.com/microsoft-intune-management-extension-logs/) (third party; installed path corroboration)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Intune%20Management%20Extension) (third party; product mapping)
