---
title: Cisco Meraki Systems Manager Agent
slug: meraki-systems-manager-agent
vendor: Cisco Meraki
website: https://meraki.cisco.com/products/systems-manager/
summary: Windows and macOS agent that extends Cisco Meraki Systems Manager device enrollment and
  remote management.
category: rmm
supported_os:
- name: Windows
  scope: Desktop Windows Systems Manager service agent; distinct from MDM profile enrollment.
  source: https://documentation.meraki.com/Platform_Management/SM_-_Endpoint_Management/Install_and_Get_Started/Device_Enrollment/Systems_Manager_Agent_and_MDM_Profile_Enrollment
  source_party: first-party
- name: macOS
  scope: Installed Systems Manager service agent with m_agent daemon; distinct from MDM profile.
  source: https://documentation.meraki.com/Platform_Management/SM_-_Endpoint_Management/Install_and_Get_Started/Device_Enrollment/Systems_Manager_Agent_and_MDM_Profile_Enrollment
  source_party: first-party
indicators:
  binaries:
  - value: m_agent_service.exe
    role: Windows Systems Manager service process.
    source: https://documentation.meraki.com/Platform_Management/SM_-_Endpoint_Management/Troubleshooting_and_Support/Troubleshooting/Troubleshooting_SM_Clients_that_Fail_to_Check-in_to_Dashboard
    source_party: first-party
    detect: true
  paths:
  - value: C:\Program Files\Meraki\
    role: Product vendor installation root; historical and current versioned agent folders vary.
    source: https://community.cisco.com/t5/endpoint-security/endpoint-not-showing-up-in-dashboard-curl-error-58-for-url/m-p/5430369
    source_party: third-party
    detect: true
  - value: C:\ProgramData\Meraki\Systems Manager Agent\Logs\m_agent_service.log
    role: Windows agent log in versions 3.7 and later.
    source: https://documentation.meraki.com/Platform_Management/SM_-_Endpoint_Management/Troubleshooting_and_Support/Troubleshooting/Troubleshooting_SM_Clients_that_Fail_to_Check-in_to_Dashboard
    source_party: first-party
    detect: false
  domains:
  - value: cf.meraki.com
    role: Configuration fetch endpoint for macOS/Windows Systems Manager agent.
    source: https://documentation.meraki.com/Platform_Management/SM_-_Endpoint_Management/Troubleshooting_and_Support/Troubleshooting/Systems_Manager_Logging_and_Troubleshooting
    source_party: first-party
    detect: false
  certificates: []
recent_research: []
cpe:
  status: matched
  identifiers:
  - cpe:2.3:a:cisco:meraki_systems_manager:*:*:*:*:*:windows:*:*
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Meraki%20Systems%20Manager
  scope_note: The NVD dictionary lists versioned Cisco Meraki Systems Manager Windows-agent CPEs.
    The CPE family is Windows-scoped; it does not establish a macOS CPE. Its only virtual-match CVE
    was published in September 2024, outside this six-month window.
cve_snapshot:
  checked_utc: '2026-12-08T22:13:22Z'
  window_start_utc: '2026-06-08'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
updated: '2026-12-08'
updated_utc: '2026-12-08T22:18:24Z'
platform_indicators:
  macOS:
    processes:
    - value: m_agent
      role: Vendor-documented macOS Systems Manager daemon.
      source: https://documentation.meraki.com/Platform_Management/SM_-_Endpoint_Management/Troubleshooting_and_Support/Troubleshooting/Troubleshooting_SM_Clients_that_Fail_to_Check-in_to_Dashboard
      source_party: first-party
      detect: true
    paths:
    - value: /usr/sbin/m_agent
      role: Vendor-documented daemon executable path.
      source: https://documentation.meraki.com/Platform_Management/SM_-_Endpoint_Management/Troubleshooting_and_Support/Troubleshooting/Troubleshooting_SM_Clients_that_Fail_to_Check-in_to_Dashboard
      source_party: first-party
      detect: true
    - value: /var/log/m_agent.log
      role: macOS agent log.
      source: https://documentation.meraki.com/Platform_Management/SM_-_Endpoint_Management/Troubleshooting_and_Support/Troubleshooting/Troubleshooting_SM_Clients_that_Fail_to_Check-in_to_Dashboard
      source_party: first-party
      detect: false
    - value: /var/run/m_agent.pid
      role: macOS daemon pid file.
      source: https://documentation.meraki.com/Platform_Management/SM_-_Endpoint_Management/Troubleshooting_and_Support/Troubleshooting/Troubleshooting_SM_Clients_that_Fail_to_Check-in_to_Dashboard
      source_party: first-party
      detect: false
windows_process_path_guard: true
---

# Cisco Meraki Systems Manager Agent

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:cisco:meraki_systems_manager:*:*:*:*:*:windows:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Meraki%20Systems%20Manager). The NVD dictionary lists versioned Cisco Meraki Systems Manager Windows-agent CPEs. The CPE family is Windows-scoped; it does not establish a macOS CPE. Its only virtual-match CVE was published in September 2024, outside this six-month window.

## Application brief

Meraki Systems Manager is Cisco’s cloud endpoint-management service. On desktop Windows and macOS it can install a background agent in addition to an operating-system MDM enrollment profile. The agent adds software deployment and remote-desktop capabilities, so an MDM-only device must not be treated as having this executable installed. This card covers the agent, not Meraki wireless hardware or mobile-only MDM enrollment.

## Endpoint footprint

