---
title: Acronis Cyber Platform
slug: acronis-cyber-platform
category: rmm
summary: Cloud cyber protection and endpoint management platform with Acronis Windows agents.
vendor: Acronis
website: https://www.acronis.com/en-us/products/cloud/cyber-protect/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:17:58Z'
supported_os:
  - name: Windows
    scope: "Cyber Protection agent for supported Windows client and Server releases; Windows on ARM has a separate agent with feature limits."
    source: https://www.acronis.com/en/support/documentation/CyberProtectionService/supported-operating-systems-and-environments.html
  - name: macOS
    scope: "Agent for Mac on macOS 13, 14, 15, 26, and 27; protection capabilities vary by version."
    source: https://www.acronis.com/en/support/documentation/CyberProtectionService/supported-operating-systems-and-environments.html
    source_party: first-party
  - name: Linux
    scope: "Agent for Linux on supported distributions and kernels; backup and security feature matrices differ."
    source: https://www.acronis.com/en/support/documentation/CyberProtectionService/supported-operating-systems-and-environments.html
  - name: iOS / iPadOS
    scope: "Separate Acronis Cyber Protect mobile backup app for iOS 17 through 26; it is not the desktop protection agent."
    source: https://www.acronis.com/en/support/documentation/CyberProtectionService/protecting-mobile-devices.html
  - name: Android
    scope: "Separate Acronis Cyber Protect mobile backup app for Android 12 through 16; it is not the desktop protection agent."
    source: https://www.acronis.com/en/support/documentation/CyberProtectionService/protecting-mobile-devices.html
indicators:
  binaries:
    - value: aakore.exe
      role: Agent communication component
      source: https://care.acronis.com/s/article/Acronis-Cyber-Protect-Cloud-Windows-services-and-processes?language=en_US
    - value: adp-agent.exe
      role: Vulnerability assessment and patch-management component
      source: https://care.acronis.com/s/article/Acronis-Cyber-Protect-Cloud-Windows-services-and-processes?language=en_US
    - value: mms.exe
      role: Backup and recovery component shared across Acronis products
      detect: false
      source: https://care.acronis.com/s/article/Acronis-Cyber-Protect-Cloud-Windows-services-and-processes?language=en_US
    - value: cyber-scripting-executor.exe
      role: Optional remote scripting component
      detect: false
      source: https://care.acronis.com/s/article/Acronis-Cyber-Protect-Cloud-Windows-services-and-processes?language=en_US
    - value: mi-monitoring.exe
      role: Optional monitoring component
      detect: false
      source: https://care.acronis.com/s/article/Acronis-Cyber-Protect-Cloud-Windows-services-and-processes?language=en_US
    - value: sh-inventory.exe
      role: Optional software and hardware inventory component
      detect: false
      source: https://care.acronis.com/s/article/Acronis-Cyber-Protect-Cloud-Windows-services-and-processes?language=en_US
    - value: remote-shell-agent.exe
      role: Optional remote shell component
      detect: false
      source: https://care.acronis.com/s/article/Acronis-Cyber-Protect-Cloud-Windows-services-and-processes?language=en_US
    - value: cyber-desktop-service.exe
      role: Optional remote desktop component
      detect: false
      source: https://care.acronis.com/s/article/Acronis-Cyber-Protect-Cloud-Windows-services-and-processes?language=en_US
  paths:
    - value: C:\Program Files\BackupClient\
      role: Documented default installation directory; configurable
      source: https://dl.acronis.com/u/pdf/CyberProtectionService_userguide_en-US.pdf
  domains:
    - value: dl.managed-protection.com
      role: Agent download service
      detect: false
      source: https://care.acronis.com/s/article/47189-Acronis-Cyber-Protect-Cloud-access-ports-and-hostnames?language=en_US
    - value: cloud.acronis.com
      role: Cloud portal, not a stable agent endpoint
      detect: false
      source: https://care.acronis.com/s/article/47189-Acronis-Cyber-Protect-Cloud-access-ports-and-hostnames?language=en_US
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: RegisterAgent
      role: Manual registration utility invoked by the vendor's macOS command;
        not the persistent protection agent, so context only
      source: https://www.acronis.com/en/support/documentation/CyberProtectionService/passwords-special-characters-blank-spaces.html
      source_party: first-party
      detect: false
    - value: aakore
      role: Agent core executable identified by a third-party Intune permission
        profile; its launchd service is named by Acronis, but current image scope
        was not independently checked
      source: https://www.reddit.com/r/Intune/comments/1g623s1/help_with_macos_system_extension_pppc_failing/
      source_party: third-party
      detect: false
    - value: cyber-protect-service
      role: Protection service observed in a third-party macOS permission profile;
        module and version scope vary, so context only
      source: https://www.reddit.com/r/Intune/comments/1g623s1/help_with_macos_system_extension_pppc_failing/
      source_party: third-party
      detect: false
    paths:
    - value: /Library/Application Support/BackupClient/Acronis/RegisterAgentTool/RegisterAgent
      role: Mac manual-registration executable; utility context only
      source: https://www.acronis.com/en/support/documentation/CyberProtectionService/passwords-special-characters-blank-spaces.html
      source_party: first-party
      detect: false
    - value: /Library/Application Support/Acronis/Agent/etc/aakore.yaml
      role: Cloud agent core configuration file documented for macOS; data context
        only, not an executable
      source: https://www.acronis.com/en/support/documentation/CyberProtectionService/proxy-server-settings.html
      source_party: first-party
      detect: false
    - value: /Library/Application Support/Acronis/Agent/aakore
      role: Agent core executable path in a third-party Intune permission profile;
        historical context pending current package verification
      source: https://www.reddit.com/r/Intune/comments/1g623s1/help_with_macos_system_extension_pppc_failing/
      source_party: third-party
      detect: false
    - value: /Library/Application Support/Acronis/CyberProtectionService/cyber-protect-service
      role: Protection module executable path in the same Intune profile; context
        only because the module may be disabled or absent
      source: https://www.reddit.com/r/Intune/comments/1g623s1/help_with_macos_system_extension_pppc_failing/
      source_party: third-party
      detect: false
