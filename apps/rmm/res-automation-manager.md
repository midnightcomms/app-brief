---
title: Ivanti Automation (RES Automation Manager)
slug: res-automation-manager
vendor: Ivanti, Inc.
website: https://www.ivanti.com/products/automation
summary: Windows endpoint task automation agent for centrally dispatched jobs and runbooks.
category: rmm
updated: '2026-12-07'
updated_utc: '2026-12-07T17:02:37Z'
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Ivanti%20Automation%20%28RES%20Automation%20Manager%29
  scope_note: An exact product CPE mapping was not established during this review. The NVD API was inaccessible
    from this environment; this is not a claim that no product CVEs exist.
cve_snapshot:
  cves: []
  checked_utc: '2026-12-07T17:02:37Z'
  window_start_utc: '2026-06-07'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
supported_os:
- name: Windows
  scope: Agent and Agent+ Windows service execute centrally dispatched automation tasks.
  source: https://help.ivanti.com/res/help/en_us/ia/2026/admin/content/46012.htm
  source_party: first-party
recent_research: []
indicators:
  binaries:
  - value: agent.exe
    role: Vendor-documented Windows Agent or Agent+ service executable; name is generic and requires path guard.
    source: https://help.ivanti.com/res/help/en_us/ia/2026/admin/content/46012.htm
    source_party: first-party
  - value: wmcsvc.exe
    role: Historical RES service image reported by LOLRMM; not confirmed for current release.
    source: https://lolrmm.io/tools/res-automation-manager/
    source_party: third-party
    detect: false
  - value: wmc.exe
    role: Historical RES console image reported by LOLRMM.
    source: https://lolrmm.io/tools/res-automation-manager/
    source_party: third-party
    detect: false
  paths:
  - value: C:\Program Files\Ivanti\Automation\Agent\agent.exe
    role: Current Agent+ executable default path.
    source: https://help.ivanti.com/res/help/en_us/ia/2026/admin/content/46012.htm
    source_party: first-party
  - value: C:\Program Files (x86)\Ivanti\Automation Manager\Agent\agent.exe
    role: Vendor 64-bit Windows legacy Agent default path.
    source: https://help.ivanti.com/res/help/en_us/ia/2026/admin/content/46012.htm
    source_party: first-party
  domains:
  - value: ivanti.com
    role: Publisher site; Dispatcher/controller address is deployment-specific.
    source: https://www.ivanti.com/products/automation
    source_party: first-party
    detect: false
  certificates: []
windows_process_path_guard: true
---

# Ivanti Automation (RES Automation Manager)

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Ivanti%20Automation%20%28RES%20Automation%20Manager%29). An exact product CPE mapping was not established during this review. The NVD API was inaccessible from this environment; this is not a claim that no product CVEs exist.

## Application brief

Ivanti Automation is the successor to RES Automation Manager. It centrally dispatches jobs to endpoint Agents that execute tasks under configured credentials and report results. Agent+ and the legacy Agent have distinct installation layouts. This card covers the endpoint automation agent, not Ivanti Neurons or an unrelated Ivanti VPN appliance.

## Endpoint footprint

Current vendor documentation gives `agent.exe` under `C:\Program Files\Ivanti\Automation\Agent\` for Agent+ and a Program Files (x86) path for a legacy Agent on 64-bit Windows. Both are included as guarded exact executable paths because `agent.exe` alone is too generic. Historical `wmc.exe` and `wmcsvc.exe` are context only. macOS/Linux agent support was not established for this specific Automation product.

## Operating system support

- **Windows:** Agent and Agent+ Windows service execute centrally dispatched automation tasks. ([source](https://help.ivanti.com/res/help/en_us/ia/2026/admin/content/46012.htm), first party).

## Network telemetry

The Agent reaches an organization-selected Automation Dispatcher and database-side infrastructure. No global service hostname was established. Investigate the named process’s configured Dispatcher address and compare it with approved Ivanti Automation servers; broad `ivanti.com` traffic is insufficient.

## Signing certificates

LOLRMM reports `Ivanti Inc` for historical RES samples. The signer name is a lead for this family, but a current Agent+ signing certificate and its validity were not established. Verify installed-file signature locally.

## Company and iconography

RES Software became part of Ivanti, and current Automation documentation uses the Ivanti brand. Use the legal entity and contracting region from the current order; Ivanti’s US headquarters and original organization history do not make every legacy RES component identical.

## Analyst notes

A path-guarded Agent+ hit indicates installed automation capability but not that a task was run. Review Windows service configuration, Dispatcher registration, queued job audit, executed child processes and privileged credentials. Historical RES executables should be version-gated before detection.

## TPRM intake considerations

Ask who can author, approve and deploy automation jobs; whether agents can execute as SYSTEM or delegated admin; how secrets are stored and rotated; whether scripts are signed; how agent upgrades and Dispatcher certificates are managed; and whether command output, inventory and logs leave the customer environment. Obtain role and audit exports.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T17:02:37Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence or security-research article published in the past six months was verified in this review. This does not establish absence of abuse.

## Sources and credits

- [Product or indicator evidence](https://help.ivanti.com/res/help/en_US/IA/2024/Admin/Content/45959.htm) (first party)
- [Product or indicator evidence](https://help.ivanti.com/res/help/en_us/ia/2026/admin/content/46012.htm) (first party)
- [Product or indicator evidence](https://lolrmm.io/tools/res-automation-manager/) (third party)
- [Product or indicator evidence](https://www.ivanti.com/company/history/landesk) (first party)
- [Product or indicator evidence](https://www.ivanti.com/company/history/res-software) (first party)
- [Product or indicator evidence](https://www.ivanti.com/products/automation) (first party)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (Third party)
