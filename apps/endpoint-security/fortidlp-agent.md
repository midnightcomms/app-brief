---
title: FortiDLP Agent
slug: fortidlp-agent
category: endpoint-security
summary: Separate Fortinet DLP endpoint agent with Jazz Networks and Ava/Reveal package lineage on Windows, macOS,
  and Linux.
vendor: Fortinet
website: https://www.fortinet.com/products/endpoint-security/fortidlp
supported_os:
- name: Windows
  scope: FortiDLP Agent 12.5.x for supported Windows desktops.
  source: https://docs.fortinet.com/document/fortidlp/latest/fortidlp-agent-deployment-guide/490006/fortidlp-agent-requirements
  source_party: first-party
- name: macOS
  scope: FortiDLP Agent 12.5.x for macOS 13 through 26.
  source: https://docs.fortinet.com/document/fortidlp/latest/fortidlp-agent-deployment-guide/490006/fortidlp-agent-requirements
  source_party: first-party
- name: Linux
  scope: FortiDLP Agent 12.5.x for Ubuntu Desktop and RHEL Workstation.
  source: https://docs.fortinet.com/document/fortidlp/latest/fortidlp-agent-deployment-guide/490006/fortidlp-agent-requirements
  source_party: first-party
indicators:
  binaries:
  - value: agent.exe
    role: Core Windows DLP agent; generic filename guarded by path
    source: https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/0f5e88c4-380c-11f1-b31d-02356ffb40d9/FortiDLP_Agent_Deployment_Guide.pdf
    source_party: first-party
  - value: winsuper.exe
    role: Windows helper from Jazz lineage
    source: https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/0f5e88c4-380c-11f1-b31d-02356ffb40d9/FortiDLP_Agent_Deployment_Guide.pdf
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files\Jazz Networks\Agent\agent.exe
    role: Core Windows DLP agent; generic filename guarded by path
    source: https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/0f5e88c4-380c-11f1-b31d-02356ffb40d9/FortiDLP_Agent_Deployment_Guide.pdf
    source_party: first-party
  - value: C:\Program Files\Jazz Networks\Agent\service\winsuper.exe
    role: Windows helper from Jazz lineage
    source: https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/0f5e88c4-380c-11f1-b31d-02356ffb40d9/FortiDLP_Agent_Deployment_Guide.pdf
    source_party: first-party
    detect: false
  domains: []
  certificates: []
windows_process_path_guard: true
platform_indicators:
  macOS:
    processes:
    - value: FortiDLP Agent
      role: Mac agent GUI
      source: https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/0f5e88c4-380c-11f1-b31d-02356ffb40d9/FortiDLP_Agent_Deployment_Guide.pdf
      source_party: first-party
    - value: FortiDLP Agent Helper
      role: Mac helper
      source: https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/0f5e88c4-380c-11f1-b31d-02356ffb40d9/FortiDLP_Agent_Deployment_Guide.pdf
      source_party: first-party
      detect: false
    - value: contentng
      role: Mac content engine from Ava/Reveal lineage
      source: https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/0f5e88c4-380c-11f1-b31d-02356ffb40d9/FortiDLP_Agent_Deployment_Guide.pdf
      source_party: first-party
      detect: false
    paths:
    - value: /Applications/FortiDLP Agent.app/Contents/MacOS/FortiDLP Agent
      role: Mac agent GUI
      source: https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/0f5e88c4-380c-11f1-b31d-02356ffb40d9/FortiDLP_Agent_Deployment_Guide.pdf
      source_party: first-party
    - value: /Applications/FortiDLP Agent.app/Contents/Library/LoginItems/FortiDLP Agent Helper.app/Contents/MacOS/FortiDLP
        Agent Helper
      role: Mac helper
      source: https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/0f5e88c4-380c-11f1-b31d-02356ffb40d9/FortiDLP_Agent_Deployment_Guide.pdf
      source_party: first-party
      detect: false
    - value: /Library/Application Support/Ava/Reveal/contentng/contentng
      role: Mac content engine from Ava/Reveal lineage
      source: https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/0f5e88c4-380c-11f1-b31d-02356ffb40d9/FortiDLP_Agent_Deployment_Guide.pdf
      source_party: first-party
      detect: false
  Linux:
    processes:
    - value: jazz-agent
      role: Linux DLP agent
      source: https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/0f5e88c4-380c-11f1-b31d-02356ffb40d9/FortiDLP_Agent_Deployment_Guide.pdf
      source_party: first-party
    - value: jazzbrowsermessenger
      role: Linux browser helper
      source: https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/0f5e88c4-380c-11f1-b31d-02356ffb40d9/FortiDLP_Agent_Deployment_Guide.pdf
      source_party: first-party
      detect: false
    paths:
    - value: /usr/local/jazz/bin/jazz-agent
      role: Linux DLP agent
      source: https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/0f5e88c4-380c-11f1-b31d-02356ffb40d9/FortiDLP_Agent_Deployment_Guide.pdf
      source_party: first-party
    - value: /usr/sbin/jazz-agent
      role: Alternate Linux agent image
      source: https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/0f5e88c4-380c-11f1-b31d-02356ffb40d9/FortiDLP_Agent_Deployment_Guide.pdf
      source_party: first-party
    - value: /usr/local/jazz/libexec/jazzbrowsermessenger
      role: Linux browser helper
      source: https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/0f5e88c4-380c-11f1-b31d-02356ffb40d9/FortiDLP_Agent_Deployment_Guide.pdf
      source_party: first-party
      detect: false
