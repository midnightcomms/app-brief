---
title: ManageEngine Endpoint Central
slug: manageengine-endpoint-central
category: rmm
summary: Cross-platform endpoint management for patching, software deployment, and remote control.
vendor: ManageEngine
website: https://www.manageengine.com/products/desktop-central/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:15:27Z'
supported_os:
- name: Windows
  scope: Installed endpoint agent; feature support varies by edition and release.
  source: https://www.manageengine.com/products/desktop-central/help/general/os-comparison-matrix.html
  source_party: first-party
- name: macOS
  scope: Installed endpoint agent; feature support varies by edition and release.
  source: https://www.manageengine.com/products/desktop-central/help/general/os-comparison-matrix.html
  source_party: first-party
- name: Linux
  scope: Installed endpoint agent; feature support varies by edition and release.
  source: https://www.manageengine.com/products/desktop-central/help/general/os-comparison-matrix.html
  source_party: first-party
indicators:
  binaries:
  - value: dcagentservice.exe
    role: Windows Endpoint Central agent service
    source: https://www.manageengine.com/products/desktop-central/agent-installation-knowledge-base.html
    source_party: first-party
  - value: dcagentregister.exe
    role: Agent registration component
    source: https://lolrmm.io/api/rmm_tools.json
    source_party: third-party
  paths:
  - value: C:\Program Files (x86)\DesktopCentral_Agent\bin\
    role: Windows agent binary directory
    source: https://lolrmm.io/api/rmm_tools.json
    source_party: third-party
  domains: []
  certificates:
  - subject: CN=ZOHO Corporation Private Limited,O=ZOHO Corporation Private Limited,L=Chennai,ST=Tamil Nadu,C=IN
    issuer: CN=GlobalSign GCC R45 CodeSigning CA 2020,O=GlobalSign nv-sa,C=BE
    serial: 448559E8D59FE056299E6E8F
    sha256: FF33FA5A1FE6094598012AE52E891E68218DCC78802F1E2E6143D30334CC0785
    valid_to: '2026-10-09'
    source: https://lolrmm.io/api/rmm_tools.json
    source_party: third-party
  - subject: CN=ZOHO Corporation Private Limited,O=ZOHO Corporation Private Limited,L=Chennai,ST=Tamil Nadu,C=IN
    issuer: CN=GlobalSign GCC R45 CodeSigning CA 2020,O=GlobalSign nv-sa,C=BE
    serial: C6B25F21AF2679B67CF8874
    sha256: 41386D55F555897D3F7AF75093773101014D864C4B85E0328A6E948F1FEE17DB
    valid_to: '2026-10-09'
    source: https://lolrmm.io/api/rmm_tools.json
    source_party: third-party
platform_indicators:
  macOS:
    processes:
    - value: dcagentservice
      role: Core Endpoint Central Mac agent service listed as normally running
      source: https://www.manageengine.com/products/desktop-central/help/device-onboarding/agent-footprint.html
      source_party: first-party
    - value: dcnotifyservice
      role: Endpoint Central Mac notification service listed as normally running
      source: https://www.manageengine.com/products/desktop-central/help/device-onboarding/agent-footprint.html
      source_party: first-party
    - value: dcondemand
      role: Endpoint Central Mac on-demand service listed as normally running
      source: https://www.manageengine.com/products/desktop-central/help/device-onboarding/agent-footprint.html
      source_party: first-party
    - value: dcagenttrayicon
      role: Endpoint Central per-user Mac menu-bar agent listed as normally running
      source: https://www.manageengine.com/products/desktop-central/help/device-onboarding/agent-footprint.html
      source_party: first-party
    - value: dcconfig
      role: Periodic configuration and refresh component; context only because it is task-triggered
      source: https://www.manageengine.com/products/desktop-central/help/device-onboarding/agent-footprint.html
      source_party: first-party
      detect: false
    - value: dcinventory
      role: Scheduled inventory scanner; context only
      source: https://www.manageengine.com/products/desktop-central/help/device-onboarding/agent-footprint.html
      source_party: first-party
      detect: false
    - value: dcpatchscan
      role: Patch scanner when patch tasks run; context only
      source: https://www.manageengine.com/products/desktop-central/help/device-onboarding/agent-footprint.html
      source_party: first-party
      detect: false
    paths:
    - value: /Library/ManageEngine/UEMS_Agent/bin/troubleshoot
      role: Endpoint Central macOS diagnostic CLI in agent version 11.4.2544.01.M and later; context only
      source: https://www.manageengine.com/products/desktop-central/help/device-onboarding/mac-agent-troubleshooting-tool.html
      source_party: first-party
      detect: false
    - value: /Library/ManageEngine/UEMS_Agent/bin/dcagenttrayicon.app
      role: Vendor-documented macOS tray application bundle; native executable path not established
      source: https://www.manageengine.com/products/desktop-central/help/device-onboarding/mac-agent-troubleshooting-tool.html
      source_party: first-party
      detect: false
