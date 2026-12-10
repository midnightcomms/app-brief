---
title: WithSecure Elements Endpoint Protection
slug: withsecure-elements-endpoint-protection
category: endpoint-security
summary: Cloud-managed Elements EPP agents for Windows, Mac, and Linux servers, with optional EDR modules.
vendor: WithSecure
website: https://www.withsecure.com/en/solutions/software-and-services/endpoint-protection
updated: '2026-12-10'
updated_utc: '2026-12-10T15:50:53Z'
supported_os:
- name: Windows
  scope: Elements Agent for Computers and Servers; EPP Standard/Premium capabilities differ.
  source: https://support.withsecure.com/en/quick-start/elements-endpoint-protection/
  source_party: first-party
- name: macOS
  scope: Elements Agent for Computers (Mac); the Mac extension and features differ from Windows.
  source: https://support.withsecure.com/en/quick-start/elements-endpoint-protection/
  source_party: first-party
- name: Linux
  scope: Elements Linux Protection for servers, managed from Elements; package includes shared Linux Security 64
    components.
  source: https://support.withsecure.com/en/quick-start/elements-endpoint-protection/
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: fsulprothoster.exe
    role: Windows Elements EPP scanner host used by the wsulavprothoster service; shared Ultralight code across
      WithSecure products.
    source: https://support.withsecure.com/en/changelogs/agent-for-windows-and-server-2025-05-16-update/
    source_party: first-party
    detect: true
  - value: fshoster64.exe
    role: Windows WithSecure host process mentioned by vendor support, but shared across services/products.
    source: https://support.withsecure.com/de/support-articles/officeclicktorun-exe-was-blocked-from-changing-the-withsecure-process/
    source_party: first-party
    detect: false
  - value: wsconnectionchecker.exe
    role: Windows Elements EPP connectivity utility; user-invoked, not resident.
    source: https://support.withsecure.com/en/support-articles/performance-issues-caused-by-withsecure-endpoint-products/
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files (x86)\F-Secure\PSB\
    role: Vendor-documented Windows Elements EPP product root; legacy F-Secure naming remains.
    source: https://support.withsecure.com/en/support-articles/performance-issues-caused-by-withsecure-endpoint-products/
    source_party: first-party
    detect: true
  - value: C:\Program Files (x86)\F-Secure\PSB\ui\wsconnectionchecker.exe
    role: Product-scoped Windows diagnostic utility, context only.
    source: https://support.withsecure.com/en/support-articles/performance-issues-caused-by-withsecure-endpoint-products/
    source_party: first-party
    detect: false
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: wssettingsd
      role: Elements Agent for Mac settings daemon in the 26.3 release notes.
      source: https://support.withsecure.com/en/changelogs/agent-for-mac-2026-07-16-update/
      source_party: first-party
      detect: true
    - value: wsagent
      role: Elements Agent for Mac executable in vendor uninstall procedure; UI/extension control and may not stay
        running.
      source: https://support.withsecure.com/en/support-articles/how-to-perform-a-silent-uninstall-of-withsecure-client-security-for-mac-or-elements-epp-for-computers-mac-client/
      source_party: first-party
      detect: false
    paths:
    - value: /Applications/WithSecure/WithSecure Agent.app/Contents/MacOS/wsagent
      role: Vendor-documented Mac Elements Agent executable; user-facing/extension-control component.
      source: https://support.withsecure.com/en/support-articles/how-to-perform-a-silent-uninstall-of-withsecure-client-security-for-mac-or-elements-epp-for-computers-mac-client/
      source_party: first-party
      detect: false
    - value: /Library/WithSecure/
      role: Mac Elements product support root from vendor uninstaller path; not a standalone identity.
      source: https://support.withsecure.com/en/support-articles/how-to-perform-a-silent-uninstall-of-withsecure-client-security-for-mac-or-elements-epp-for-computers-mac-client/
      source_party: first-party
      detect: false
  Linux:
    processes:
    - value: fsma2
      role: Linux Protection central management agent, documented as a process and service; shared with Business
        Suite/standalone LS64.
      source: https://support.withsecure.com/userguides/data/pdf/wslinux-protection-adminguide-eng.pdf#page=41
      source_party: first-party
      detect: true
    paths:
    - value: /opt/f-secure/linuxsecurity/
      role: Vendor-documented Elements Linux Protection root; legacy F-Secure path naming.
      source: https://support.withsecure.com/userguides/data/pdf/wslinux-protection-adminguide-eng.pdf#page=41
      source_party: first-party
      detect: true
    - value: /opt/f-secure/linuxsecurity/bin/lsctl
      role: Linux Protection administration CLI; not resident service.
      source: https://support.withsecure.com/userguides/data/pdf/wslinux-protection-adminguide-eng.pdf#page=41
      source_party: first-party
      detect: false
recent_research: []
---

