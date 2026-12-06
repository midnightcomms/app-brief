---
title: NinjaOne
slug: ninjaone
category: rmm
summary: Endpoint management and remote support platform with a Windows RMM agent.
vendor: NinjaOne
website: https://www.ninjaone.com/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:09:49Z'
supported_os:
- name: Windows
  scope: Endpoint Management agent for supported Windows workstations and servers;
    feature support varies by release.
  source: https://www.ninjaone.com/docs/endpoint-management/ninjaone-endpoint-management-system-requirements-and-compatibility/
- name: macOS
  scope: Endpoint Management agent; available features differ from Windows.
  source: https://www.ninjaone.com/docs/getting-started/platform-getting-started/os-feature-and-application/
- name: Linux
  scope: Endpoint Management agent on supported distributions; available features
    differ from Windows.
  source: https://www.ninjaone.com/docs/getting-started/platform-getting-started/os-feature-and-application/
- name: iOS
  scope: Mobile Device Management enrollment from iOS 10; Remote and Quick Connect
    from iOS 16. Separate from the desktop agent.
  source: https://www.ninjaone.com/docs/mdm/device-and-os-compatibility/
- name: iPadOS
  scope: Mobile Device Management enrollment; separate from the desktop agent.
  source: https://www.ninjaone.com/docs/mdm/device-and-os-compatibility/
- name: Android
  scope: Mobile Device Management enrollment from Android 8; separate from the desktop
    agent.
  source: https://www.ninjaone.com/docs/mdm/device-and-os-compatibility/
- name: ChromeOS
  scope: Device inventory and support through Google Workspace integration in NinjaOne
    16.0; no NinjaOne endpoint agent.
  source: https://www.ninjaone.com/blog/chromeos-support-generally-available/
indicators:
  binaries:
  - value: NinjaRMMAgent.exe
    role: Windows endpoint agent
    source: https://www.ninjaone.com/docs/patch-management/patch-caching-software-deployment/
  - value: NinjaRMMAgentPatcher.exe
    role: Agent patching component
    source: https://www.ninjaone.com/docs/patch-management/patch-caching-software-deployment/
  paths:
  - value: C:\Program Files (x86)\NinjaOne\
    role: Documented Windows install directory
    source: https://www.ninjaone.com/docs/patch-management/patch-caching-software-deployment/
  - value: C:\ProgramData\NinjaRMMAgent\
    role: Agent data directory, not a confirmed process image path
    detect: false
    source: https://www.ninjaone.com/docs/patch-management/patch-caching-software-deployment/
  domains:
  - value: app.ninjarmm.com
    role: Administrative console, not verified agent traffic
    detect: false
    source: https://www.ninjaone.com/docs/getting-started/users-and-permissions/ninjaone-platform-connecting-to-endpoints-as-an-end-user/
  certificates:
  - subject: CN=NinjaOne LLC,O=NinjaOne LLC,L=Oldsmar,ST=Florida,C=US,2.5.4.5=6821849,2.5.4.15=Private
      Organization,1.3.6.1.4.1.311.60.2.1.2=Delaware,1.3.6.1.4.1.311.60.2.1.3=US
    issuer: CN=DigiCert Trusted G4 Code Signing RSA4096 SHA384 2021 CA1,O=DigiCert\,
      Inc.,C=US
    serial: 26DD617C073C0A5512E29A52BE83A6D
    sha256: F62CBD79E3507457327F39D0E89BFBE5B347CFF8EB7744660915B7E7F74AECC6
    valid_to: '2027-06-15'
    source: https://lolrmm.io/api/rmm_tools.json
    source_party: third-party
platform_indicators:
  macOS:
    processes:
    - value: ninjarmm-macagent
      role: NinjaOne macOS Endpoint Management agent executable
      source: https://www.ninjaone.com/docs/mdm/apple-macos-enrollment-and-policies/macos-agent-permissions-third-party-mdm/
      source_party: first-party
    - value: lockhart
      role: Optional NinjaOne Backup component; context only, not the core RMM agent
      source: https://www.ninjaone.com/docs/mdm/apple-macos-enrollment-and-policies/macos-agent-permissions-third-party-mdm/
      source_party: first-party
      detect: false
    paths:
    - value: /Applications/NinjaRMMAgent/programfiles/ninjarmm-macagent
      role: Exact agent executable path in NinjaOne's macOS MDM permission profile
      source: https://www.ninjaone.com/docs/mdm/apple-macos-enrollment-and-policies/macos-agent-permissions-third-party-mdm/
      source_party: first-party
    - value: /Applications/NinjaRMMAgent/programfiles/lockhart/bin/lockhart
      role: Optional Backup executable path in the same profile; context only
      source: https://www.ninjaone.com/docs/mdm/apple-macos-enrollment-and-policies/macos-agent-permissions-third-party-mdm/
      source_party: first-party
      detect: false
recent_research: []
---

# NinjaOne

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:ninjarmm:ninjarmm:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Ninja). NVD retains a sparse historical NinjaRMM family from before the NinjaOne rebrand; this is not comprehensive coverage of current NinjaOne agents.

## Application brief