Cisco troubleshooting identifies Windows `m_agent_service.exe` and the “Meraki Systems Manager Agent” service. A 2023 Cisco Community log from a 4.0.0 install records `C:\Program Files\Meraki\Endpoint Agent 4.0.0\m_agent_service.exe`; older versions used PCC Agent or Systems Manager Agent versioned folders. Cisco shows a macOS daemon command line with `/usr/sbin/m_agent`, log `/var/log/m_agent.log`, and pid file `/var/run/m_agent.pid`. Windows versions 3.7+ log to `C:\ProgramData\Meraki\Systems Manager Agent\Logs`.

## Operating system support

- **Windows:** Desktop Windows Systems Manager service agent; distinct from MDM profile enrollment. ([source](https://documentation.meraki.com/Platform_Management/SM_-_Endpoint_Management/Install_and_Get_Started/Device_Enrollment/Systems_Manager_Agent_and_MDM_Profile_Enrollment); first-party).
- **macOS:** Installed Systems Manager service agent with m_agent daemon; distinct from MDM profile. ([source](https://documentation.meraki.com/Platform_Management/SM_-_Endpoint_Management/Install_and_Get_Started/Device_Enrollment/Systems_Manager_Agent_and_MDM_Profile_Enrollment); first-party).

## Network telemetry

[Cisco troubleshooting](https://documentation.meraki.com/Platform_Management/SM_-_Endpoint_Management/Troubleshooting_and_Support/Troubleshooting/Systems_Manager_Logging_and_Troubleshooting) identifies `cf.meraki.com` as a Systems Manager agent configuration-fetch destination. Also expect connections to the organization’s Meraki cloud tenant. Correlate outbound traffic with the installed agent process and enrollment state; a Meraki network-device control-plane flow or generic portal visit does not prove endpoint agent presence.

## Signing certificates

A historical Cisco Community report described a Windows `m_agent_service.exe` signature validation issue in an older PCC Agent build. This does not establish the signer or signature state of current builds. No current product-scoped signer subject or leaf certificate was verified; inspect an installed signed image before signer hunting.

## Company and iconography

[Cisco’s own blog](https://gblogs.cisco.com/ch-tech/new-meraki-access-points-mr36-mr46-mr56/) dates Meraki to 2006; [Cisco’s acquisition release](https://newsroom.cisco.com/c/r/newsroom/en/us/a/y2012/m12/cisco-completes-acquisition-of-meraki.html) records completion in December 2012. Meraki originated in the United States and now operates as Cisco Meraki. [Cisco’s end-of-sale FAQ](https://documentation.meraki.com/Platform_Management/SM_-_Endpoint_Management/Product_Information/FAQ:_Meraki_Systems_Manager_(SM)_End-of-Sale) confirms June 3, 2026 as the last purchase date and June 3, 2029 as the last support date. The Meraki cloud logo and Cisco Meraki wordmark belong to the publisher; they are visual branding, not endpoint telemetry.

## Analyst notes

Windows `m_agent_service.exe` has existed across multiple Meraki agent generations, with renamed versioned installation directories. Require `Meraki` product path and corroborate the service and ProgramData logs. macOS `/usr/sbin/m_agent` is the vendor-documented daemon; MDM profiles alone do not imply either process.

## TPRM intake considerations

Treat the June 2026 end-of-sale and June 2029 end-of-support as primary continuity risks. Obtain a funded MDM migration plan, policy/export mapping, replacement agent deployment test, vendor support and patch commitments through 2029, and post-support data disposition. Also ask whether agent or MDM-profile enrollment is used, remote desktop permissions, admin roles and MFA, software deployment approvals, enrollment credentials, device inventory collected, tenant residency, Apple privacy permissions, session logs and retention, incident disclosure and subprocessors.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-08 through 2026-12-08 UTC and associated with the mapped CPE family; checked 2026-12-08T22:13:22Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

No Systems Manager Agent-specific security or malware research story published in the reviewed six-month window was verified. The older NVD entry for the Windows Systems Manager agent remains relevant to installed-version review but was published outside this window.

## Sources and credits

- [Agent and MDM enrollment differences](https://documentation.meraki.com/Platform_Management/SM_-_Endpoint_Management/Install_and_Get_Started/Device_Enrollment/Systems_Manager_Agent_and_MDM_Profile_Enrollment) (first-party)
- [Windows and macOS agent troubleshooting](https://documentation.meraki.com/Platform_Management/SM_-_Endpoint_Management/Troubleshooting_and_Support/Troubleshooting/Troubleshooting_SM_Clients_that_Fail_to_Check-in_to_Dashboard) (first-party)
- [Agent configuration-fetch troubleshooting](https://documentation.meraki.com/Platform_Management/SM_-_Endpoint_Management/Troubleshooting_and_Support/Troubleshooting/Systems_Manager_Logging_and_Troubleshooting) (first-party)
- [Version 4.0 Windows service self-path observation](https://community.cisco.com/t5/endpoint-security/endpoint-not-showing-up-in-dashboard-curl-error-58-for-url/m-p/5430369) (third-party)
- [Meraki founding year](https://gblogs.cisco.com/ch-tech/new-meraki-access-points-mr36-mr46-mr56/) (first-party)
- [Cisco acquisition of Meraki](https://newsroom.cisco.com/c/r/newsroom/en/us/a/y2012/m12/cisco-completes-acquisition-of-meraki.html) (first-party)
- [Systems Manager end-of-sale and support dates](https://documentation.meraki.com/Platform_Management/SM_-_Endpoint_Management/Product_Information/FAQ:_Meraki_Systems_Manager_(SM)_End-of-Sale) (first-party)