# WithSecure Elements Endpoint Protection

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:withsecure:elements_endpoint_protection:-:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=WithSecure%20Elements%20Endpoint%20Protection). NVD maps Elements Endpoint Protection as a family. Some historical records are under F-Secure or separate WithSecure product CPEs. The CPE alone does not distinguish EPP from optional EDR or determine installed OS modules.

## Application brief

[WithSecure Elements Endpoint Protection](https://support.withsecure.com/en/quick-start/elements-endpoint-protection/) is a centrally managed EPP service for Windows workstations/servers, Mac computers, and Linux servers. The [2026 solution overview](https://www.withsecure.com/wp-content/uploads/2026/04/WithSecure_Elements_Endpoint_Protection_Solution_Overview.pdf#page=7) separates Standard and Premium licensing; the same agent may carry optional EDR. [AV-TEST evaluated the 26.3/26.4 Windows product](https://www.av-test.org/en/antivirus/business-windows-client/windows-11/october-2026/withsecure-elements-endpoint-protection-26.3--26.4-262520/), independent evidence of current Windows deployment.

## Endpoint footprint

The [Windows agent changelog](https://support.withsecure.com/en/changelogs/agent-for-windows-and-server-2025-05-16-update/) identifies the `wsulavprothoster` service and executable `fsulprothoster.exe`. It is shared Ultralight code; combine it with the vendor-documented Elements EPP root `C:\Program Files (x86)\F-Secure\PSB\` and the installed product/service inventory. The [connectivity checker](https://support.withsecure.com/en/support-articles/performance-issues-caused-by-withsecure-endpoint-products/) is only a diagnostic utility.

For macOS, [Agent 26.3 release notes](https://support.withsecure.com/en/changelogs/agent-for-mac-2026-07-16-update/) name the `wssettingsd` component; the [uninstall procedure](https://support.withsecure.com/en/support-articles/how-to-perform-a-silent-uninstall-of-withsecure-client-security-for-mac-or-elements-epp-for-computers-mac-client/) gives `/Applications/WithSecure/WithSecure Agent.app/Contents/MacOS/wsagent`. `wsagent` can be invoked for extension control and is not necessarily resident. The [Linux Protection guide](https://support.withsecure.com/userguides/data/pdf/wslinux-protection-adminguide-eng.pdf#page=41) identifies `fsma2` as the central management process and lists Linux service units; it runs under `/opt/f-secure/linuxsecurity/`. The `fsma2` name is shared with other Linux Security 64 variants, so check the Elements subscription and package.

Reviewed 2026-12-10T15:50:53Z UTC. A shared agent name is a presence lead, not proof of an active EPP policy.

## Network telemetry

Elements agents communicate with tenant-controlled Elements services and update channels; the exact backend addresses can vary by region and configuration. [WithSecure recommends its local connectivity checker](https://support.withsecure.com/en/support-articles/performance-issues-caused-by-withsecure-endpoint-products/) for the deployed address set. Correlate observed agent egress with that output and Elements device registration; avoid a generic `withsecure.com` or `f-secure.com` domain match.

## Signing certificates

No product-scoped current code-signing certificate subject, serial, or fingerprint was verified for all three OS packages. Historical F-Secure branding in paths and process names does not establish the current signer. Collect live Authenticode/Apple signature and Linux package-signature evidence before enforcing signer-based detection.

## Company and iconography

[WithSecure's company history](https://www.withsecure.com/en/about-us/) traces the Finnish business to **1988** in **Helsinki** and dates the B2B **WithSecure** brand to **2022**, after the F-Secure consumer split. The [current product overview](https://www.withsecure.com/wp-content/uploads/2026/04/WithSecure_Elements_Endpoint_Protection_Solution_Overview.pdf#page=2) carries the WithSecure wordmark and Elements identity. Check the contracting entity and partner/MSP access.

## Analyst notes

Distinguish Elements EPP from Business Suite Client Security and Countercept, which share some Ultralight components. Validate the Elements product root, subscription, portal enrollment, profile, and licensed EDR features. Windows scanner and Linux management processes alone cannot prove protection state.

## TPRM intake considerations

**Potential risk.** Elements can inspect endpoint files and behavior, enforce policy, and collect telemetry centrally. Premium and EDR options increase the data and administrative surface.

**Questions and evidence to request.** Confirm Standard/Premium/EDR entitlements by OS, management region, endpoint telemetry and sample settings, retention, MSP roles and MFA, audit logs, service health, exclusion governance, response approval, update channel, Mac extension permissions, Linux server coverage, and offboarding.

## CVEs published in the past six months

**NVD count for mapped CPE: not established.** The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T15:50:53Z. A product-name NVD query returned no in-window CVEs, but the CPE-specific query did not complete; related F-Secure and shared-component mappings were not exhaustively reconciled. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

Reviewed research published in the past six calendar months as of 2026-12-10:

No product-scoped malware or vulnerability research story within the six-month review window was verified. Routine agent releases and service status incidents were not treated as threat findings.
