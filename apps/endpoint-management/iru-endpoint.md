---
title: Iru Endpoint (formerly Kandji)
slug: iru-endpoint
vendor: Kandji, Inc. (Iru)
website: https://www.iru.com/
summary: Cross-platform endpoint management platform with Mac and Windows agents; Kandji is the legacy
  name.
category: endpoint-management
supported_os:
- name: macOS
  scope: Iru Agent for Mac manages enrolled Macs; current Iru bundle retains some Kandji-named executables.
  source: https://www.iru.com/updates/all
  source_party: first-party
- name: Windows
  scope: Iru Windows Endpoint Agent supports software deployment, inventory and remediation; exact installed
    process/path require confirmation.
  source: https://www.iru.com/updates/2026/12/02/windows-endpoint-agent-1-27-8/
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
recent_research:
- title: A Mac security tool that quietly turns itself off and any student could trigger it
  url: https://rsoc.utexas.edu/news/mac-security-tool-quietly-turns-itself-and-any-student-could-trigger-it
  published_utc: '2026-06-29'
  scope_note: University of Texas security commentary on the former Kandji Mac-agent issue CVE-2026-39118;
    the vendor fixed the issue in 4.7.5 (5374).
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Iru%20Endpoint%20Kandji%20Agent
  scope_note: No exact current Iru Endpoint/Kandji Mac agent CPE was confirmed. The specific Mac agent
    CVE is listed from the vendor release note and CVE record; do not apply it to the Windows agent or
    infer a CPE-wide count.
cve_snapshot:
  checked_utc: '2026-12-08T22:14:53Z'
  window_start_utc: '2026-06-08'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cve_basis: product-mention
  cves:
  - id: CVE-2026-39118
    published_utc: '2026-06-15'
    summary: Mac Kandji Agent before 4.7.5 (5374) allowed a local user to invoke restricted functionality
      through insufficient client validation.
    score: 6.1
    score_version: '3.1'
    severity: MEDIUM
    evidence_url: https://www.iru.com/updates/2026/03/25/agent-4-7-5-5374
    scope_note: Publisher scores 6.1 Medium; a CVE-program ADP record scores 8.4 High. Scope is the pre-4.7.5
      Mac agent; the fix was released March 25 before June disclosure.
updated: '2026-12-08'
updated_utc: '2026-12-08T22:18:24Z'
platform_indicators:
  macOS:
    processes:
    - value: kandji-library-manager
      role: Iru Library Manager helper still using the Kandji executable name; match its Iru bundle path.
      source: https://www.elastic.co/guide/en/security/current/local-account-creation-via-sysadminctl.html
      source_party: third-party
    - value: kandji-parameter-agent
      role: Observed Iru parameter helper executable; version-scoped third-party observation.
      source: https://www.bytetally.app/en/process/kandji-parameter-agent/
      source_party: third-party
      detect: false
    - value: kandji
      role: Legacy Kandji Agent CLI basename; not verified as current Iru agent executable.
      source: https://support.kandji.io/kb/kandji-agent-command-line-interface
      source_party: first-party
      detect: false
    paths:
    - value: /Library/Iru/Iru Agent.app/Contents/Helpers/Iru Library Manager.app/Contents/MacOS/kandji-library-manager
      role: Iru bundle helper path recorded in Elastic macOS detection exceptions.
      source: https://www.elastic.co/guide/en/security/current/local-account-creation-via-sysadminctl.html
      source_party: third-party
    - value: /Library/Iru/Iru Agent.app/Contents/Helpers/Iru Parameter Agent.app/Contents/MacOS/kandji-parameter-agent
      role: Observed Iru Parameter Agent path; validate against local installed version.
      source: https://www.bytetally.app/en/process/kandji-parameter-agent/
      source_party: third-party
      detect: false
    - value: /usr/local/bin/kandji
      role: Legacy Kandji Agent CLI path; migration persistence not established.
      source: https://support.kandji.io/kb/kandji-agent-command-line-interface
      source_party: first-party
      detect: false
---

# Iru Endpoint (formerly Kandji)

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Iru%20Endpoint%20Kandji%20Agent). No exact current Iru Endpoint/Kandji Mac agent CPE was confirmed. The specific Mac agent CVE is listed from the vendor release note and CVE record; do not apply it to the Windows agent or infer a CPE-wide count.

## Application brief

Iru Endpoint is the endpoint management component of the platform formerly called Kandji. The current product supports Mac and Windows fleet enrollment, policy, application deployment, inventory and remediation, while Apple mobile-device management is a separate MDM scope. Mac Agent helpers can retain `kandji` executable identifiers under the new Iru app bundle. This card treats Kandji as an alias and legacy deployment lineage, not a second application.

## Endpoint footprint

Iru publishes current Mac and Windows Endpoint Agent releases. Elastic’s macOS rule exceptions record `/Library/Iru/Iru Agent.app/Contents/Helpers/Iru Library Manager.app/Contents/MacOS/kandji-library-manager`, corroborated by an independent per-process product review. A separate review observed `kandji-parameter-agent` under the Iru Agent bundle, while the vendor’s deprecated Kandji documentation names `/usr/local/bin/kandji` for its legacy CLI. The first path is a current Mac detection lead; the latter two are version or migration context. The Windows package is supported, but no exact installed Windows service process or folder was verified, so no Windows process/path rule is emitted. Linux endpoint support was not established.

## Operating system support