recent_research: []
updated: '2026-12-22'
updated_utc: '2026-12-22T22:23:02Z'
---

# FortiDLP Agent

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:fortinet:fortidlp_agent:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=FortiDLP%20Agent). NVD uses a FortiDLP Agent CPE family; scope historical advisories to the affected OS and versions. Do not transfer findings to FortiClient or the FortiDLP Cloud console.

## Application brief

FortiDLP Agent is an endpoint data-protection product acquired into Fortinet with legacy Jazz Networks and Ava/Reveal names. It monitors content and user actions for DLP policy and can block risky transfers. It is a distinct installed package from FortiClient and FortiEDR Collector, even when integrated with FortiClient EMS.

## Endpoint footprint

### Windows endpoint files

| Image or path | Role and detection scope | Evidence |
| --- | --- | --- |
| `C:\Program Files\Jazz Networks\Agent\agent.exe` | Core Windows DLP agent; generic filename guarded by path | [vendor](https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/0f5e88c4-380c-11f1-b31d-02356ffb40d9/FortiDLP_Agent_Deployment_Guide.pdf) |
| `C:\Program Files\Jazz Networks\Agent\service\winsuper.exe` | Windows helper from Jazz lineage (context only) | [vendor](https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/0f5e88c4-380c-11f1-b31d-02356ffb40d9/FortiDLP_Agent_Deployment_Guide.pdf) |

### macOS endpoint files

| Image or path | Role and detection scope | Evidence |
| --- | --- | --- |
| `/Applications/FortiDLP Agent.app/Contents/MacOS/FortiDLP Agent` | Mac agent GUI | [vendor](https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/0f5e88c4-380c-11f1-b31d-02356ffb40d9/FortiDLP_Agent_Deployment_Guide.pdf) |
| `/Applications/FortiDLP Agent.app/Contents/Library/LoginItems/FortiDLP Agent Helper.app/Contents/MacOS/FortiDLP Agent Helper` | Mac helper (context only) | [vendor](https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/0f5e88c4-380c-11f1-b31d-02356ffb40d9/FortiDLP_Agent_Deployment_Guide.pdf) |
| `/Library/Application Support/Ava/Reveal/contentng/contentng` | Mac content engine from Ava/Reveal lineage (context only) | [vendor](https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/0f5e88c4-380c-11f1-b31d-02356ffb40d9/FortiDLP_Agent_Deployment_Guide.pdf) |

### Linux endpoint files

| Image or path | Role and detection scope | Evidence |
| --- | --- | --- |
| `/usr/local/jazz/bin/jazz-agent` | Linux DLP agent | [vendor](https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/0f5e88c4-380c-11f1-b31d-02356ffb40d9/FortiDLP_Agent_Deployment_Guide.pdf) |
| `/usr/sbin/jazz-agent` | Alternate Linux agent image | [vendor](https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/0f5e88c4-380c-11f1-b31d-02356ffb40d9/FortiDLP_Agent_Deployment_Guide.pdf) |
| `/usr/local/jazz/libexec/jazzbrowsermessenger` | Linux browser helper (context only) | [vendor](https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/0f5e88c4-380c-11f1-b31d-02356ffb40d9/FortiDLP_Agent_Deployment_Guide.pdf) |

## Network telemetry

The agent enrolls to FortiDLP Cloud over TLS and exchanges policy and events. The publisher gives an `agent show comms` diagnostic and discusses certificate enrollment. Correlate the Jazz agent process and configured FortiDLP tenant endpoint; do not use broad `fortinet.com` traffic as a product-presence detector.

## Signing certificates

The Fortinet deployment guide says Windows agents are signed and Mac agents use Apple Developer ID, but the reviewed public text does not establish the exact current subject or fingerprint. The `Jazz Networks` folder is lineage, not a verified signer name.

## Company and iconography

[Fortinet SEC filings](https://www.sec.gov/Archives/edgar/data/1262039/000126203923000010/ftnt-20221231.htm) record U.S. incorporation in 2000. Product iconography is FortiDLP branding in the current product site, while endpoint folders retain Jazz/Ava names from prior development.

## Analyst notes

The generic Windows `agent.exe` must be scoped to `C:\Program Files\Jazz Networks\Agent`. On Mac, optional Reveal/Ava helpers may appear alongside FortiDLP and should not be a sole determinant. Linux `jazz-agent` is a stronger package-specific clue. No FortiClient processes are included in this card.

## TPRM intake considerations

**Potential risk.** DLP can inspect sensitive content and user activity, and local components may require high privileges or a kernel module. Misconfigured policies can block transfers or collect excess data.

**Questions and evidence to request.** Request product edition/version, enabled collectors by OS, sensitive-data classes, retention and region, encryption and transfer controls, enrollment certificate lifecycle, admin MFA and roles, browser integration, secure boot/module behavior, update signatures, exceptions, incident notice, and uninstall/exit process.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-22 through 2026-12-22 UTC and associated with the mapped CPE family; checked 2026-12-22T22:10:05Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

No product-specific security or malware research story was verified in the six-month review window. Recheck current advisories and incident research before treating this as exhaustive.
