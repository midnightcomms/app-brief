---
title: ConnectWise RMM
slug: connectwise-rmm
category: rmm
summary: Cloud-native Asio RMM for endpoint monitoring, patching, automation, and remote support.
vendor: ConnectWise
website: https://www.connectwise.com/platform/rmm
updated: '2026-12-06'
updated_utc: '2026-12-06T21:27:45Z'
supported_os:
- name: Windows
  scope: Installed endpoint agent; feature support varies by edition and release.
  source: https://www.connectwise.com/rmm-packages
  source_party: first-party
- name: macOS
  scope: Installed endpoint agent; feature support varies by edition and release.
  source: https://www.connectwise.com/rmm-packages
  source_party: first-party
- name: Linux
  scope: Installed endpoint agent; feature support varies by edition and release.
  source: https://www.connectwise.com/rmm-packages
  source_party: first-party
indicators:
  binaries:
  - value: platform-agent-core.exe
    role: Asio/ITSPlatform Windows agent core
    source: https://gist.github.com/kamronbatman/466215e5d1324ade8abef925d1003905
    source_party: third-party
  - value: platform-agent-manager.exe
    role: Asio/ITSPlatform agent manager
    source: https://gist.github.com/kamronbatman/466215e5d1324ade8abef925d1003905
    source_party: third-party
  paths:
  - value: C:\Program Files (x86)\ITSPlatform\
    role: Third-party observed Windows Asio agent tree
    source: https://gist.github.com/kamronbatman/466215e5d1324ade8abef925d1003905
    source_party: third-party
  domains: []
  certificates: []
recent_research: []
---

# ConnectWise RMM

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ConnectWise+RMM). No exact NVD CPE for the cloud-native ConnectWise RMM Asio agent was returned by the reviewed product search; Automate is a separate product.

## Application brief

ConnectWise RMM is the cloud-native Asio platform product. Its packages advertise monitoring across Windows, Mac, and Linux plus Windows patching, third-party patching, intelligent alerts, and ScreenConnect remote access. It is a distinct product from ConnectWise Automate. [Product information](https://www.connectwise.com/platform/rmm).

## Endpoint footprint

A third-party uninstall script documents platform-agent-core.exe and platform-agent-manager.exe in the ITSPlatform directory. The script is operational evidence, not a vendor file manifest; verify process metadata and deployment records before attributing a hit.

ConnectWise's [RMM product page](https://www.connectwise.com/platform/rmm) confirms a macOS agent (source party: first-party; scope: ConnectWise RMM/Asio endpoint support; reviewed 2026-12-06T21:27:45Z). A [2025 MSP deployment note](https://content.provaltech.com/docs/5e0d8f5a-0a7c-4b71-879c-f24d616af32e/) independently describes deploying the Asio Platform agent to Mac endpoints (source party: third-party; scope: deployment, not installed file inventory; reviewed 2026-12-06T21:27:45Z). Neither source establishes the Mac agent's native process name, executable path, or installation directory. The Windows ITSPlatform names above and the separate Automate and ScreenConnect agents must not be reused as macOS RMM indicators. Obtain a Mac package manifest or a verified endpoint inventory before building a macOS presence rule.

## Network telemetry

Asio tenants and bundled ScreenConnect sessions can contact different services. The generated hunt follows the two ITSPlatform process names and returns their observed RemoteUrl, IP, and port; a destination alone cannot identify the subscribed ConnectWise product.

## Signing certificates

A complete product-scoped certificate record was not established. Run the KQL signing hunt against the observed Asio agent hashes and verify signer, issuer, serial, and trust in the tenant.

## Company and iconography

ConnectWise markets Asio RMM separately from Automate; use the official RMM page for current product marks. [Company evidence](https://www.connectwise.com/platform/rmm). This catalog links to vendor imagery instead of copying its logo.

## Analyst notes

The generated KQL, Sigma, and LogScale files are application-presence leads. Compare process name with full image path, observed file signature, tenant enrollment, installer lineage, and an authorized support ticket. Names can be imitated, and a signed vendor installer can enroll a device into an attacker-controlled tenant.

## TPRM intake considerations

**Potential risk.** A compromised Asio administrator or integration could use automation, patch policies, or remote support across multiple client organizations. This is a capability-based scenario, not an allegation about the vendor.

**Questions and evidence to request.**

- Confirm the contracting entity, hosting model, management tenant, MSP and subcontractor access, supported endpoint groups, and any bundled remote-control products.
- Require MFA or SSO, scoped technician roles, script approval, remote-session controls, audit-log retention and export. Request screenshots or configuration exports from the proposed tenant.
- Map collected inventory, command output, credentials, file-transfer content, and personal data; obtain the DPA, region, retention, subprocessors, and incident-notification terms.
- Ask for current independent assurance evidence with service scope and exceptions, a penetration-test summary, resilience objectives, and evidence of vulnerability remediation.
- Define offboarding: revoke administrators and API tokens, disable remote sessions, remove agents and add-ons, export required logs, and confirm tenant-data deletion.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No reviewed security or malware research is linked to this profile as of its last updated UTC timestamp. Check current vendor advisories and independent reporting before relying on this list.
