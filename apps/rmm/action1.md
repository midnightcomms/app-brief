---
title: Action1
slug: action1
category: rmm
summary: Cloud endpoint management, patching, vulnerability remediation, and remote execution.
vendor: Action1
website: https://www.action1.com/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:09:49Z'
supported_os:
- name: Windows
  scope: Installed endpoint agent; feature support varies by edition and release.
  source: https://www.action1.com/documentation/system-requirements/
  source_party: first-party
- name: macOS
  scope: Installed endpoint agent; feature support varies by edition and release.
  source: https://www.action1.com/documentation/system-requirements/
  source_party: first-party
- name: Linux
  scope: Installed endpoint agent; feature support varies by edition and release.
  source: https://www.action1.com/documentation/system-requirements/
  source_party: first-party
indicators:
  binaries:
  - value: action1_agent.exe
    role: Windows endpoint agent or supporting component
    source: https://lolrmm.io/api/rmm_tools.json
    source_party: third-party
  - value: action1_connector.exe
    role: Windows endpoint agent or supporting component
    source: https://lolrmm.io/api/rmm_tools.json
    source_party: third-party
  - value: action1_remote.exe
    role: Windows endpoint agent or supporting component
    source: https://lolrmm.io/api/rmm_tools.json
    source_party: third-party
  - value: action1_update.exe
    role: Windows endpoint agent or supporting component
    source: https://lolrmm.io/api/rmm_tools.json
    source_party: third-party
  paths:
  - value: C:\Windows\Action1\
    role: Windows agent directory
    source: https://lolrmm.io/api/rmm_tools.json
    source_party: third-party
  domains: []
  certificates:
  - subject: CN=Action1 Corporation,O=Action1 Corporation,ST=Texas,C=US,2.5.4.15=Private Organization,1.3.6.1.4.1.311.60.2.1.2=Delaware,1.3.6.1.4.1.311.60.2.1.3=US,2.5.4.5=6614290
    issuer: CN=Sectigo Public Code Signing CA EV R36,O=Sectigo Limited,C=GB
    serial: 457FEA83E90867BE278DE429F0CCF4C1
    sha256: 8A978BB6969AB233B6AB8012D0685BD1721600D90E4E5C76A66DAA7720886916
    valid_to: '2026-12-24'
    source: https://lolrmm.io/api/rmm_tools.json
    source_party: third-party
platform_indicators:
  macOS:
    processes:
    - value: action1_agent
      role: Action1 macOS agent daemon executable
      source: https://www.action1.com/documentation/getting-started-with-action1/
      source_party: first-party
    paths:
    - value: /usr/local/action1/action1_agent
      role: Exact macOS agent executable path in Action1's installation guide
      source: https://www.action1.com/documentation/getting-started-with-action1/
      source_party: first-party
    - value: /var/local/action1/
      role: macOS agent data directory; context only, not a process image
      source: https://www.action1.com/documentation/system-requirements/
      source_party: first-party
      detect: false
    - value: /var/log/action1/
      role: macOS agent log directory; context only, not a process image
      source: https://www.action1.com/documentation/system-requirements/
      source_party: first-party
      detect: false
recent_research:
- title: More RMM Tools In the Wild
  url: https://isc.sans.edu/diary/More+RMM+Tools+In+the+Wild/33400/
  published_utc: '2026-10-06'
  scope_note: SANS Internet Storm Center analyzed phishing-delivered Action1 files signed with a historical Action1 Corporation
    certificate; the tool itself is legitimate.
---

# Action1

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:action1:agent:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Action1). NVD's Action1 Agent family covers the managed endpoint component, not unrelated products using the Action1 name.

## Application brief

Action1 uses an endpoint agent to inventory devices, assess vulnerabilities, deploy OS and third-party patches, and run scripts or commands from the cloud console. Policy or application deployment can initiate execution on a managed endpoint; scope investigations to the enrolled tenant and the action that created the process. [Product information](https://www.action1.com/).

## Endpoint footprint

LOLRMM records the four Windows components and the Action1 directory. Its file observations are third-party evidence; confirm the exact installed version and signed path before making an allowlist.

The [Action1 macOS deployment guide](https://www.action1.com/documentation/getting-started-with-action1/) names the `action1_agent` executable at `/usr/local/action1/action1_agent` and says it runs as a daemon after installation. The [system requirements and allowlist page](https://www.action1.com/documentation/system-requirements/) also lists `/var/local/action1/` and `/var/log/action1/` as macOS agent data and log locations. Those directories are context only; the generated macOS process and path hunts use the documented executable.

## Network telemetry

The platform uses cloud management traffic, but a universal exact agent destination was not established from the reviewed sources. The generated network hunt follows the documented agent process names and exposes observed destinations rather than asserting a vendor domain.

## Signing certificates

LOLRMM provides a DER-encoded Action1 Corporation certificate, decoded here to show its serial, issuer, SHA-256 fingerprint, and expiry. Automate trust decisions only after matching the certificate on the local binary.

That certificate is a Windows sample. No macOS agent certificate subject, serial, or fingerprint was established from the reviewed sources; check the installed `action1_agent` signature separately.

## Company and iconography

Action1 Corporation was announced in Houston in 2018. Its official website supplies the current wordmark and product imagery. [Company evidence](https://www.prnewswire.com/news-releases/action1-new-cybersecurity-startup-founded-by-netwrix-veterans-300688035.html). This catalog links to vendor imagery instead of copying its logo.

## Analyst notes

The generated KQL, Sigma, and LogScale files are application-presence leads. Compare process name with full image path, observed file signature, tenant enrollment, installer lineage, and an authorized support ticket. Names can be imitated, and a signed vendor installer can enroll a device into an attacker-controlled tenant.

## TPRM intake considerations

**Potential risk.** The agent can deploy software and execute commands at scale, so a stolen administrator session or overly broad policy could affect many devices. This is a capability-based scenario, not an allegation about the vendor.

**Questions and evidence to request.**

- Confirm the contracting entity, hosting model, management tenant, MSP and subcontractor access, supported endpoint groups, and any bundled remote-control products.
- Require MFA or SSO, scoped technician roles, script approval, remote-session controls, audit-log retention and export. Request screenshots or configuration exports from the proposed tenant.
- Map collected inventory, command output, credentials, file-transfer content, and personal data; obtain the DPA, region, retention, subprocessors, and incident-notification terms.
- Ask for current independent assurance evidence with service scope and exceptions, a penetration-test summary, resilience objectives, and evidence of vulnerability remediation.
- Define offboarding: revoke administrators and API tokens, disable remote sessions, remove agents and add-ons, export required logs, and confirm tenant-data deletion.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-05 through 2026-12-05 UTC and associated with the mapped CPE family; checked 2026-12-05T22:59:43Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

Reviewed research published in the past six calendar months:

- [More RMM Tools In the Wild](https://isc.sans.edu/diary/More+RMM+Tools+In+the+Wild/33400/) — 2026-10-06 UTC. SANS Internet Storm Center analyzed phishing-delivered Action1 files signed with a historical Action1 Corporation certificate; the tool itself is legitimate.