recent_research: []
---

# ManageEngine Endpoint Central

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:zohocorp:manageengine_endpoint_central:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ManageEngine+Endpoint+Central). This is the exact Zoho/ManageEngine Endpoint Central application family; other ManageEngine products are excluded.

## Application brief

Endpoint Central can deploy OS and third-party patches, software packages, configurations, inventory, and remote desktop actions. The vendor OS matrix shows different feature coverage on Windows, Mac, and Linux, so a Windows process hunt is not a cross-platform installation census. [Product information](https://www.manageengine.com/products/desktop-central/).

## Endpoint footprint

ManageEngine's [Mac Agent footprint table](https://www.manageengine.com/products/desktop-central/help/device-onboarding/agent-footprint.html) names the normally running `dcagentservice`, `dcnotifyservice`, `dcondemand`, and per-user `dcagenttrayicon` processes. It also lists `dcconfig`, `dcinventory`, and `dcpatchscan` during scheduled operations; those are context only rather than baseline presence detections. The [macOS troubleshooting guide](https://www.manageengine.com/products/desktop-central/help/device-onboarding/mac-agent-troubleshooting-tool.html) documents `/Library/ManageEngine/UEMS_Agent/bin/troubleshoot` from agent 11.4.2544.01.M and `/Library/ManageEngine/UEMS_Agent/bin/dcagenttrayicon.app`. These are first-party Endpoint Central Mac Agent references (reviewed 2026-12-06T21:15:27Z). The paths are shown for context because the diagnostic is optional and the native executable inside the app bundle was not established.

The vendor KB identifies dcagentservice.exe, while LOLRMM records dcagentregister.exe and the DesktopCentral_Agent binary tree. Confirm cloud versus on-premises edition and version when comparing paths.

## Network telemetry

On-premises agents communicate with a configured server; cloud editions use regional service endpoints. No generic ManageEngine domain is treated as a reliable agent destination.

## Signing certificates

LOLRMM supplies DER certificate observations for ZOHO Corporation Private Limited. Check the installed agent certificate and validity before a trust or block decision.

## Company and iconography

ManageEngine is Zoho Corporation’s IT management division, founded in 2002 in India. Official product pages supply the current mark. [Company evidence](https://www.manageengine.com/in/makeinindia/). This catalog links to vendor imagery instead of copying its logo.

## Analyst notes

The generated KQL, Sigma, and LogScale files are application-presence leads. Compare process name with full image path, observed file signature, tenant enrollment, installer lineage, and an authorized support ticket. Names can be imitated, and a signed vendor installer can enroll a device into an attacker-controlled tenant.

## TPRM intake considerations

**Potential risk.** The platform can deploy packages, patch, and remote control across endpoints. Review distribution-server architecture, privilege boundaries, audit export, and patch windows. This is a capability-based scenario, not an allegation about the vendor.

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