recent_research: []
---

# Acronis Cyber Platform

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:acronis:cyber_protect_cloud_agent:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Acronis+Cyber+Protect). NVD names the managed endpoint component Cyber Protect Cloud Agent; standalone Cyber Protect and Home Office products are excluded.

## Application brief

Acronis Cyber Platform combines backup and recovery, endpoint protection, vulnerability assessment, patching, monitoring, and optional remote management in a modular cloud service. The [Windows service inventory](https://care.acronis.com/s/article/Acronis-Cyber-Protect-Cloud-Windows-services-and-processes?language=en_US) identifies separate agents for communication, patching, monitoring, inventory, scripting, shell, and desktop functions. Optional RMM components can run as `Local System`. An installation can therefore have materially different endpoint control and data exposure depending on enabled modules.

## Endpoint footprint

The documented core components include `aakore.exe` and `adp-agent.exe`; the inventory below lists additional module processes. The [user guide](https://dl.acronis.com/u/pdf/CyberProtectionService_userguide_en-US.pdf) gives `C:\Program Files\BackupClient\` as a default installation directory; administrators can change it. `mms.exe` is shared with other Acronis products, and optional RMM executables are excluded from the baseline process hunt to reduce ambiguous attribution.

For macOS, [Acronis's current guide](https://www.acronis.com/en/support/documentation/CyberProtectionService/proxy-server-settings.html) names the agent-core configuration file under `/Library/Application Support/Acronis/Agent/` and the `aakore` and `acronis_mms` **launchd service labels**; a service label is not proof of the process image name. The [manual-registration reference](https://www.acronis.com/en/support/documentation/CyberProtectionService/passwords-special-characters-blank-spaces.html) gives the exact `RegisterAgent` utility path. A [third-party Intune permission profile](https://www.reddit.com/r/Intune/comments/1g623s1/help_with_macos_system_extension_pppc_failing/) supplies the `aakore` and optional `cyber-protect-service` executable paths. These latter paths have not been checked against a current installation and remain context only; they are not promoted to Mac detections.

## Network telemetry

The [Acronis port and host reference](https://care.acronis.com/s/article/47189-Acronis-Cyber-Protect-Cloud-access-ports-and-hostnames?language=en_US) lists regional and role-specific hosts and distinct ports for management and backup transfer. `dl.managed-protection.com` is a download service and `cloud.acronis.com` is a portal, so neither is treated as a reliable agent connection indicator here. Use the tenant's selected data center and module-specific host list when building a network hunt.

## Signing certificates

The cited documentation does not support a fixed signer identity or serial for these binaries. Use the generated signing KQL to inspect `DeviceFileCertificateInfo` for the local file hash and validate certificate trust and issuer.

## Company and iconography

The software publisher is Acronis, which describes itself as a [Swiss technology company founded in Singapore](https://www.acronis.com/en/company/). Its [brand guide](https://logo.acronis.com/typo/) distinguishes the logotype from the logomark; this catalog does not redistribute either asset. Acronis has rebranded parts of its cloud portfolio, so match the installed components as well as the marketing name.

## Analyst notes

The generated process and path searches are inventory leads. Confirm the licensed product, installed modules, service configuration, and signer before deciding whether the agent is expected.

## TPRM intake considerations

**Potential risk.** Depending on licensed modules, the service can access backup data, execute scripts or shell commands, deploy patches, and start remote desktop sessions. A tenant-wide administrative account or backup administrator could affect both endpoints and recovery copies. Confirm the purchased modules before assigning risk.

**Questions and evidence to request.**

- Inventory enabled backup, protection, monitoring, scripting, shell, and remote desktop components; their Windows service privileges; technician and MSP roles; and approval requirements for endpoint actions.
- Require evidence of SSO/MFA, role separation, audit and session logs, alerting, API token management, and backup immutability or isolation where contracted. Test log export to the organization's monitoring system.
- Classify backed-up content, endpoint inventory, command output, and personal data. Identify selected data-center region, cross-border transfers, retention, DPA, and subprocessors using the [Acronis privacy materials](https://www.acronis.com/en/trust-center/privacy/).
- Request current assurance reports with product scope, recovery objectives and exercise evidence, incident notification commitments, and data restoration responsibilities.
- Document exit: disable remote functions and accounts, revoke tokens, uninstall agents, export backups, and verify backup and tenant-data deletion after contractual retention.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-05 through 2026-12-05 UTC and associated with the mapped CPE family; checked 2026-12-05T22:59:43Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

No reviewed security or malware research is linked to this profile as of its last updated UTC timestamp. Check current vendor advisories and independent reporting before relying on this list.