- **macOS:** Iru Agent for Mac manages enrolled computers; current bundles retain some Kandji-named helper executables ([publisher release history](https://www.iru.com/updates/all), first party).
- **Windows:** Iru Windows Endpoint Agent supports software deployment, inventory and remediation; an exact installed process/path was not verified ([December 2026 release](https://www.iru.com/updates/2026/12/02/windows-endpoint-agent-1-27-8/), first party).
- **Linux:** [Iru labels Linux management “coming soon”](https://www.iru.com/solutions/linux); no Linux agent presence is claimed or detected.

## Network telemetry

The [publisher's enterprise-network guide](https://support.kandji.io/kb/using-kandji-on-enterprise-networks) lists outbound TCP 443 for Mac MDM/agent communication with a tenant-specific `UUID.web-api.kandji.io` host, plus S3 and managed-library hosts for software distribution. The guide says the Mac agent uses certificate pinning. An old Kandji tenant hostname may remain during Iru migration, but its UUID is customer-specific; generic `iru.com`, `kandji.io`, and S3 browsing are not endpoint-presence indicators. Correlate the current Iru bundle with tenant enrollment, check-ins, assigned Library Items, and administrator audit records.

## Signing certificates

No current code-signing certificate or Apple Team ID for the Iru Agent bundle, and no Authenticode signer for the Windows Endpoint Agent, were independently verified. Record signing identity from an actual deployed package before using it in detection logic.

## Company and iconography

Kandji, Inc. was founded in 2018 and rebranded to Iru in 2025; the company announced the Iru launch from Miami, United States. Its current visual identity uses the Iru wordmark, while older Mac software and documentation may still show Kandji’s bee branding. The Iru app bundle and retained `kandji` executable names illustrate a migration period, not separate publishers.

## Analyst notes

The vendor marks legacy Kandji support content deprecated with a December 1, 2026 migration deadline. That does not prove `/usr/local/bin/kandji` was removed from every deployed Mac; the current detected helper is the Iru-bundle `kandji-library-manager` documented by Elastic. Its execution may be a scheduled policy or app task rather than an interactive support session. The [publisher's Kandji Agent 4.7.5 release](https://www.iru.com/updates/2026/03/25/agent-4-7-5-5374) fixed a Mac XPC client-validation issue later assigned CVE-2026-39118. The publisher gives CVSS 3.1 **6.1 Medium**; a [CVE-program ADP record](https://cve.report/CVE-2026-39118) scores it **8.4 High**. Preserve that discrepancy and verify installed Mac-agent versions before assessing exposure.

## TPRM intake considerations

Request Mac and Windows agent inventories, migration status from Kandji tenants, MDM ownership, administrator SSO/MFA and roles, root/system script approval, app-package provenance, vulnerability response policy, optional EDR scope, API-token lifecycle, tenant region and subprocessors, audit retention, data deletion, service incidents and offboarding. Confirm exactly which security modules and Windows agent versions are licensed. For Macs, request evidence that the agent is **4.7.5 (5374) or later**, the March 2026 fix for CVE-2026-39118, and document an urgent agent-update process.

## CVEs published in the past six months

**Verified NVD product mentions: at least 1.** These CVEs were published from 2026-06-08 through 2026-12-08 UTC and mention this product explicitly; checked 2026-12-08T22:14:53Z. No current product CPE is mapped, so this is a minimum observed list, not an exhaustive product CVE count. Check the affected edition, OS, and version for each row.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-39118](https://nvd.nist.gov/vuln/detail/CVE-2026-39118) | 2026-06-15 | Mac Kandji Agent before 4.7.5 (5374) allowed a local user to invoke restricted functionality through insufficient client validation. | 6.1 (v3.1, MEDIUM) |

## Threat intelligence and security research

- [A Mac security tool that quietly turns itself off and any student could trigger it](https://rsoc.utexas.edu/news/mac-security-tool-quietly-turns-itself-and-any-student-could-trigger-it) — University of Texas Regional Security Operations Center, 2026-06-29. Covers the Mac-agent XPC issue and the resulting gap in endpoint telemetry. The [vendor's patch note](https://www.iru.com/updates/2026/03/25/agent-4-7-5-5374) provides affected and fixed versions.

## Sources and credits

- [Iru platform rebrand and Endpoint scope](https://www.iru.com/newsroom/kandji-now-iru) (first-party)
- [Mac Agent 2026 release history](https://www.iru.com/updates/all) (first-party)
- [Windows Endpoint Agent December 2026 release](https://www.iru.com/updates/2026/12/02/windows-endpoint-agent-1-27-8/) (first-party)
- [Legacy Kandji CLI path](https://support.kandji.io/kb/kandji-agent-command-line-interface) (first-party)
- [Elastic Iru Library Manager process path](https://www.elastic.co/guide/en/security/current/local-account-creation-via-sysadminctl.html) (third-party)
- [Independent Iru helper analysis](https://www.bytetally.app/en/process/kandji-parameter-agent/) (third-party)
- [Kandji founding year](https://www.iru.com/blog/archive/reinventing-apple-enterprise-management-kandji-raises-60-million-series-b-funding) (first-party)
- [Kandji/Iru enterprise network requirements](https://support.kandji.io/kb/using-kandji-on-enterprise-networks) (first-party)
- [Publisher Mac-agent security fix](https://www.iru.com/updates/2026/03/25/agent-4-7-5-5374) (first-party)
- [CVE-program score mirror](https://cve.report/CVE-2026-39118) (third-party)
- [University of Texas security commentary](https://rsoc.utexas.edu/news/mac-security-tool-quietly-turns-itself-and-any-student-could-trigger-it) (third-party)
