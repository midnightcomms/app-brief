---
title: Automox
slug: automox
category: rmm
summary: Cloud endpoint patching and policy automation using the amagent service.
vendor: Automox
website: https://www.automox.com/
updated: '2026-12-06'
updated_utc: '2026-12-06T02:12:09Z'
supported_os:
- name: Windows
  scope: Installed endpoint agent; feature support varies by edition and release.
  source: https://docs.automox.com/product/Product_Documentation/Agents/Agent_Requirements/Supported_Operating_Systems.htm
  source_party: first-party
- name: macOS
  scope: Installed endpoint agent; feature support varies by edition and release.
  source: https://docs.automox.com/product/Product_Documentation/Agents/Agent_Requirements/Supported_Operating_Systems.htm
  source_party: first-party
- name: Linux
  scope: Installed endpoint agent; feature support varies by edition and release.
  source: https://docs.automox.com/product/Product_Documentation/Agents/Agent_Requirements/Supported_Operating_Systems.htm
  source_party: first-party
indicators:
  binaries:
  - value: amagent.exe
    role: Windows endpoint agent
    source: https://docs.automox.com/product/Product_Documentation/Agents/Agent_Requirements/Location_of_Files_Required_By_Automox.htm
    source_party: first-party
  - value: amagent-watchdog.exe
    role: Agent watchdog on supported releases
    source: https://docs.automox.com/product/Product_Documentation/Agents/Agent_Requirements/Location_of_Files_Required_By_Automox.htm
    source_party: first-party
  paths:
  - value: C:\Program Files (x86)\Automox\
    role: Windows agent installation directory
    source: https://docs.automox.com/product/Product_Documentation/Agents/Agent_Requirements/Location_of_Files_Required_By_Automox.htm
    source_party: first-party
  domains: []
  certificates: []
recent_research: []
platform_indicators:
  macOS:
    processes:
    - value: amagent
      role: macOS launch daemon
      source: https://docs.automox.com/product/Product_Documentation/Agents/Agent_Requirements/Location_of_Files_Required_By_Automox.htm
      source_party: first-party
    paths:
    - value: /usr/local/bin/amagent
      role: macOS agent executable
      source: https://docs.automox.com/product/Product_Documentation/Agents/Agent_Requirements/Location_of_Files_Required_By_Automox.htm
      source_party: first-party
  Linux:
    processes:
    - value: amagent
      role: Linux agent service
      source: https://docs.automox.com/product/Product_Documentation/Agents/Agent_Requirements/Location_of_Files_Required_By_Automox.htm
      source_party: first-party
    paths:
    - value: /opt/amagent/amagent
      role: Linux agent executable
      source: https://docs.automox.com/product/Product_Documentation/Agents/Agent_Requirements/Location_of_Files_Required_By_Automox.htm
      source_party: first-party
---

# Automox

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:automox:automox:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Automox). NVD's Automox family describes the endpoint management product; check component and version before applying a platform CVE to an agent.

## Application brief

Automox uses an endpoint agent for inventory, patch policy, and Worklet-based remediation across Windows, Mac, and Linux. Worklets can execute scripts with elevated privileges; evaluate policy assignment and script authorship as well as agent presence. [Product information](https://www.automox.com/).

## Endpoint footprint

The vendor file-location guide names amagent.exe, amagent-watchdog.exe, and the Windows installation directory. It also documents /usr/local/bin/amagent on macOS and /opt/amagent/amagent on Linux.

## Network telemetry

The agent uses cloud management traffic; exact regional endpoints were not established in the reviewed source set. Generated network KQL is scoped to amagent processes and reports actual remote hosts.

## Signing certificates

Automox states that Windows agents are Authenticode signed by Automox, Inc. and that certificates rotate. It recommends reading the current fingerprint and validity from the installed binary, so no static fingerprint is published here.

## Company and iconography

Automox was incorporated in the United States in 2015; the vendor site supplies current iconography. [Company evidence](https://www.sec.gov/Archives/edgar/data/1674892/000167489218000001/xslFormDX01/primary_doc.xml). This catalog links to vendor imagery instead of copying its logo.

## Analyst notes

The generated KQL, Sigma, and LogScale files are application-presence leads. Compare process name with full image path, observed file signature, tenant enrollment, installer lineage, and an authorized support ticket. Names can be imitated, and a signed vendor installer can enroll a device into an attacker-controlled tenant.

## TPRM intake considerations

**Potential risk.** Worklets and patch policies can make privileged changes across fleets. Require staged rollout, script review, rollback evidence, and tenant access controls. This is a capability-based scenario, not an allegation about the vendor.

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
