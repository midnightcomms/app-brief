---
title: MSP360 RMM
slug: msp360-rmm
category: rmm
summary: MSP360 cloud RMM agent for monitoring, patching, scripting, and remote access.
vendor: MSP360
website: https://www.msp360.com/rmm/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:27:45Z'
supported_os:
- name: Windows
  scope: Installed endpoint agent; feature support varies by edition and release.
  source: https://www.msp360.com/resources/blog/getting-started-with-msp360-remote-monitoring-and-management/
  source_party: first-party
- name: macOS
  scope: RMM Agent for macOS 13, 14, 15, and 26; features depend on agent release and license.
  source: https://help.mspbackups.com/remote-management/rmm-service/deployment/rmm-macos-installation
  source_party: first-party
- name: Linux
  scope: Installed endpoint agent; feature support varies by edition and release.
  source: https://www.msp360.com/resources/blog/getting-started-with-msp360-remote-monitoring-and-management/
  source_party: first-party
indicators:
  binaries:
  - value: RMM.Agent.exe
    role: Windows RMM agent
    source: https://lolrmm.io/api/rmm_tools.json
    source_party: third-party
  paths: []
  domains: []
  certificates:
  - subject: CN=MSPBytes Corp,O=MSPBytes Corp,L=Pittsburgh,ST=Pennsylvania,C=US
    issuer: CN=GlobalSign GCC R45 CodeSigning CA 2020,O=GlobalSign nv-sa,C=BE
    serial: 536753F85AAE4E901BF8EAE4
    sha256: F940EF12480F74D2E1A528B3E04113E6E46ED0FF0941D9460DCF0D5A18126145
    valid_to: '2027-10-01'
    source: https://lolrmm.io/api/rmm_tools.json
    source_party: third-party
  - subject: CN=MSPBytes\, Corp.,O=MSPBytes\, Corp.,ST=Pennsylvania,C=US
    issuer: CN=Sectigo Public Code Signing CA R36,O=Sectigo Limited,C=GB
    serial: 501A3D4C7800F1711B3F14E536EAECAB
    sha256: 1EAC3489BAD988C2F6AE7ED39B1306B0E25CFE5AF611D9DBCB5E93AA26E84D37
    valid_to: '2024-12-02'
    source: https://lolrmm.io/api/rmm_tools.json
    source_party: third-party
recent_research:
- title: Phishing Abuses RMM Tools for Persistent Access
  url: https://www.microsoft.com/en-us/security/blog/2026/09/29/phishing-abuses-rmm-tools-persistent-access/
  published_utc: '2026-09-29'
  scope_note: Microsoft observed phishing lures delivering a legitimate signed MSP360 RMM installer under deceptive names;
    this is attacker abuse, not proof of a vendor compromise.
---

# MSP360 RMM

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=MSP360+RMM). No exact NVD CPE for MSP360 RMM was returned; backup and remote desktop siblings are excluded.

## Application brief

MSP360 RMM provides agent-based monitoring, alerts, patch policy, PowerShell scripting, and remote access. MSP360 also sells Backup and Connect components, whose process names must be kept separate from the RMM agent in presence hunts. [Product information](https://www.msp360.com/rmm/).

## Endpoint footprint

LOLRMM lists RMM.Agent.exe among many MSP360 backup and remote desktop binaries. This profile detects only the RMM agent and leaves sibling product files as investigation context.

The [MSP360 Mac installation guide](https://help.mspbackups.com/remote-management/rmm-service/deployment/rmm-macos-installation), last modified 2026-11-26, says the RMM Agent is installed as an Applications item and starts collecting monitoring data when installed (source party: first-party; scope: MSP360 RMM Agent for macOS 13, 14, 15, and 26; reviewed 2026-12-06T21:27:45Z). It does not give the actual `.app` bundle filename or native service process/path. This is an explicit unresolved inventory gap: an Applications UI label is insufficient to derive an executable path, and no macOS detection is generated. Obtain a versioned RMM installer manifest or endpoint file inventory; do not substitute names from the MSP360 Backup or Connect products.

## Network telemetry

The agent communicates with the MSP360 cloud service, but a stable exact destination was not established in reviewed sources. The generated network hunt is process-scoped and returns observed endpoints.

## Signing certificates

LOLRMM contains a DER certificate for MSPBytes Corp.; this is a point-in-time file observation. MSP360 discussed code-signing rotation in September 2026, so check the installed agent version and signer before trusting a fingerprint.

## Company and iconography

MSP360, formerly CloudBerry Lab, says it was established in 2011. Its company page and product site carry official marks. [Company evidence](https://www.msp360.com/company/). This catalog links to vendor imagery instead of copying its logo.

## Analyst notes

The generated KQL, Sigma, and LogScale files are application-presence leads. Compare process name with full image path, observed file signature, tenant enrollment, installer lineage, and an authorized support ticket. Names can be imitated, and a signed vendor installer can enroll a device into an attacker-controlled tenant.

## TPRM intake considerations

**Potential risk.** RMM automation and remote access could provide persistent control if an attacker enrolls a rogue device or compromises a technician account. This is a capability-based scenario, not an allegation about the vendor.

**Questions and evidence to request.**

- Confirm the contracting entity, hosting model, management tenant, MSP and subcontractor access, supported endpoint groups, and any bundled remote-control products.
- Require MFA or SSO, scoped technician roles, script approval, remote-session controls, audit-log retention and export. Request screenshots or configuration exports from the proposed tenant.
- Map collected inventory, command output, credentials, file-transfer content, and personal data; obtain the DPA, region, retention, subprocessors, and incident-notification terms.
- Ask for current independent assurance evidence with service scope and exceptions, a penetration-test summary, resilience objectives, and evidence of vulnerability remediation.
- Define offboarding: revoke administrators and API tokens, disable remote sessions, remove agents and add-ons, export required logs, and confirm tenant-data deletion.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

Reviewed research published in the past six calendar months:

- [Phishing Abuses RMM Tools for Persistent Access](https://www.microsoft.com/en-us/security/blog/2026/09/29/phishing-abuses-rmm-tools-persistent-access/) — 2026-09-29 UTC. Microsoft observed phishing lures delivering a legitimate signed MSP360 RMM installer under deceptive names; this is attacker abuse, not proof of a vendor compromise.
