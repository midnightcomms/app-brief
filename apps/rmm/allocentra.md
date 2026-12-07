---
title: Allocentra
slug: allocentra
vendor: Allocentra (Pty) Ltd
website: https://allocentra.co.za/
summary: South African RMM and PSA with endpoint agents for monitoring, patching, scripts and remote control.
category: rmm
supported_os:
- name: Windows
  scope: Windows service agent with product-specific installed image.
  source: https://docs.allocentra.co.za/agent-installation
  source_party: first-party
- name: macOS
  scope: Vendor shell installer supports macOS; resident artifact not yet verified.
  source: https://docs.allocentra.co.za/agent-installation
  source_party: first-party
- name: Linux
  scope: Vendor shell installer supports Linux; resident artifact not yet verified.
  source: https://docs.allocentra.co.za/agent-installation
  source_party: first-party
indicators:
  binaries:
  - value: allocentra-agent.exe
    role: Windows AllocentraAgent service image identified by code inspection.
    source: https://lolrmm.io/tools/allocentra/
    source_party: third-party
  paths:
  - value: C:\Program Files\Allocentra\Agent\allocentra-agent.exe
    role: Install destination in inspected Windows service-install routine.
    source: https://lolrmm.io/tools/allocentra/
    source_party: third-party
  domains:
  - value: api.allocentra.co.za
    role: Vendor-documented outbound agent API on 443.
    source: https://docs.allocentra.co.za/agent-installation
    source_party: first-party
  certificates: []
windows_process_path_guard: true
recent_research:
- title: 'Fake Adobe, Real RMM: The Hunt That Found 13 Missing Tools'
  url: https://www.magicsword.io/blog/fake-adobe-real-rmm-hunt-13-missing-lolrmm-tools
  published_utc: '2026-10-06'
  scope_note: MagicSword describes Allocentra static agent artifacts; its article does not claim that
    Allocentra itself was malicious.
updated: '2026-12-07'
updated_utc: '2026-12-07T13:06:26Z'
---

# Allocentra

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=allocentra). No exact product CPE was verified from the available NVD query at review time; the API was rate-limited for some searches. This is not evidence of absence or zero CVEs.

## Application brief

Allocentra combines RMM and professional services automation for South African MSPs and internal IT. The endpoint agent reports inventory and health, scans patches, runs commands and scripts, and supports MeshCentral-backed remote control. [LOLRMM](https://lolrmm.io/) includes this product in its RMM catalog; endpoint details below are separately scoped to their cited sources.

## Endpoint footprint

Static inspection by LOLRMM identifies `allocentra-agent.exe` at `C:\Program Files\Allocentra\Agent\` and the `AllocentraAgent` Windows service. Its configuration lives under `HKLM\SOFTWARE\Allocentra\Agent`; credentials in that key must be handled as sensitive. Vendor docs support macOS and Linux via `install-allocentra-agent.sh`, but do not establish installed Unix process names or paths, so Unix detections are withheld.

## Operating system support

Windows: Windows service agent with product-specific installed image.; macOS: Vendor shell installer supports macOS; resident artifact not yet verified.; Linux: Vendor shell installer supports Linux; resident artifact not yet verified.

## Network telemetry

The vendor installation guide explicitly requires outbound HTTPS to `api.allocentra.co.za` on port 443. This is a product-specific endpoint candidate; a DNS event alone does not establish installation. Correlate it with the agent service and tenant enrollment.

## Signing certificates

The Windows sample analyzed by LOLRMM was unsigned. That observation applies to the inspected sample only; no stable publisher certificate or signer should be assumed for future releases.

## Company and iconography

Allocentra says it was founded in Sandton in 2026 and is a South African company, with its first production tenant in July 2026. The official site displays the current Allocentra name and geometric dashboard mark.

## Analyst notes

The product is new and exposes fleet-wide command and remote-session capability. Verify the real client workspace, service creation time, API hostname, technician account and command history. A shared MeshCentral component should be evaluated in the tenant context.

## TPRM intake considerations

Request legal entity and data location, tenant isolation, MFA/RBAC, remote-session consent, script approval, patch staging, credential protection, logging and export retention, signing roadmap, vulnerability response, incident notice and offboarding.

**Intake evidence requests**

- Which Allocentra workspace/client owns each enrolled endpoint and API token?
- Show command/script approval, technician MFA and MeshCentral session access controls.
- Provide POPIA data-location, telemetry retention and breach-notice terms.
- How are Windows service credentials and Unix agent installs revoked and removed?

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T13:06:26Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [Fake Adobe, Real RMM: The Hunt That Found 13 Missing Tools](https://www.magicsword.io/blog/fake-adobe-real-rmm-hunt-13-missing-lolrmm-tools) — MagicSword describes Allocentra static agent artifacts; its article does not claim that Allocentra itself was malicious.

## Credits and sources

- [Allocentra agent installation](https://docs.allocentra.co.za/agent-installation) (First Party)
- [Allocentra company](https://allocentra.co.za/about) (First Party)
- [LOLRMM Allocentra static analysis](https://lolrmm.io/tools/allocentra/) (Third Party)
- [MagicSword research](https://www.magicsword.io/blog/fake-adobe-real-rmm-hunt-13-missing-lolrmm-tools) (Third Party)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (Third party)
