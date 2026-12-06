---
title: ConnectWise Automate
slug: connectwise-automate
category: rmm
summary: Configurable RMM with LabTech agent services, scripting, monitoring, and patching.
vendor: ConnectWise
website: https://www.connectwise.com/platform/automate
updated: '2026-12-06'
updated_utc: '2026-12-06T21:27:45Z'
supported_os:
- name: Windows
  scope: Primary currently advertised Automate endpoint; historical Mac agent support is recorded separately below.
  source: https://www.connectwise.com/platform/automate
  source_party: first-party
- name: macOS
  scope: Historical ConnectWise Automate Mac Agent documented for OS X 10.9, 10.10.5, 10.11, and macOS Sierra in a 2018 vendor guide; current release and macOS-version compatibility remain unverified.
  source: https://www.connectwise.com/globalassets/media/documents/connectwiseautomateevaluationguide.pdf
  source_party: first-party
indicators:
  binaries:
  - value: ltsvc.exe
    role: LabTech/Automate Windows agent component
    source: https://lolrmm.io/api/rmm_tools.json
    source_party: third-party
  - value: ltsvcmon.exe
    role: LabTech/Automate Windows agent component
    source: https://lolrmm.io/api/rmm_tools.json
    source_party: third-party
  - value: lttray.exe
    role: LabTech/Automate Windows agent component
    source: https://lolrmm.io/api/rmm_tools.json
    source_party: third-party
  paths: []
  domains: []
  certificates:
  - subject: CN=ConnectWise\, LLC,O=ConnectWise\, LLC,L=Tampa,ST=Florida,C=US
    issuer: CN=DigiCert Trusted G4 Code Signing RSA4096 SHA384 2021 CA1,O=DigiCert\, Inc.,C=US
    serial: 69646F75A1A32E4C286F5515AD70E20
    sha256: 2E320F3C101EA2E66F96F77423CB11295C9F1F67D6905E7B88B6142B0EA5E4DD
    valid_to: '2028-06-20'
    source: https://lolrmm.io/api/rmm_tools.json
    source_party: third-party
  - subject: CN=ConnectWise\, LLC,O=ConnectWise\, LLC,L=Tampa,ST=Florida,C=US
    issuer: CN=DigiCert Trusted G4 Code Signing RSA4096 SHA384 2021 CA1,O=DigiCert\, Inc.,C=US
    serial: 4D91EE032DD1A1A4B20E48E75EB2987
    sha256: EE68AEE2FBDA27C6D66B9E0546C23A3B31C6588D4861D4AD0F695343F3D53309
    valid_to: '2028-06-09'
    source: https://lolrmm.io/api/rmm_tools.json
    source_party: third-party
platform_indicators:
  macOS:
    processes:
    - value: ltupdate
      role: Historical Automate Mac update helper invoked by a third-party repair script; not the core agent and not validated for current builds
      source: https://www.powershellgallery.com/packages/AutomateAPI/1.1.4/Content/Public%5CRepair-AutomateAgent.ps1
      source_party: third-party
      detect: false
    paths:
    - value: /usr/local/ltechagent/ltupdate
      role: Historical Mac updater file checked by a third-party Automate repair script; context only
      source: https://www.powershellgallery.com/packages/AutomateAPI/1.1.4/Content/Public%5CRepair-AutomateAgent.ps1
      source_party: third-party
      detect: false
    - value: /Library/LaunchDaemons/com.labtechsoftware.LTSvc.plist
      role: Historical Mac launchd service definition, not an executable; context only
      source: https://www.powershellgallery.com/packages/AutomateAPI/1.1.4/Content/Public%5CRepair-AutomateAgent.ps1
      source_party: third-party
      detect: false
    - value: /Library/LaunchAgents/com.labtechsoftware.LTTray.plist
      role: Historical Mac launchd tray definition, not an executable; context only
      source: https://www.powershellgallery.com/packages/AutomateAPI/1.1.4/Content/Public%5CRepair-AutomateAgent.ps1
      source_party: third-party
      detect: false
recent_research: []
---

# ConnectWise Automate

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:connectwise:automate:*:*:*:*:*:*:*:*`, `cpe:2.3:a:connectwise:connectwise_automate:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ConnectWise+Automate). Both reviewed NVD families name ConnectWise Automate; the separate Automate API and ConnectWise RMM products are excluded.

