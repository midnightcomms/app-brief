---
title: Bitdefender GravityZone Endpoint Security Tools
slug: bitdefender-gravityzone-best
category: endpoint-security
summary: GravityZone-managed endpoint prevention agent with malware, exploit, and behavioral protection modules.
vendor: Bitdefender
website: https://www.bitdefender.com/en-us/business/gravityzone-platform/
updated: '2026-12-10'
updated_utc: '2026-12-10T16:17:00Z'
supported_os:
- name: Windows
  scope: Bitdefender Endpoint Security Tools (BEST); modules vary by license and policy.
  source: https://www.bitdefender.com/business/support/en/77211-376358-security-agents.html
  source_party: first-party
- name: macOS
  scope: Bitdefender Endpoint Security for Mac under GravityZone; Mac component layout differs from Windows.
  source: https://www.bitdefender.com/business/support/en/77211-376358-security-agents.html
  source_party: first-party
- name: Linux
  scope: Bitdefender Endpoint Security Tools for Linux; supported distributions and modules vary.
  source: https://www.bitdefender.com/business/support/en/77211-376358-security-agents.html
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: EPSecurityService.exe
    role: Windows BEST security service; vendor names this process in agent-installation guidance.
    source: https://www.bitdefender.com/business/support/en/77209-157497-install-security-agents---standard-procedure.html
    source_party: first-party
    detect: true
  - value: EPUpdateService.exe
    role: Windows BEST update service; vendor names this process in agent-installation guidance.
    source: https://www.bitdefender.com/business/support/en/77209-157497-install-security-agents---standard-procedure.html
    source_party: first-party
    detect: true
  - value: EPProtectedService.exe
    role: Windows BEST protected service; vendor names this process in agent-installation guidance.
    source: https://www.bitdefender.com/business/support/en/77209-157497-install-security-agents---standard-procedure.html
    source_party: first-party
    detect: true
  - value: epconsole.exe
    role: Windows BEST console component, which may be absent or idle in headless deployments.
    source: https://www.bitdefender.com/business/support/en/77209-157497-install-security-agents---standard-procedure.html
    source_party: first-party
    detect: false
  - value: bdredline.exe
    role: Windows BEST installation/diagnostic component; not a stable resident presence indicator.
    source: https://www.bitdefender.com/business/support/en/77209-157497-install-security-agents---standard-procedure.html
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files\Bitdefender\Endpoint Security\
    role: Vendor-documented Windows BEST install directory; customized packages may differ.
    source: https://www.bitdefender.com/business/support/en/77209-36849-using-the-command-line-interface.html
    source_party: first-party
    detect: true
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: BDLDaemon
      role: Mac BEST daemon name; shared with other Bitdefender editions and VIPRE Cloud Mac, so corroborate package ownership and GravityZone enrollment.
      source: https://www.bitdefender.com/business/support/en/77211-78218-macos-agent.html
      source_party: first-party
      detect: false
    paths:
    - value: /Library/Bitdefender/AVP/product/bin/BDLDaemon.app
      role: Mac agent daemon application bundle; historic macOS 10.14 procedure, confirm current layout.
      source: https://www.bitdefender.com/business/support/en/77209-157543-allow-full-disk-access-to-bitdefender-endpoint-security-for-mac-in-macos-mojave--10-14-.html
      source_party: first-party
      detect: false
    - value: /Library/Bitdefender/AVP/product/bin/EndpointSecurityforMac.app
      role: Mac agent user interface bundle; historic procedure, context only.
      source: https://www.bitdefender.com/business/support/en/77209-157543-allow-full-disk-access-to-bitdefender-endpoint-security-for-mac-in-macos-mojave--10-14-.html
      source_party: first-party
      detect: false
  Linux:
    processes:
    - value: bdsecd
      role: Linux BEST daemon binary; vendor documents its path in the Security Container deployment.
      source: https://www.bitdefender.com/business/support/en/77209-527826-container-protection--deployed-through-a-security-container-.html
      source_party: first-party
      detect: true
    paths:
    - value: /opt/bitdefender-security-tools/bin/bdsecd
      role: Linux BEST daemon in the vendor Security Container deployment; verify standard-package layout.
      source: https://www.bitdefender.com/business/support/en/77209-527826-container-protection--deployed-through-a-security-container-.html
      source_party: first-party
      detect: false
    - value: /opt/bitdefender-security-tools/bin/bduitool
      role: Vendor-documented Linux command-line utility; tool invocation is not resident agent evidence.
      source: https://www.bitdefender.com/business/support/en/77211-157515-bitdefender-endpoint-security-tools-for-linux-quick-start-guide.html
      source_party: first-party
      detect: false
recent_research: []
---

# Bitdefender GravityZone Endpoint Security Tools

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:bitdefender:endpoint_security_tools:*:*:*:*:*:windows:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Bitdefender%20Endpoint%20Security%20Tools). NVD names Endpoint Security Tools for Windows. This CPE does not establish Linux or macOS vulnerability coverage, and GravityZone console/server issues are separate.

## Application brief

