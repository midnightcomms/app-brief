---
title: ITarian
slug: itarian
vendor: ITarian LLC
website: https://www.itarian.com/rmm/
summary: RMM and endpoint-management platform with remote access, patching, and automation
  agents.
category: rmm
supported_os:
- name: Windows
  scope: Endpoint Manager/RMM services and remote-access components.
  source: https://www.itarian.com/rmm/
  source_party: first-party
- name: macOS
  scope: Vendor 2026 release notes describe macOS agent support; process and path
    unresolved.
  source: https://forum.itarian.com/t/release-notes-itarian-platform-and-agents-major-update-september-16-17-2026/76528
  source_party: first-party
- name: Linux
  scope: Vendor 2026 release notes describe Linux agent support; process and path
    unresolved.
  source: https://forum.itarian.com/t/release-notes-itarian-platform-and-agents-major-update-september-16-17-2026/76528
  source_party: first-party
indicators:
  binaries:
  - value: ITSMAgent.exe
    role: Windows Endpoint Manager agent
    source: https://lolrmm.io/tools/itarian/
    source_party: third-party
    detect: true
  - value: RmmService.exe
    role: Windows RMM service
    source: https://lolrmm.io/tools/itarian/
    source_party: third-party
    detect: true
  - value: RAccess.exe
    role: Windows remote-access component
    source: https://lolrmm.io/tools/itarian/
    source_party: third-party
    detect: false
  - value: RViewer.exe
    role: Windows remote viewer component
    source: https://lolrmm.io/tools/itarian/
    source_party: third-party
    detect: false
  paths: []
  domains:
  - value: remoteaccess.itarian.com
    role: Remote-access service hostname; feature and region dependent
    source: https://lolrmm.io/tools/itarian/
    source_party: third-party
    detect: false
  - value: mdmsupport.comodo.com
    role: Legacy Comodo/ITarian management hostname
    source: https://lolrmm.io/tools/itarian/
    source_party: third-party
    detect: false
  certificates: []
recent_research: []
updated: '2026-12-07'
updated_utc: '2026-12-07T17:08:56Z'
---

# ITarian

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ITarian). No exact current endpoint-product CPE was established during this review.

## Application brief

ITarian combines endpoint inventory, monitoring, patching, service-desk workflow, scripting, and remote support. The vendor's 2026 agent release notes describe Windows, macOS, and Linux coverage; LOLRMM's concrete file evidence is Windows-centric and spans legacy Comodo naming.

## Endpoint footprint

Reviewed Windows names include `ITSMAgent.exe`, `RmmService.exe`, `RAccess.exe`, and `RViewer.exe`. The first two are primary agent/service leads; the others may be installed only with remote access. No universal installed path was verified. macOS and Linux are vendor-supported, but current product-scoped process names and folders remain research gaps.

**Windows executable names:** `ITSMAgent.exe`, `RmmService.exe`, `RAccess.exe` (context), `RViewer.exe` (context).  **Network hostnames:** `remoteaccess.itarian.com` (context), `mdmsupport.comodo.com` (context).

## Operating system support

- **Windows:** Endpoint Manager/RMM services and remote-access components. ([source](https://www.itarian.com/rmm/); first-party).
- **macOS:** Vendor 2026 release notes describe macOS agent support; process and path unresolved. ([source](https://forum.itarian.com/t/release-notes-itarian-platform-and-agents-major-update-september-16-17-2026/76528); first-party).
- **Linux:** Vendor 2026 release notes describe Linux agent support; process and path unresolved. ([source](https://forum.itarian.com/t/release-notes-itarian-platform-and-agents-major-update-september-16-17-2026/76528); first-party).

## Network telemetry

The historical ITarian/Comodo hostnames are feature and region dependent. Resolve current tenant endpoints from vendor service-host documentation and local agent network telemetry; the context-only hostnames here should not be used as standalone presence proof.

## Signing certificates

LOLRMM observes ITarian LLC on a reviewed Windows sample and older Comodo Security Solutions signatures on other components. The signer is sample scoped; the old Comodo name is not treated as a current universal certificate.

## Company and iconography

The [ITarian EULA](https://www.itarian.com/signup/eula.pdf) names ITarian LLC in the United States; a [third-party company profile](https://www.linkedin.com/company/itarian) dates the brand to 2018. The official [RMM page](https://www.itarian.com/rmm/) carries product marks and identity.

## Analyst notes

Use these artifacts as application-presence leads. Confirm the full image path, installation lineage, signer or package source, management tenant, and an approved support record before attributing an endpoint to authorized use. A name match alone cannot establish enrollment or malicious activity.

## TPRM intake considerations

Assess the exact Endpoint Manager, RMM, and Remote Access modules being licensed. Review technician MFA, role boundaries, remote-session consent, patch/script approvals, legacy Comodo component handling, logging, and data flow by region.

**Intake evidence requests**

- Show the managed endpoint installer, exact version, signer, and update provenance.
- Document remote-access authorization, roles, session audit logs, and retention.
- Explain data collected from endpoints, transfer destinations, residency, and deletion.
- Demonstrate offboarding, agent removal, and revocation of unattended access.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T17:08:56Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat or malware research published in the past six months was verified in this review. This is a research gap, not evidence of no abuse.

## Credits and sources

- [https://www.itarian.com/rmm/](https://www.itarian.com/rmm/) (First party)
- [https://forum.itarian.com/t/release-notes-itarian-platform-and-agents-major-update-september-16-17-2026/76528](https://forum.itarian.com/t/release-notes-itarian-platform-and-agents-major-update-september-16-17-2026/76528) (First party)
- [https://lolrmm.io/tools/itarian/](https://lolrmm.io/tools/itarian/) (Third party)
- [https://www.itarian.com/signup/eula.pdf](https://www.itarian.com/signup/eula.pdf) (First party)
- [https://www.linkedin.com/company/itarian](https://www.linkedin.com/company/itarian) (Third party)
- [https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ITarian](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ITarian) (Third party)
- [https://lolrmm.io/about/](https://lolrmm.io/about/) (Third party)
