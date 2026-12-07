---
title: XEOX
slug: xeox
vendor: hs2n Informationstechnologie GmbH
website: https://xeox.com/
summary: Cloud RMM agent for device inventory, patching, automation and remote access.
category: rmm
supported_os:
- name: Windows
  scope: Vendor installer supports Windows desktop and server.
  source: https://help.xeox.com/getting-started/7a3BUoofXYCVNThH2zfBLU/agent-installation/uJBJpMBXf8DgzVo5ufx4WS
  source_party: first-party
- name: macOS
  scope: Vendor offers a Mac agent; current process/path unverified.
  source: https://help.xeox.com/getting-started/7a3BUoofXYCVNThH2zfBLU/agent-installation/uJBJpMBXf8DgzVo5ufx4WS
  source_party: first-party
- name: Linux
  scope: Vendor offers a Linux agent; current process/path unverified.
  source: https://help.xeox.com/getting-started/7a3BUoofXYCVNThH2zfBLU/agent-installation/uJBJpMBXf8DgzVo5ufx4WS
  source_party: first-party
indicators:
  binaries:
  - value: xeox_service_windows.exe
    role: Windows XEOX agent service observed by LOLRMM
    source: https://lolrmm.io/tools/xeox/
    source_party: third-party
  - value: xeox-agent_x64.exe
    role: Windows 64-bit agent installer or launch image; version-dependent
    source: https://lolrmm.io/tools/xeox/
    source_party: third-party
    detect: false
  - value: xeox-agent_x86.exe
    role: Windows 32-bit agent installer or launch image; version-dependent
    source: https://lolrmm.io/tools/xeox/
    source_party: third-party
    detect: false
  paths: []
  domains:
  - value: login.xeox.com
    role: Cloud agent connection endpoint documented by vendor
    source: https://help.xeox.com/knowledge-base/gSuyNfDH6u79M82utnswf2/agent-rollout-via-active-directory-policy/4BPwnXiU2LqqjNWWmxZK17
    source_party: first-party
  - value: ws01.xeox.com
    role: Vendor documented XEOX agent connection host
    source: https://help.xeox.com/knowledge-base/gSuyNfDH6u79M82utnswf2/firewall-settings-xeox-agent-and-integrations/47T7S9tZJ2L1Z2W5gwuXoW
    source_party: first-party
  - value: portal.xeox.com
    role: Web console context; not agent-exclusive
    source: https://help.xeox.com/knowledge-base/gSuyNfDH6u79M82utnswf2/firewall-settings-xeox-agent-and-integrations/47T7S9tZJ2L1Z2W5gwuXoW
    source_party: first-party
    detect: false
  certificates: []
recent_research: []
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=XEOX
  scope_note: An exact product CPE was not established in this review; NVD CPE API requests were rate-limited. This
    does not establish zero vulnerabilities.
cve_snapshot:
  checked_utc: '2026-12-07T13:38:53Z'
  window_start_utc: '2026-06-07'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
updated: '2026-12-07'
updated_utc: '2026-12-07T13:38:53Z'
platform_indicators:
  macOS:
    processes: []
    paths: []
  Linux:
    processes: []
    paths: []
---

# XEOX

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=XEOX). An exact product CPE was not established in this review; NVD CPE API requests were rate-limited. This does not establish zero vulnerabilities.

## Application brief

XEOX deploys a cloud agent to inventory systems, apply patches, run automation and provide remote management. The vendor offers Windows, Mac and Linux installers with separate LTS, current and release-candidate channels; build and channel matter when interpreting endpoints.

## Endpoint footprint

LOLRMM recorded the Windows service name `xeox_service_windows.exe` and x86/x64 installer names from a Windows sample. The current vendor installation guide confirms agent deployment for all three desktop platforms, but absolute install locations and current Mac/Linux executable names were not verified. Installer names are context rather than persistent-process hunts.

## Operating system support

- **Windows:** Vendor installer supports Windows desktop and server. ([source](https://help.xeox.com/getting-started/7a3BUoofXYCVNThH2zfBLU/agent-installation/uJBJpMBXf8DgzVo5ufx4WS), First party).
- **macOS:** Vendor offers a Mac agent; current process/path unverified. ([source](https://help.xeox.com/getting-started/7a3BUoofXYCVNThH2zfBLU/agent-installation/uJBJpMBXf8DgzVo5ufx4WS), First party).
- **Linux:** Vendor offers a Linux agent; current process/path unverified. ([source](https://help.xeox.com/getting-started/7a3BUoofXYCVNThH2zfBLU/agent-installation/uJBJpMBXf8DgzVo5ufx4WS), First party).

## Network telemetry

The vendor rollout guide says Windows agents communicate over HTTPS to `login.xeox.com`; the firewall guide enumerates agent and portal hosts including `ws01.xeox.com`. `portal.xeox.com` is context-only because browser console access can produce the same DNS telemetry.

## Signing certificates

LOLRMM reports a Windows sample signer of hs2n Informationstechnologie GmbH. Current certificate serial, expiry and renewal chain should be checked on installed builds.

## Company and iconography

XEOX identifies hs2n Informationstechnologie GmbH as its owner, founded in 2001 in Villach, Austria. The official XEOX site and help center provide the product wordmark and agent branding; no icon file is copied into AppBrief.

## Analyst notes

Correlate service startup with management enrollment, the chosen release channel and vendor FQDNs. XEOX can run patch and remote-management tasks, so a process or DNS hit should be matched to a maintenance window and operator account.

## TPRM intake considerations

The agent can exercise privileged endpoint actions and cloud tasking. Ask for technician MFA and roles, patch and script approval, agent update signing, relay/data residency, audit export, incident notification and offboarding procedures. Record separate Windows, Mac and Linux package/version controls.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T13:38:53Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat intelligence or security research article published in the past six months was verified during this review. This is a research gap, not a claim of no abuse.

## Sources and credits

- [Product or indicator evidence](https://xeox.com/) (First party)
- [Product or indicator evidence](https://xeox.com/faq/) (First party)
- [Product or indicator evidence](https://help.xeox.com/knowledge-base/gSuyNfDH6u79M82utnswf2/firewall-settings-xeox-agent-and-integrations/47T7S9tZJ2L1Z2W5gwuXoW) (First party)
- [Product or indicator evidence](https://help.xeox.com/getting-started/7a3BUoofXYCVNThH2zfBLU/agent-installation/uJBJpMBXf8DgzVo5ufx4WS) (First party)
- [Product or indicator evidence](https://lolrmm.io/tools/xeox/) (Third party)
- [Product or indicator evidence](https://help.xeox.com/knowledge-base/gSuyNfDH6u79M82utnswf2/agent-rollout-via-active-directory-policy/4BPwnXiU2LqqjNWWmxZK17) (First party)
- [LOLRMM XEOX record](https://lolrmm.io/tools/xeox/) (Third party; source lead and any attributed indicators)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (Third party)
