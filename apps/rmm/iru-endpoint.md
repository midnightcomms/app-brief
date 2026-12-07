---
title: Iru Endpoint (formerly Kandji)
slug: iru-endpoint
vendor: Kandji, Inc. (Iru)
website: https://www.iru.com/
summary: Cross-platform endpoint management platform with Mac and Windows agents; Kandji is the legacy
  name.
category: rmm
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
recent_research: []
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Iru%20Endpoint%20Kandji%20Agent
  scope_note: No exact current Iru Endpoint agent CPE was confirmed; legacy Kandji names and Mac/Windows
    agent builds must be matched by version before counting CVEs.
cve_snapshot:
  checked_utc: '2026-12-07T17:06:33Z'
  window_start_utc: '2026-06-07'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
updated: '2026-12-07'
updated_utc: '2026-12-07T17:06:33Z'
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

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Iru%20Endpoint%20Kandji%20Agent). No exact current Iru Endpoint agent CPE was confirmed; legacy Kandji names and Mac/Windows agent builds must be matched by version before counting CVEs.

## Application brief

Iru Endpoint is the endpoint management component of the platform formerly called Kandji. The current product supports Mac and Windows fleet enrollment, policy, application deployment, inventory and remediation, while Apple mobile-device management is a separate MDM scope. Mac Agent helpers can retain `kandji` executable identifiers under the new Iru app bundle. This card treats Kandji as an alias and legacy deployment lineage, not a second application.

## Endpoint footprint

Iru publishes current Mac and Windows Endpoint Agent releases. Elastic’s macOS rule exceptions record `/Library/Iru/Iru Agent.app/Contents/Helpers/Iru Library Manager.app/Contents/MacOS/kandji-library-manager`, corroborated by an independent per-process product review. A separate review observed `kandji-parameter-agent` under the Iru Agent bundle, while the vendor’s deprecated Kandji documentation names `/usr/local/bin/kandji` for its legacy CLI. The first path is a current Mac detection lead; the latter two are version or migration context. The Windows package is supported, but no exact installed Windows service process or folder was verified, so no Windows process/path rule is emitted. Linux endpoint support was not established.

## Operating system support

- **macOS:** Iru Agent for Mac manages enrolled Macs; current Iru bundle retains some Kandji-named executables. ([first-party](https://www.iru.com/updates/all)).
- **Windows:** Iru Windows Endpoint Agent supports software deployment, inventory and remediation; exact installed process/path require confirmation. ([first-party](https://www.iru.com/updates/2026/12/02/windows-endpoint-agent-1-27-8/)).

## Network telemetry

Mac and Windows agents connect to the organization’s Iru control plane; old Kandji tenant API domains can remain in migration-era documentation. The exact host varies by tenant and region. Correlate the Iru bundle process with MDM enrollment, tenant URL, periodic check-ins, assigned Library Items and console audit records. Do not treat `iru.com` or `kandji.io` browsing as evidence of an installed agent.

## Signing certificates

No current code-signing certificate or Apple Team ID for the Iru Agent bundle, and no Authenticode signer for the Windows Endpoint Agent, were independently verified. Record signing identity from an actual deployed package before using it in detection logic.

## Company and iconography

Kandji, Inc. was founded in 2018 and rebranded to Iru in 2025; the company announced the Iru launch from Miami, United States. Its current visual identity uses the Iru wordmark, while older Mac software and documentation may still show Kandji’s bee branding. The Iru app bundle and retained `kandji` executable names illustrate a migration period, not separate publishers.

## Analyst notes

The vendor marks legacy Kandji support content deprecated with a December 1, 2026 migration deadline. That does not imply the older CLI has been removed from every endpoint. Elastic’s detection exception path is a third-party artifact and should be checked against each deployed agent version. A Library Manager execution can be a scheduled app or script task, not an interactive support session.

## TPRM intake considerations

Request Mac and Windows agent inventories, migration status from Kandji tenants, MDM ownership, administrator SSO/MFA and roles, root/system script approval, app package provenance, vulnerability response policy, optional EDR scope, API token lifecycle, tenant region and subprocessors, audit retention, data deletion, service incidents and offboarding. Confirm exactly which security modules and Windows agent versions are licensed.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T17:06:33Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific compromise or vulnerability story published in the six-month window was verified. The vendor’s [December 2026 Windows Endpoint Agent release](https://www.iru.com/updates/2026/12/02/windows-endpoint-agent-1-27-8/) is an inventory improvement notice rather than a security finding.

## Sources and credits

- [Iru platform rebrand and Endpoint scope](https://www.iru.com/newsroom/kandji-now-iru) (first-party)
- [Mac Agent 2026 release history](https://www.iru.com/updates/all) (first-party)
- [Windows Endpoint Agent December 2026 release](https://www.iru.com/updates/2026/12/02/windows-endpoint-agent-1-27-8/) (first-party)
- [Legacy Kandji CLI path](https://support.kandji.io/kb/kandji-agent-command-line-interface) (first-party)
- [Elastic Iru Library Manager process path](https://www.elastic.co/guide/en/security/current/local-account-creation-via-sysadminctl.html) (third-party)
- [Independent Iru helper analysis](https://www.bytetally.app/en/process/kandji-parameter-agent/) (third-party)
- [Kandji founding year](https://www.iru.com/blog/archive/reinventing-apple-enterprise-management-kandji-raises-60-million-series-b-funding) (first-party)
