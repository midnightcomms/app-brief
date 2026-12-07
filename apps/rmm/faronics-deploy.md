---
title: Faronics Deploy
slug: faronics-deploy
vendor: Faronics Corporation
website: https://www.faronics.com/faronics-deploy-faqs
summary: Cloud RMM for software deployment, patching, inventory and remote control through a Windows/macOS
  agent.
category: rmm
supported_os:
- name: Windows
  scope: Faronics Deploy Agent installer and cloud service.
  source: https://docs.faronics.com/faronicsdeploy/get-started-1/quick-start/pre-requisites/install-deploy-agents/windows-install-guide
  source_party: first-party
- name: macOS
  scope: Faronics Deploy macOS agent support claimed in vendor FAQ.
  source: https://www.faronics.com/faronics-deploy-faqs
  source_party: first-party
indicators:
  binaries:
  - value: FaronicsDeployAgent.exe
    role: Deploy installer image identified in product-specific static research.
    source: https://lolrmm.io/tools/faronics-deploy/
    source_party: third-party
  - value: FWAService.exe
    role: Deploy/Cloud shared service host; use only with Deploy-specific path.
    source: https://lolrmm.io/tools/faronics-deploy/
    source_party: third-party
  paths:
  - value: C:\Program Files (x86)\Faronics\Faronics Deploy Agent\FaronicsDeployAgent.exe
    role: Deploy-specific installer image path.
    source: https://lolrmm.io/tools/faronics-deploy/
    source_party: third-party
  - value: C:\Program Files (x86)\Faronics\Faronics Deploy Agent\FWAService.exe
    role: Shared Faronics service in Deploy-specific directory.
    source: https://lolrmm.io/tools/faronics-deploy/
    source_party: third-party
  domains: []
  certificates: []
windows_process_path_guard: true
recent_research: []
updated: '2026-12-07'
updated_utc: '2026-12-07T13:06:26Z'
---

# Faronics Deploy

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=faronics%20deploy). No exact product CPE was verified from the available NVD query at review time; the API was rate-limited for some searches. This is not evidence of absence or zero CVEs.

## Application brief

Faronics Deploy provides a cloud console for Windows and macOS device software installation, operating-system deployment, patching, inventory and integrated remote support. [LOLRMM](https://lolrmm.io/) includes this product in its RMM catalog; endpoint details below are separately scoped to their cited sources.

## Endpoint footprint

Product-scoped LOLRMM static research identifies `FaronicsDeployAgent.exe` and `FWAService.exe` under `C:\Program Files (x86)\Faronics\Faronics Deploy Agent\`. FWAService can also belong to other Faronics products, so the path is required. Vendor instructions independently describe the Deploy agent installation. macOS is vendor-supported, but a stable resident macOS process/path was not verified for this card.

## Operating system support

Windows: Faronics Deploy Agent installer and cloud service.; macOS: Faronics Deploy macOS agent support claimed in vendor FAQ.

## Network telemetry

Vendor support lists Faronics Deploy hostnames and regional cloud infrastructure; the console is `deploy.faronics.com`. Agent destinations vary by region and remote-control feature, so no single exact host is promoted to a universal network detection.

## Signing certificates

LOLRMM observed `Faronics Corporation` as Authenticode signer for a reviewed Windows sample. This is a scoped signer observation, not a timeless leaf certificate; verify the installed build and chain.

## Company and iconography

Faronics Corporation was founded in 1996 and is based in Vancouver, Canada according to its company overview. The vendor site provides its current corporate logo and Deploy product mark.

## Analyst notes

LOLRMM reports signed agent installers in phishing campaigns. Inspect who enrolled the device, whether the tenant belongs to your MSP, software deployment jobs and Remote Pro session audit trails.

## TPRM intake considerations

Request tenant ownership and regional data handling, SSO/MFA, technician roles, software package approval, remote session consent, audit/export retention, agent update and signing controls, breach notice, support access and uninstall/offboarding.

**Intake evidence requests**

- Which Faronics Deploy tenant and cloud region will contain managed-device data?
- Show technician MFA/RBAC and approval for software packages and Remote Pro sessions.
- Provide deployment/remote-control audit retention and the current agent signing chain.
- How are devices removed, packages revoked and local Deploy agents uninstalled?

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T13:06:26Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat intelligence or security research article published in the past six months was verified during this review. This is a research gap, not a claim of no abuse.

## Credits and sources

- [Faronics Deploy static research](https://lolrmm.io/tools/faronics-deploy/) (Third Party)
- [Faronics Deploy installation](https://docs.faronics.com/faronicsdeploy/get-started-1/quick-start/pre-requisites/install-deploy-agents/windows-install-guide) (First Party)
- [Faronics overview](https://www.faronics.com/company/overview) (First Party)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (Third party)
