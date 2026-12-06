---
title: Syncro
slug: syncro
category: rmm
summary: MSP RMM and PSA with endpoint agents, scripting, monitoring, and ticketing.
vendor: Syncro
website: https://syncromsp.com/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:15:27Z'
supported_os:
- name: Windows
  scope: Installed endpoint agent; feature support varies by edition and release.
  source: https://community.syncromsp.com/t/whats-new-at-syncro-may-2026/19431
  source_party: first-party
- name: macOS
  scope: Installed endpoint agent; feature support varies by edition and release.
  source: https://community.syncromsp.com/t/whats-new-at-syncro-may-2026/19431
  source_party: first-party
- name: Linux
  scope: Ubuntu LTS Linux agent became generally available in May 2026; feature scope differs from Windows.
  source: https://community.syncromsp.com/t/whats-new-at-syncro-may-2026/19431
  source_party: first-party
indicators:
  binaries:
  - value: Syncro.Service.exe
    role: Syncro or Kabuto Windows agent component
    source: https://lolrmm.io/api/rmm_tools.json
    source_party: third-party
  - value: Syncro.App.Runner.exe
    role: Syncro or Kabuto Windows agent component
    source: https://lolrmm.io/api/rmm_tools.json
    source_party: third-party
  - value: Syncro.Overmind.Service.exe
    role: Syncro or Kabuto Windows agent component
    source: https://lolrmm.io/api/rmm_tools.json
    source_party: third-party
  - value: SyncroLive.Service.exe
    role: Syncro or Kabuto Windows agent component
    source: https://lolrmm.io/api/rmm_tools.json
    source_party: third-party
  - value: Kabuto.Service.Runner.exe
    role: Syncro or Kabuto Windows agent component
    source: https://lolrmm.io/api/rmm_tools.json
    source_party: third-party
  paths: []
  domains: []
  certificates:
  - subject: CN=Servably Inc.,O=Servably Inc.,L=Seattle,ST=Washington,C=US
    issuer: CN=DigiCert Trusted G4 Code Signing RSA4096 SHA384 2021 CA1,O=DigiCert\, Inc.,C=US
    serial: DFAD4CA18767F45B3C9FC7565395709
    sha256: 456E86FA9B5113D50DEBCFD1B8D0D53642E72522351C5F9B1A975CAAF4391CD6
    valid_to: '2027-05-05'
    source: https://lolrmm.io/api/rmm_tools.json
    source_party: third-party
platform_indicators:
  macOS:
    processes:
    - value: syncro
      role: Mac agent management CLI used for restart and uninstall; not a verified persistent agent process
      source: https://docs.syncrosecure.com/agents-alerts-automations/mac-agent
      source_party: first-party
      detect: false
    paths:
    - value: /usr/local/bin/syncro
      role: Vendor-documented Mac service control CLI; context only, not the resident agent image
      source: https://docs.syncrosecure.com/agents-alerts-automations/mac-agent
      source_party: first-party
      detect: false
    - value: /Library/Application Support/SyncroMSP/SyncroMSP
      role: Vendor-documented Full Disk Access selection location for SyncroMSP; object type and native executable not established
      source: https://docs.syncrosecure.com/agents-alerts-automations/mac-agent
      source_party: first-party
      detect: false
recent_research: []
---

# Syncro

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Syncro). The Syncro search returned similarly named Syncro Soft products, not the Servably RMM agent.

## Application brief

Syncro combines RMM with PSA ticketing and billing. Its endpoint agents support monitoring, scripting and remote access; the May 2026 release added a Linux agent for Ubuntu LTS, so Linux capabilities and Windows process detections must be evaluated separately. [Product information](https://syncromsp.com/).

## Endpoint footprint

Syncro's [Mac Agent guide](https://docs.syncrosecure.com/agents-alerts-automations/mac-agent) shows `/usr/local/bin/syncro` as a service-control CLI and directs administrators to `Macintosh HD > Library > Application Support > SyncroMSP > SyncroMSP` for macOS Screen Recording permission. These are first-party, product-scoped locations (reviewed 2026-12-06T21:15:27Z), but the guide does not establish the resident agent's native process name or the selected object's type. They are context only and do not create a macOS process detection. The CLI may run transiently during restart or uninstall; do not treat it as the background agent.

LOLRMM records current Syncro and legacy Kabuto component names. These names are third-party observations and can coexist during migrations; no stable executable directory was established from the reviewed sources.

## Network telemetry

Syncro agents use a cloud console and may invoke separate remote-access integrations. The generated process-attributed query exposes observed destinations; it does not treat the whole syncromsp.com domain as an agent IOC.

## Signing certificates

LOLRMM includes a DER certificate with Servably Inc. as signer, decoded here. Validate that the observed Syncro agent binary uses the same certificate before relying on the record.

## Company and iconography

Syncro is the Servably platform brand. Its official site supplies current logos and product imagery. [Company evidence](https://syncromsp.com/). This catalog links to vendor imagery instead of copying its logo.

## Analyst notes

The generated KQL, Sigma, and LogScale files are application-presence leads. Compare process name with full image path, observed file signature, tenant enrollment, installer lineage, and an authorized support ticket. Names can be imitated, and a signed vendor installer can enroll a device into an attacker-controlled tenant.

## TPRM intake considerations

**Potential risk.** MSP technicians can launch scripts and remote sessions across client devices; ticketing and billing data create additional data-handling scope. This is a capability-based scenario, not an allegation about the vendor.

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
