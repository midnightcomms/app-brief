---
title: Endar
slug: endar
vendor: Endar open-source project
website: https://github.com/tomkeene/endar
summary: Self-hosted endpoint monitoring and compliance RMM with a verified Linux release artifact.
category: rmm
supported_os:
- name: Linux
  scope: Reviewed 1.0.0 agent artifact is a Linux x86-64 ELF despite its .exe filename.
  source: https://lolrmm.io/tools/endar/
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
recent_research:
- title: Endar artifact review
  url: https://lolrmm.io/tools/endar/
  published_utc: '2026-09-28'
  scope_note: Third-party static review of Linux release artifact and controller source; not a compromise
    report.
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Endar%20RMM
  scope_note: No exact Endar RMM CPE was established for this alpha project; its sole reviewed endpoint
    artifact is Linux ELF.
cve_snapshot:
  checked_utc: '2026-12-07T16:59:00Z'
  window_start_utc: '2026-06-07'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
updated: '2026-12-07'
updated_utc: '2026-12-07T16:59:00Z'
platform_indicators:
  Linux:
    processes:
    - value: endar.exe
      role: Linux ELF release basename; executable name can change when an operator renames it.
      source: https://lolrmm.io/tools/endar/
      source_party: third-party
    paths: []
---

# Endar

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Endar%20RMM). No exact Endar RMM CPE was established for this alpha project; its sole reviewed endpoint artifact is Linux ELF.

## Application brief

Endar is a small self-hosted RMM prototype with controller endpoints for agent registration, policy retrieval, data collection and compliance reporting. The project README advertises Windows, Linux and macOS, but the sole reviewed public release asset is a Linux x86-64 PyInstaller binary. This brief limits endpoint coverage to that artifact and does not promote the README’s broader OS claim to detections.

## Endpoint footprint

LOLRMM inspected release 1.0.0 and identified `endar.exe` as a **Linux ELF**, not a Windows executable. Its embedded entry point is `endar.pyc`; the `.exe` suffix is misleading. Neither the release nor source establishes an installation directory or service, so there is no path guard. Windows and macOS endpoint binaries were not available in the reviewed release and remain unverified.

## Operating system support

- **Linux:** Reviewed 1.0.0 agent artifact is a Linux x86-64 ELF despite its .exe filename. ([third-party](https://lolrmm.io/tools/endar/)).

## Network telemetry

The controller is self-hosted; project documentation uses TCP 5000 by default and the agent API has registration, policy, compliance and collection routes. No shared vendor destination exists. Pair the exact Linux process with an approved controller address and policy traffic rather than hunting for a global domain.

## Signing certificates

The reviewed ELF is outside Windows Authenticode scope; no Linux package signature or provenance attestation was independently verified. Record the release hash and verify the artifact against trusted distribution before deployment.

## Company and iconography

Endar is a GitHub-hosted open-source project under `tomkeene`, not a verified incorporated vendor. The repository dates to 2022 and displays its own Endar logo and dashboard imagery; country of origin was not established. LOLRMM credits Michael Haag for the detailed artifact review.

## Analyst notes

The project calls itself alpha and says the server is not designed for hundreds of agents. A process-name match alone can be renamed and does not establish service persistence or legitimate enrollment. The LOLRMM sample SHA-256 is `18f1d3189486cdcefb55e38edbe00462ea3b21b676714bf67dfec97d7c978327` for one release.

## TPRM intake considerations

For an open-source self-hosted deployment, identify the maintainer and support owner, code review and build provenance, agent-update signing, admin authentication, controller exposure, policy execution powers, logging, retention, backup, vulnerability response and scalability limits. Require a current supported build before production approval.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T16:59:00Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

LOLRMM’s [Endar artifact review](https://lolrmm.io/tools/endar/) was published in September 2026. It found that the `.exe` release is actually Linux ELF and found no public Windows/macOS binary; this is product investigation, not an allegation of malicious activity.

## Sources and credits

- [Endar source repository](https://github.com/tomkeene/endar) (first-party)
- [Endar release 1.0.0](https://github.com/tomkeene/endar/releases/tag/1.0.0) (first-party)
- [LOLRMM Endar artifact review](https://lolrmm.io/tools/endar/) (third-party)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (third-party)
