---
title: Level
slug: level-rmm
category: rmm
summary: Cloud RMM agent with remote control, scripting, monitoring, and patching.
vendor: Level
website: https://level.io/
updated: '2026-12-06'
updated_utc: '2026-12-06T02:12:09Z'
supported_os:
- name: Windows
  scope: Installed endpoint agent; feature support varies by edition and release.
  source: https://docs.level.io/en/articles/9922664-getting-started-with-level
  source_party: first-party
- name: macOS
  scope: Installed endpoint agent; feature support varies by edition and release.
  source: https://docs.level.io/en/articles/9922664-getting-started-with-level
  source_party: first-party
- name: Linux
  scope: Installed endpoint agent; feature support varies by edition and release.
  source: https://docs.level.io/en/articles/9922664-getting-started-with-level
  source_party: first-party
indicators:
  binaries:
  - value: level.exe
    role: Windows endpoint agent
    source: https://docs.level.io/en/articles/10697896-offline-troubleshooting
    source_party: first-party
  - value: winpty-agent.exe
    role: Windows terminal helper
    source: https://docs.level.io/en/articles/9927398-av-edr-false-detections
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files\Level\
    role: Windows agent directory
    source: https://docs.level.io/en/articles/10697896-offline-troubleshooting
    source_party: first-party
  domains:
  - value: agents.level.io
    role: Agent primary communication endpoint
    source: https://docs.level.io/en/articles/10697896-offline-troubleshooting
    source_party: first-party
  - value: builds.level.io
    role: Agent update endpoint
    source: https://docs.level.io/en/articles/10697896-offline-troubleshooting
    source_party: first-party
  certificates:
  - subject: CN=Level Software\, Inc.,O=Level Software\, Inc.,L=Asheville,ST=North Carolina,C=US,2.5.4.5=7647497,2.5.4.15=Private
      Organization,1.3.6.1.4.1.311.60.2.1.2=Delaware,1.3.6.1.4.1.311.60.2.1.3=US
    issuer: CN=DigiCert Trusted G4 Code Signing RSA4096 SHA384 2021 CA1,O=DigiCert\, Inc.,C=US
    serial: D7A416A2936F4D3BA64975E60BA4067
    sha256: C88A3F8B7EA59A25C8090B205AE00CCADA22A6F452B202080B4573E347D6354C
    valid_to: '2027-08-13'
    source: https://lolrmm.io/api/rmm_tools.json
    source_party: third-party
recent_research: []
platform_indicators:
  macOS:
    processes:
    - value: level
      role: macOS agent
      source: https://docs.level.io/en/articles/10697896-offline-troubleshooting
      source_party: first-party
    paths:
    - value: /Applications/Level.app/Contents/MacOS/level
      role: macOS agent executable
      source: https://docs.level.io/en/articles/10697896-offline-troubleshooting
      source_party: first-party
  Linux:
    processes:
    - value: level
      role: Linux agent
      source: https://docs.level.io/en/articles/10697896-offline-troubleshooting
      source_party: first-party
    paths:
    - value: /usr/local/bin/level
      role: Linux agent executable
      source: https://docs.level.io/en/articles/10697896-offline-troubleshooting
      source_party: first-party
---

# Level

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Level). No exact NVD CPE for the Level RMM agent was returned by the reviewed search.

## Application brief

Level installs an agent on Windows, Mac, or Linux devices for inventory, alerts, terminal, remote control, patching, and scripted automation. Its troubleshooting guide documents a built-in --check diagnostic that validates agent and network state. [Product information](https://level.io/).

## Endpoint footprint

Level directly documents level.exe under Program Files, /Applications/Level.app/Contents/MacOS/level on macOS, and /usr/local/bin/level on Linux. The winpty helper is context only because it is an optional terminal component.

## Network telemetry

The vendor identifies agents.level.io as the primary agent channel and builds.level.io for updates. Generated KQL correlates these hosts with level.exe to reduce unrelated browser hits.

## Signing certificates

Level publishes the signer name and SHA-256 certificate fingerprint in its AV/EDR documentation; the LOLRMM DER record matches those values and supplies issuer, serial, and validity date. Verify the local agent after each rotation.

## Company and iconography

Level says it started in 2019. Its official site supplies the current logo and product presentation. [Company evidence](https://level.io/about). This catalog links to vendor imagery instead of copying its logo.

## Analyst notes

The generated KQL, Sigma, and LogScale files are application-presence leads. Compare process name with full image path, observed file signature, tenant enrollment, installer lineage, and an authorized support ticket. Names can be imitated, and a signed vendor installer can enroll a device into an attacker-controlled tenant.

## TPRM intake considerations

**Potential risk.** Agent automation and remote control can act broadly if technician credentials or install keys are exposed. Review device enrollment, role scope, and audit exports. This is a capability-based scenario, not an allegation about the vendor.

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