## Application brief

A [ConnectWise Automate evaluation guide from 2018](https://www.connectwise.com/globalassets/media/documents/connectwiseautomateevaluationguide.pdf) explicitly lists a Mac Agent for OS X 10.9, 10.10.5, 10.11, and macOS Sierra. The [current product page](https://www.connectwise.com/platform/automate) emphasizes Windows endpoints; the reviewed evidence does not establish current Automate Mac Agent compatibility. Verify the supported build and macOS versions with ConnectWise before planning a new deployment. This historical support is not evidence for ConnectWise RMM or ScreenConnect agent files.

ConnectWise Automate is the configurable, on-premises-or-cloud RMM in the ConnectWise portfolio. It performs monitoring, patching, scripting, and remote support. ConnectWise distinguishes it from the newer cloud-native ConnectWise RMM; their agent files and tenancy should not be conflated. [Product information](https://www.connectwise.com/platform/automate).

## Endpoint footprint

Historical Automate Mac material gives some version-scoped context. A [2023 MSP deployment guide](https://www.provaltech.com/blog/mac-agent-functionality-within-connectwise-automate/) names the `LTSvc.mpkg` installer and launchd labels `LTUpdate`, `LTSvc`, and `LTTray`; launchd labels are not process image names. A [third-party Automate repair script](https://www.powershellgallery.com/packages/AutomateAPI/1.1.4/Content/Public%5CRepair-AutomateAgent.ps1) checks and invokes `/usr/local/ltechagent/ltupdate` on OS X and loads the LabTech launchd definitions listed above (source party: third-party; scope: historical Automate Mac agent; reviewed 2026-12-06T21:27:45Z). The updater and plist paths are context only because the current Mac package and core service executable were not verified. The Windows filenames below must not be reused as macOS process indicators.

The third-party LOLRMM entry associates ltsvc.exe, ltsvcmon.exe, and lttray.exe with the historical LabTech agent. Install directories can be tenant and version dependent, so this profile does not turn an unverified folder into a path detection.

## Network telemetry

Automate servers can be self-hosted or cloud-hosted. There is no universal agent destination in this profile; the process-attributed network hunt is intended to reveal the actual management server and remote session endpoints in the tenant.

## Signing certificates

LOLRMM includes DER certificate observations for ConnectWise, LLC. Expired observations remain historical; certificate details are not a blanket trust policy for every LabTech binary.

## Company and iconography

ConnectWise publishes separate branding for Automate and ConnectWise RMM. Use the official product page for current iconography and the ConnectWise publisher record for company origin. [Company evidence](https://www.connectwise.com/platform/automate). This catalog links to vendor imagery instead of copying its logo.

## Analyst notes

The generated KQL, Sigma, and LogScale files are application-presence leads. Compare process name with full image path, observed file signature, tenant enrollment, installer lineage, and an authorized support ticket. Names can be imitated, and a signed vendor installer can enroll a device into an attacker-controlled tenant.

## TPRM intake considerations

**Potential risk.** Automate technicians can execute scripts and remote actions across groups of endpoints; inherited client permissions and on-premises server exposure need separate review. This is a capability-based scenario, not an allegation about the vendor.

**Questions and evidence to request.**

- Confirm the contracting entity, hosting model, management tenant, MSP and subcontractor access, supported endpoint groups, and any bundled remote-control products.
- Require MFA or SSO, scoped technician roles, script approval, remote-session controls, audit-log retention and export. Request screenshots or configuration exports from the proposed tenant.
- Map collected inventory, command output, credentials, file-transfer content, and personal data; obtain the DPA, region, retention, subprocessors, and incident-notification terms.
- Ask for current independent assurance evidence with service scope and exceptions, a penetration-test summary, resilience objectives, and evidence of vulnerability remediation.
- Define offboarding: revoke administrators and API tokens, disable remote sessions, remove agents and add-ons, export required logs, and confirm tenant-data deletion.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-05 through 2026-12-05 UTC and associated with the mapped CPE family; checked 2026-12-05T22:59:43Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

No reviewed security or malware research is linked to this profile as of its last updated UTC timestamp. Check current vendor advisories and independent reporting before relying on this list.
