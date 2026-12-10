---
title: Deep Instinct Prevention for Endpoints
slug: deep-instinct-prevention
category: endpoint-security
summary: Deep learning endpoint prevention client for malware and ransomware, managed from Deep Instinct console.
vendor: Deep Instinct
website: https://www.deepinstinct.com/products/deep-instinct-prevention
updated: '2026-12-10'
updated_utc: '2026-12-10T16:01:32Z'
supported_os:
- name: Windows
  scope: Deep Instinct prevention agent and optional modules.
  source: https://www.deepinstinct.com/pdf-resource/blt78b6c90c13e9ba9a/6585dadb14672fe0b26f8875/DI_DS_DPE-20231215.pdf#page=2
  source_party: first-party
- name: macOS
  scope: Mac prevention agent with system extension/permissions.
  source: https://www.deepinstinct.com/pdf-resource/blt78b6c90c13e9ba9a/6585dadb14672fe0b26f8875/DI_DS_DPE-20231215.pdf#page=2
  source_party: first-party
- name: Linux
  scope: Linux prevention agent for supported distributions.
  source: https://www.deepinstinct.com/pdf-resource/blt78b6c90c13e9ba9a/6585dadb14672fe0b26f8875/DI_DS_DPE-20231215.pdf#page=2
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: DeepMgmtService.exe
    role: Windows management service.
    source: https://www.cyberforcesecurity.com/downloads/DeploymentGuide_4.0.pdf#page=19
    source_party: third-party
    detect: true
  - value: DeepStaticService.exe
    role: Windows static malware prevention component.
    source: https://www.cyberforcesecurity.com/downloads/DeploymentGuide_4.0.pdf#page=19
    source_party: third-party
    detect: true
  - value: DeepNetworkService.exe
    role: Windows network component; module-dependent.
    source: https://www.cyberforcesecurity.com/downloads/DeploymentGuide_4.0.pdf#page=19
    source_party: third-party
    detect: false
  paths:
  - value: C:\Program Files\DeepInstinct\
    role: Windows product install root in the deployment guide.
    source: https://www.cyberforcesecurity.com/downloads/DeploymentGuide_4.0.pdf#page=19
    source_party: third-party
    detect: true
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: DeepInstinctClassifier
      role: Mac classification executable.
      source: https://www.cyberforcesecurity.com/downloads/DeploymentGuide_4.0.pdf#page=19
      source_party: third-party
      detect: true
    - value: DeepInstinctRansomSvc
      role: Mac ransomware service component, optional.
      source: https://www.cyberforcesecurity.com/downloads/DeploymentGuide_4.0.pdf#page=19
      source_party: third-party
      detect: false
    paths:
    - value: /Library/DeepInstinct/Executables/DeepInstinctClassifier
      role: Mac classifier executable path.
      source: https://www.cyberforcesecurity.com/downloads/DeploymentGuide_4.0.pdf#page=19
      source_party: third-party
      detect: true
  Linux:
    processes:
    - value: DeepNetworkService
      role: Linux service name; confirm executable mapping on installed build.
      source: https://www.cyberforcesecurity.com/downloads/DeploymentGuide_4.0.pdf#page=121
      source_party: third-party
      detect: false
    - value: DeepSAService
      role: Linux service name; confirm executable mapping on installed build.
      source: https://www.cyberforcesecurity.com/downloads/DeploymentGuide_4.0.pdf#page=121
      source_party: third-party
      detect: false
    paths:
    - value: /opt/deepinstinct/bin/DeepCLI
      role: Linux on-demand CLI, not a resident agent detector.
      source: https://www.cyberforcesecurity.com/downloads/DeploymentGuide_4.0.pdf#page=121
      source_party: third-party
      detect: false
recent_research: []
---

# Deep Instinct Prevention for Endpoints

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Deep%20Instinct%20Prevention%20for%20Endpoints). No exact current Deep Instinct Prevention for Endpoints CPE was established; OEM and platform names should not be mapped to this branded agent.

## Application brief

Deep Instinct Prevention for Endpoints is a prevention client that applies its model before execution and can add ransomware and network protection modules. The [product data sheet](https://www.deepinstinct.com/pdf-resource/blt78b6c90c13e9ba9a/6585dadb14672fe0b26f8875/DI_DS_DPE-20231215.pdf#page=2) lists Windows, Mac, and Linux; exact capability and sensor package differ by OS.

## Endpoint footprint

A [rehosted vendor deployment guide](https://www.cyberforcesecurity.com/downloads/DeploymentGuide_4.0.pdf#page=19) lists Windows `DeepMgmtService.exe`, `DeepStaticService.exe`, and optional `DeepNetworkService.exe` beneath `C:\Program Files\DeepInstinct\`. It also documents Mac `DeepInstinctClassifier` under `/Library/DeepInstinct/Executables/`. The [Linux service section](https://www.cyberforcesecurity.com/downloads/DeploymentGuide_4.0.pdf#page=121) names `DeepNetworkService.service` and `DeepSAService.service`, and `/opt/deepinstinct/bin/DeepCLI`; the CLI is not a resident process. The Linux service-to-executable mapping remains unverified, so no Linux process detector is generated. Reviewed 2026-12-10T16:01:32Z UTC.

## Network telemetry

Management and model-update destinations depend on tenant and relay configuration. Do not convert the public `deepinstinct.com` base domain into an agent egress detector without a product-scoped FQDN.

## Signing certificates

The [Mac deployment guide](https://support.addigy.com/hc/en-us/articles/4406899254931-Installing-Deep-Instinct-via-Addigy) lists Apple Team ID `MV9BR98H24`, but this is not a current leaf certificate serial. No current Windows signer or certificate digest was established. Verify installed packages.

## Company and iconography

[Deep Instinct](https://www.deepinstinct.com/about-us) dates founding to 2015, with Israeli roots and U.S. operations. Its current purple/black brand and endpoint product mark appear on the product page; verify current legal contracting entity.

## Analyst notes

The rehosted guide is older and some services are module-dependent. Distinguish Deep Instinct branded client from an OEM engine embedded in another vendor product. Do not use Linux service names as process binaries.

## TPRM intake considerations

**Potential risk.** The client may inspect files before execution and enforce quarantine. Model updates, sample upload, admin control, and OS extension privileges warrant assessment.

**Questions and evidence to request.** Request supported build/OS matrix, installed modules, model update validation, cloud region, telemetry and samples, retention, response and exclusions, admin MFA/audit, Mac extension Team ID, Linux service files, rollback, and offboarding.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T16:01:32Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

Reviewed research published in the past six calendar months as of 2026-12-10:

No product-scoped threat or vulnerability research story in the six-month window passed this review.