NinjaOne manages endpoint inventory, patching, monitoring, software deployment, scripting, and remote support through a cloud console and installed agent. Its [remote command documentation](https://www.ninjaone.com/docs/endpoint-management/remote-control/remote-commands/) describes PowerShell and CMD execution on Windows and shell execution on other platforms. Scripts can run on demand, on a schedule, or under policy conditions. [NinjaOne Remote](https://www.ninjaone.com/docs/endpoint-management/remote-control/ninjaone-remote/) is permission gated, and end-user approval can be required by policy. A process hit is an **application presence lead**, not evidence of unauthorized use.

## Endpoint footprint

The [vendor's patch caching guidance](https://www.ninjaone.com/docs/patch-management/patch-caching-software-deployment/) documents `NinjaRMMAgent.exe`, `NinjaRMMAgentPatcher.exe`, and a Windows installation under `C:\Program Files (x86)\NinjaOne\`. `C:\ProgramData\NinjaRMMAgent\` holds agent data and is listed separately as context. The generated path hunt focuses on the documented executable directory.

NinjaOne's [macOS MDM permission profile](https://www.ninjaone.com/docs/mdm/apple-macos-enrollment-and-policies/macos-agent-permissions-third-party-mdm/) names `ninjarmm-macagent` at `/Applications/NinjaRMMAgent/programfiles/ninjarmm-macagent`. It separately identifies `lockhart` under the agent directory for optional NinjaOne Backup; that component is context only and is excluded from the core agent detections. The profile uses `com.ninjarmm.ncstreamer` as a NinjaOne Remote bundle identifier, not as a verified process image name. Confirm which modules are deployed before attributing related activity.

## Network telemetry

The [console documentation](https://www.ninjaone.com/docs/getting-started/users-and-permissions/ninjaone-platform-connecting-to-endpoints-as-an-end-user/) lists `app.ninjarmm.com` and regional console hosts. These are **console addresses**; they are excluded from automatic agent network detections until endpoint communication is independently documented. Search DNS, proxy, and `DeviceNetworkEvents` manually when investigating a specific tenant.

## Signing certificates

LOLRMM supplies a DER-encoded signing certificate for an observed Windows agent; the subject and fingerprint below are point-in-time evidence. Confirm the installed binary and tenant before trusting a signer or fingerprint.

A stable signer subject or certificate thumbprint was not established from the cited vendor material. The signing KQL download joins agent process SHA1 to `DeviceFileCertificateInfo` and returns signer, issuer, trust, and serial for review. Treat a signer value found in your tenant as an observed value, not a global constant.

For macOS, the [vendor MDM profile](https://www.ninjaone.com/docs/mdm/apple-macos-enrollment-and-policies/macos-agent-permissions-third-party-mdm/) gives Apple Team ID `EBNT3ZX97E` in code requirements for the agent and optional Backup executable. This is not a current certificate serial or fingerprint; verify the installed files' signing identities.

## Company and iconography

The publisher and product brand are NinjaOne. The company lists [Austin, Texas, as its headquarters](https://www.ninjaone.com/faq/). Use the [official site](https://www.ninjaone.com/) and [brand guide](https://www.ninjaone.com/wp-content/uploads/2022/12/NinjaOne-Brand-Guide-Final-11.08.22.pdf) for the wordmark, colors, and logo usage. This catalog links to those sources instead of redistributing an icon.

## Analyst notes

Correlate process names with installation path, signer, parent process, deployment window, and the organization's approved RMM inventory. Filenames alone can be renamed or imitated.

## TPRM intake considerations

**Potential risk.** A console account can initiate commands, scripts, software deployment, and remote sessions across enrolled devices. NinjaOne says its agent sends device data to the service and receives execution instructions from it in the [vendor FAQ](https://www.ninjaone.com/faq/). A compromised tenant or overprivileged technician role could therefore create broad endpoint impact.

**Questions and evidence to request.**

- Identify the contracting entity, management tenant, endpoints, MSP access, and whether NinjaOne Remote or a third-party remote tool will be enabled. Document role boundaries, end-user approval settings, and break-glass access.
- Require SSO/MFA, least-privilege technician roles, separation of script authoring and execution, session recording or equivalent logs, and export of device and administrator activity. Ask for tenant screenshots or configuration exports rather than assuming these controls are enabled.
- Specify what inventory, script output, backup content, and personal data will be processed; request region, retention, DPA, and subprocessor details from the [NinjaOne Trust Center](https://trustpage.ninjaone.com/controls/) and [subprocessor page](https://trustpage.ninjaone.com/subprocessors/).
- Request current SOC 2 or ISO evidence with scope, exceptions, penetration test summary, incident notification terms, and disaster recovery objectives. Confirm the purchased services are in scope.
- Define exit steps: disable remote access and scripts, revoke technician accounts and API tokens, uninstall agents, and confirm deletion or export of tenant data.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-05 through 2026-12-05 UTC and associated with the mapped CPE family; checked 2026-12-05T22:59:43Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

No reviewed security or malware research is linked to this profile as of its last updated UTC timestamp. Check current vendor advisories and independent reporting before relying on this list.