[Bitdefender GravityZone](https://www.bitdefender.com/en-us/business/gravityzone-platform/) centrally manages BEST agents. Agent policies can combine malware scanning, behavior and exploit prevention, content controls, and response actions; the installed modules depend on license, OS, and tenant configuration. An agent process establishes an installed component, not which GravityZone features are active. [AV-Comparatives included GravityZone Business Security Premium in its 2026 business test](https://av-comparatives.org/tests/business-security-test-august-september-2026-factsheet/) and Bitdefender in its [2026 EPR test](https://av-comparatives.org/endpoint-prevention-response-epr-test-2026/).

## Endpoint footprint

The [vendor Windows installer guide](https://www.bitdefender.com/business/support/en/77209-157497-install-security-agents---standard-procedure.html) names `EPSecurityService.exe`, `EPUpdateService.exe`, `EPProtectedService.exe`, `epconsole.exe`, and `bdredline.exe`. The first three are service presence leads. The latter two are component or installer/context names and are not enabled as persistent detections. The [Windows CLI guide](https://www.bitdefender.com/business/support/en/77209-36849-using-the-command-line-interface.html) uses `C:\Program Files\Bitdefender\Endpoint Security\`.

For macOS, [current BEST release notes](https://www.bitdefender.com/business/support/en/77211-78218-macos-agent.html) still name `BDLDaemon`, and an older [Full Disk Access procedure](https://www.bitdefender.com/business/support/en/77209-157543-allow-full-disk-access-to-bitdefender-endpoint-security-for-mac-in-macos-mojave--10-14-.html) identifies `BDLDaemon.app` and `EndpointSecurityforMac.app` under `/Library/Bitdefender/AVP/product/bin/`. The path comes from a macOS 10.14 procedure and requires current-build confirmation. `BDLDaemon` alone does not identify BEST: [VIPRE Cloud Agent for Mac](https://vipre.helpjuice.com/cloud-agent-macOS/cloud-agent-macos-install) and [Bitdefender consumer Antivirus for Mac](https://www.bitdefender.com/consumer/support/answer/1728/) also document it. Mac process and path entries remain context only until package identity and GravityZone enrollment are verified. For Linux, the [Security Container procedure](https://www.bitdefender.com/business/support/en/77209-527826-container-protection--deployed-through-a-security-container-.html) names `bdsecd` at `/opt/bitdefender-security-tools/bin/bdsecd`; the [Linux quick start](https://www.bitdefender.com/business/support/en/77211-157515-bitdefender-endpoint-security-tools-for-linux-quick-start-guide.html) separately documents the `bduitool` administration command. The Linux daemon path comes from the container packaging procedure and needs confirmation against a standard local BEST package.

Reviewed 2026-12-10T16:17:00Z UTC. The process list is not exhaustive across historical builds or optional modules.

## Network telemetry

The reviewed documentation did not establish a stable agent-only destination that applies to every GravityZone tenant. Do not hunt on `bitdefender.com` alone. Verify the tenant's current communication and relay configuration, then correlate `DeviceNetworkEvents` with the observed signed agent process, destination hostname, and proxy route. Some deployments use on-premises relays or private update sources.

## Signing certificates

A [third-party historical `EPSecurityService.exe` sample](https://www.freefixer.com/library/file/epsecurityservice.exe-286495/) reports the Windows signer **Bitdefender SRL**. It is not a current certificate assertion. No current leaf serial, validity period, and SHA-256 certificate fingerprint were verified. Inspect the observed file signature and chain before treating this name as authoritative for a live endpoint.

## Company and iconography

Bitdefender is a Romanian security company founded in **2001**, as described in its [company materials](https://www.bitdefender.com/en-us/trusted/). The product is presented with the Bitdefender shield and GravityZone branding on the [official product site](https://www.bitdefender.com/en-us/business/gravityzone-platform/); use that site for current marks and naming. The contracting entity, deployment region, and any managed-service reseller should be checked per tenant.

## Analyst notes

Correlate a BEST process with the expected install directory, file hash, current signer, service registration, tenant ownership, and the installed policy. Linux `bdsecd` and Mac `BDLDaemon` paths are version/package-sensitive. The Mac name is shared across products, so it is not an automatic BEST detector.

## TPRM intake considerations

**Potential risk.** BEST has privileged file and process visibility and may submit suspicious artifacts to cloud services, depending on policy. GravityZone operators may perform endpoint response actions. Assess the actual tenant edition, configured modules, and administrative roles.

**Questions and evidence to request.** Confirm data-region and retention controls for endpoint events and submitted files, operator MFA and RBAC, delegated MSP access, tamper protection, update relays, exclusions, response approval, log export, incident notification terms, and the offboarding method for all three OS packages.

## CVEs published in the past six months

**NVD count for mapped CPE: not established.** The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T15:40:12Z. The six-month CPE-specific NVD API query could not be completed in this review; a product keyword query returned no in-window results, but that does not establish a zero CPE count. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

Reviewed research published in the past six calendar months as of 2026-12-10:

No product-specific malware or security-research story within the six-month window passed this review. A missing link is not a finding of no risk.
