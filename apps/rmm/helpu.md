---
title: HelpU Remote Support
slug: helpu
vendor: helpU Inc.
website: https://helpu.ai/
summary: Attended remote-support service with Windows and macOS support agents and
  customer clients.
category: rmm
supported_os:
- name: Windows
  scope: Separate Windows agent and customer executable downloads.
  source: https://www.helpu.ai/customer/download.html
  source_party: first-party
- name: macOS
  scope: Separate macOS agent and customer ZIP downloads; installed process unresolved.
  source: https://www.helpu.ai/customer/download.html
  source_party: first-party
indicators:
  binaries:
  - value: HelpuManager.exe
    role: Windows remote-support manager from reviewed census
    source: https://lolrmm.io/tools/helpu/
    source_party: third-party
    detect: true
  - value: HelpuUpdater.exe
    role: Windows updater from reviewed census
    source: https://lolrmm.io/tools/helpu/
    source_party: third-party
    detect: false
  - value: helpu_install.exe
    role: Windows installer from reviewed census
    source: https://lolrmm.io/tools/helpu/
    source_party: third-party
    detect: false
  paths: []
  domains:
  - value: helpu.co.kr
    role: Historical HelpU service domain; verify tenant traffic
    source: https://lolrmm.io/tools/helpu/
    source_party: third-party
    detect: false
  certificates: []
recent_research: []
updated: '2026-12-07'
updated_utc: '2026-12-07T17:08:56Z'
---

# HelpU Remote Support

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=HelpU%20Remote%20Support). No exact current endpoint-product CPE was established during this review.

## Application brief

HelpU provides browser-initiated attended support with screen sharing, remote control, file transfer, co-support, and session recording. Its current download page separates technician agent and customer access packages for Windows and macOS; the LOLRMM Windows executable list is older and should be version checked.

## Endpoint footprint

LOLRMM names `HelpuManager.exe`, `HelpuUpdater.exe`, and `helpu_install.exe` for Windows, without a fixed install directory. The vendor lists a macOS agent ZIP and customer ZIP, but does not expose a verified current macOS process basename or installation path on that page.

**Windows executable names:** `HelpuManager.exe`, `HelpuUpdater.exe` (context), `helpu_install.exe` (context).  **Network hostnames:** `helpu.co.kr` (context).

## Operating system support

- **Windows:** Separate Windows agent and customer executable downloads. ([source](https://www.helpu.ai/customer/download.html); first-party).
- **macOS:** Separate macOS agent and customer ZIP downloads; installed process unresolved. ([source](https://www.helpu.ai/customer/download.html); first-party).

## Network telemetry

The census lists `helpu.co.kr`, while the current English vendor site uses `helpu.ai`. Support sessions can use branded customer portals, so a domain match alone is context; obtain current session hostnames and proxy logs for the tenant.

## Signing certificates

LOLRMM observes `helpU Inc.` as signer of one Windows sample with a SHA-1 thumbprint, but no full SHA-256 certificate record or version mapping is available here. Treat this as sample-scoped signing evidence.

## Company and iconography

The [HelpU privacy terms](https://helpu.ai/company/privacy.html) name HelpU Inc.; a [publisher-submitted store listing](https://play.google.com/store/apps/details?id=kr.co.helpu.manager) gives its Seoul, South Korea address. The official site supplies product logo and visual identity. A founding year was not established.

## Analyst notes

Use these artifacts as application-presence leads. Confirm the full image path, installation lineage, signer or package source, management tenant, and an approved support record before attributing an endpoint to authorized use. A name match alone cannot establish enrollment or malicious activity.

## TPRM intake considerations

Support sessions can expose screens, files, system information, and recordings. Ask for session consent workflow, identity verification, technician roles, recording retention, customer-portal branding controls, and anti-fraud guidance.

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

- [https://www.helpu.ai/customer/download.html](https://www.helpu.ai/customer/download.html) (First party)
- [https://lolrmm.io/tools/helpu/](https://lolrmm.io/tools/helpu/) (Third party)
- [https://helpu.ai/company/privacy.html](https://helpu.ai/company/privacy.html) (First party)
- [https://play.google.com/store/apps/details?id=kr.co.helpu.manager](https://play.google.com/store/apps/details?id=kr.co.helpu.manager) (Third party)
- [https://helpu.ai/](https://helpu.ai/) (First party)
- [https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=HelpU%20Remote%20Support](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=HelpU%20Remote%20Support) (Third party)
- [https://lolrmm.io/about/](https://lolrmm.io/about/) (Third party)
