---
title: Akamai Guardicore Platform Agent
slug: akamai-guardicore-platform-agent
category: endpoint-security
summary: Unified desktop agent for Akamai zero trust access, DNS firewall, and client inventory.
vendor: Akamai
website: https://techdocs.akamai.com/guardicore-platform-agent/docs
supported_os:
- name: Windows
  scope: GPA 7.3 or later Windows package.
  source: https://techdocs.akamai.com/guardicore-platform-agent/docs/prepare-for-ztc-setup
  source_party: first-party
- name: macOS
  scope: GPA 7.3 or later macOS package.
  source: https://techdocs.akamai.com/guardicore-platform-agent/docs/prepare-for-ztc-setup
  source_party: first-party
- name: Linux
  scope: GPA 7.3 or later Ubuntu desktop package.
  source: https://techdocs.akamai.com/guardicore-platform-agent/docs/prepare-for-ztc-setup
  source_party: first-party
indicators:
  binaries:
  - value: gpaservice.exe
    role: Core GPA service
    source: https://techdocs.akamai.com/guardicore-platform-agent/docs/prepare-for-ztc-setup
    source_party: first-party
  - value: gpawatchdog.exe
    role: GPA watchdog
    source: https://techdocs.akamai.com/guardicore-platform-agent/docs/prepare-for-ztc-setup
    source_party: first-party
  - value: apaservice.exe
    role: Access policy service
    source: https://techdocs.akamai.com/guardicore-platform-agent/docs/prepare-for-ztc-setup
    source_party: first-party
  - value: gpactl.exe
    role: Administrative CLI
    source: https://techdocs.akamai.com/guardicore-platform-agent/docs/prepare-for-ztc-setup
    source_party: first-party
    detect: false
  - value: wapptunneld.exe
    role: Optional access tunnel component
    source: https://techdocs.akamai.com/guardicore-platform-agent/docs/prepare-for-ztc-setup
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files\Guardicore Platform Agent\client\gpaservice.exe
    role: Core GPA service
    source: https://techdocs.akamai.com/guardicore-platform-agent/docs/prepare-for-ztc-setup
    source_party: first-party
  - value: C:\Program Files\Guardicore Platform Agent\client\gpawatchdog.exe
    role: GPA watchdog
    source: https://techdocs.akamai.com/guardicore-platform-agent/docs/prepare-for-ztc-setup
    source_party: first-party
  - value: C:\Program Files\Guardicore Platform Agent\client\apaservice.exe
    role: Access policy service
    source: https://techdocs.akamai.com/guardicore-platform-agent/docs/prepare-for-ztc-setup
    source_party: first-party
  - value: C:\Program Files\Guardicore Platform Agent\gpactl.exe
    role: Administrative CLI
    source: https://techdocs.akamai.com/guardicore-platform-agent/docs/prepare-for-ztc-setup
    source_party: first-party
    detect: false
  - value: C:\Program Files\Guardicore Platform Agent\EAAClient\wapptunneld.exe
    role: Optional access tunnel component
    source: https://techdocs.akamai.com/guardicore-platform-agent/docs/prepare-for-ztc-setup
    source_party: first-party
    detect: false
  domains: []
  certificates: []
windows_process_path_guard: true
platform_indicators:
  macOS:
    processes:
    - value: gpaservice
      role: Core GPA service
      source: https://techdocs.akamai.com/guardicore-platform-agent/docs/prepare-for-ztc-setup
      source_party: first-party
    - value: gpawatchdog
      role: GPA watchdog
      source: https://techdocs.akamai.com/guardicore-platform-agent/docs/prepare-for-ztc-setup
      source_party: first-party
    - value: apaservice
      role: Access policy service
      source: https://techdocs.akamai.com/guardicore-platform-agent/docs/prepare-for-ztc-setup
      source_party: first-party
    - value: gpactl
      role: Administrative CLI
      source: https://techdocs.akamai.com/guardicore-platform-agent/docs/prepare-for-ztc-setup
      source_party: first-party
      detect: false
    - value: wapptunneld
      role: Optional access tunnel component
      source: https://techdocs.akamai.com/guardicore-platform-agent/docs/prepare-for-ztc-setup
      source_party: first-party
      detect: false
    paths:
    - value: /Library/Application Support/Guardicore Platform Agent/client/gpaservice
      role: Core GPA service
      source: https://techdocs.akamai.com/guardicore-platform-agent/docs/prepare-for-ztc-setup
      source_party: first-party
    - value: /Library/Application Support/Guardicore Platform Agent/client/gpawatchdog
      role: GPA watchdog
      source: https://techdocs.akamai.com/guardicore-platform-agent/docs/prepare-for-ztc-setup
      source_party: first-party
    - value: /Library/Application Support/Guardicore Platform Agent/APA/apaservice
      role: Access policy service
      source: https://techdocs.akamai.com/guardicore-platform-agent/docs/prepare-for-ztc-setup
      source_party: first-party
    - value: /Library/Application Support/Guardicore Platform Agent/gpactl
      role: Administrative CLI
      source: https://techdocs.akamai.com/guardicore-platform-agent/docs/prepare-for-ztc-setup
      source_party: first-party
      detect: false
    - value: /Library/Application Support/Guardicore Platform Agent/EAAClient/bin/wapptunneld
      role: Optional access tunnel component
      source: https://techdocs.akamai.com/guardicore-platform-agent/docs/prepare-for-ztc-setup
      source_party: first-party
      detect: false
  Linux:
    processes:
    - value: gpaservice
      role: Core GPA service
      source: https://techdocs.akamai.com/guardicore-platform-agent/docs/prepare-for-ztc-setup
      source_party: first-party
    - value: gpawatchdog
      role: GPA watchdog
      source: https://techdocs.akamai.com/guardicore-platform-agent/docs/prepare-for-ztc-setup
      source_party: first-party
    - value: apaservice
      role: Access policy service
      source: https://techdocs.akamai.com/guardicore-platform-agent/docs/prepare-for-ztc-setup
      source_party: first-party
    - value: gpactl
      role: Administrative CLI
      source: https://techdocs.akamai.com/guardicore-platform-agent/docs/prepare-for-ztc-setup
      source_party: first-party
      detect: false
    - value: wapptunneld
      role: Optional access tunnel component
      source: https://techdocs.akamai.com/guardicore-platform-agent/docs/prepare-for-ztc-setup
      source_party: first-party
      detect: false
    paths:
    - value: /opt/GuardicorePlatformAgent/client/bin/gpaservice
      role: Core GPA service
      source: https://techdocs.akamai.com/guardicore-platform-agent/docs/prepare-for-ztc-setup
      source_party: first-party
    - value: /opt/GuardicorePlatformAgent/client/bin/gpawatchdog
      role: GPA watchdog
      source: https://techdocs.akamai.com/guardicore-platform-agent/docs/prepare-for-ztc-setup
      source_party: first-party
    - value: /opt/GuardicorePlatformAgent/APA/apaservice
      role: Access policy service
      source: https://techdocs.akamai.com/guardicore-platform-agent/docs/prepare-for-ztc-setup
      source_party: first-party
    - value: /opt/GuardicorePlatformAgent/client/gpactl
      role: Administrative CLI
      source: https://techdocs.akamai.com/guardicore-platform-agent/docs/prepare-for-ztc-setup
      source_party: first-party
      detect: false
    - value: /opt/GuardicorePlatformAgent/EAAClient/bin/wapptunneld
      role: Optional access tunnel component
      source: https://techdocs.akamai.com/guardicore-platform-agent/docs/prepare-for-ztc-setup
      source_party: first-party
      detect: false
recent_research:
- title: Multiple vulnerabilities fixed in Akamai Guardicore Platform Agent 7.4
  url: https://www.akamai.com/newsroom/security-advisories/guardicore-platform-agent-7-4
  published_utc: '2026-09-10'
  scope_note: Publisher advisory covering five product CVEs and recommending GPA 7.4 or later; two body IDs contain
    a year typo.
updated: '2026-12-10'
updated_utc: '2026-12-10T16:17:15Z'
---

# Akamai Guardicore Platform Agent

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Akamai%20Guardicore%20Platform%20Agent). No exact GPA-only CPE was verified; Akamai cloud and Guardicore Segmentation CPEs are separate.

## Application brief

GPA 7.3+ consolidates Akamai endpoint components for zero trust access, Secure Internet Access DNS protection, and endpoint inventory. Older EAA and Enterprise Client Connector binaries can live in separate trees, so these indicators target the consolidated package. Enabled services depend on tenant license and policy.

## Endpoint footprint

### Windows endpoint files

| Image or path | Role and detection scope | Evidence |
| --- | --- | --- |
| `C:\Program Files\Guardicore Platform Agent\client\gpaservice.exe` | Core GPA service | [vendor](https://techdocs.akamai.com/guardicore-platform-agent/docs/prepare-for-ztc-setup) |
| `C:\Program Files\Guardicore Platform Agent\client\gpawatchdog.exe` | GPA watchdog | [vendor](https://techdocs.akamai.com/guardicore-platform-agent/docs/prepare-for-ztc-setup) |
| `C:\Program Files\Guardicore Platform Agent\client\apaservice.exe` | Access policy service | [vendor](https://techdocs.akamai.com/guardicore-platform-agent/docs/prepare-for-ztc-setup) |
| `C:\Program Files\Guardicore Platform Agent\gpactl.exe` | Administrative CLI (context only) | [vendor](https://techdocs.akamai.com/guardicore-platform-agent/docs/prepare-for-ztc-setup) |
| `C:\Program Files\Guardicore Platform Agent\EAAClient\wapptunneld.exe` | Optional access tunnel component (context only) | [vendor](https://techdocs.akamai.com/guardicore-platform-agent/docs/prepare-for-ztc-setup) |

### macOS endpoint files

| Image or path | Role and detection scope | Evidence |
| --- | --- | --- |
| `/Library/Application Support/Guardicore Platform Agent/client/gpaservice` | Core GPA service | [vendor](https://techdocs.akamai.com/guardicore-platform-agent/docs/prepare-for-ztc-setup) |
| `/Library/Application Support/Guardicore Platform Agent/client/gpawatchdog` | GPA watchdog | [vendor](https://techdocs.akamai.com/guardicore-platform-agent/docs/prepare-for-ztc-setup) |
| `/Library/Application Support/Guardicore Platform Agent/APA/apaservice` | Access policy service | [vendor](https://techdocs.akamai.com/guardicore-platform-agent/docs/prepare-for-ztc-setup) |
| `/Library/Application Support/Guardicore Platform Agent/gpactl` | Administrative CLI (context only) | [vendor](https://techdocs.akamai.com/guardicore-platform-agent/docs/prepare-for-ztc-setup) |
| `/Library/Application Support/Guardicore Platform Agent/EAAClient/bin/wapptunneld` | Optional access tunnel component (context only) | [vendor](https://techdocs.akamai.com/guardicore-platform-agent/docs/prepare-for-ztc-setup) |

### Linux endpoint files

| Image or path | Role and detection scope | Evidence |
| --- | --- | --- |
| `/opt/GuardicorePlatformAgent/client/bin/gpaservice` | Core GPA service | [vendor](https://techdocs.akamai.com/guardicore-platform-agent/docs/prepare-for-ztc-setup) |
| `/opt/GuardicorePlatformAgent/client/bin/gpawatchdog` | GPA watchdog | [vendor](https://techdocs.akamai.com/guardicore-platform-agent/docs/prepare-for-ztc-setup) |
| `/opt/GuardicorePlatformAgent/APA/apaservice` | Access policy service | [vendor](https://techdocs.akamai.com/guardicore-platform-agent/docs/prepare-for-ztc-setup) |
| `/opt/GuardicorePlatformAgent/client/gpactl` | Administrative CLI (context only) | [vendor](https://techdocs.akamai.com/guardicore-platform-agent/docs/prepare-for-ztc-setup) |
| `/opt/GuardicorePlatformAgent/EAAClient/bin/wapptunneld` | Optional access tunnel component (context only) | [vendor](https://techdocs.akamai.com/guardicore-platform-agent/docs/prepare-for-ztc-setup) |

## Network telemetry

The vendor identifies outbound TLS 443 to `registration.akamai-zt.com`, `epms.akamai-zt.com`, `client-inventory-service.akamai-zt.com`, `client.akamai-zt.com`, and `etpcas.akamai.com`. Pair those destinations with GPA process/path telemetry and enrollment. `ipinfo.io` is diagnostic only; any Akamai CDN request alone is not agent evidence.

## Signing certificates

The reviewed executable allowlist does not give Windows or Mac signing subjects or a Linux repository key. Check the deployed 7.3+ package signature before signer-only correlation.

## Company and iconography

[Akamai corporate history](https://www.ir.akamai.com/node/5941) traces the U.S. company to 1998. The current Guardicore Platform Agent UI and documentation supply product iconography; service-only Linux deployment may have no visible icon.

## Analyst notes

The security advisory names five CVEs fixed in 7.4. Its prose incorrectly labels two as CVE-2025-50216 and CVE-2025-50217, while its summary and the published CVE records use 2026. The table uses the validated 2026 identifiers. The WFP DoS cases require non-default IPv6 capture/redirect policy.

## TPRM intake considerations

**Potential risk.** GPA may steer traffic, enforce DNS policy, collect inventory, and install privileged network components. Incorrect enrollment or policy can interrupt access and expose telemetry.

**Questions and evidence to request.** Request enabled EAA/SIA modules, tenant and region, DNS and tunnel routing, TLS interception, client inventory fields, event retention, admin MFA, policy exceptions, update and signing controls, offline mode, and evidence of GPA 7.4 or later.

## CVEs published in the past six months

**Verified NVD product mentions: at least 5.** These CVEs were published from 2026-06-10 through 2026-12-10 UTC and mention this product explicitly; checked 2026-12-10T16:17:15Z. No current product CPE is mapped, so this is a minimum observed list, not an exhaustive product CVE count. Check the affected edition, OS, and version for each row.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-50218](https://nvd.nist.gov/vuln/detail/CVE-2026-50218) | 2026-10-14 | Improper JWT validation can inject unauthorized client configuration after malicious user interaction. | 8.5 (v3.1, High) |
| [CVE-2026-50217](https://nvd.nist.gov/vuln/detail/CVE-2026-50217) | 2026-10-14 | Windows WFP use-after-free can cause a local kernel denial of service. | 4.7 (v3.1, Medium) |
| [CVE-2026-50216](https://nvd.nist.gov/vuln/detail/CVE-2026-50216) | 2026-10-14 | macOS DNS proxy integer underflow can terminate the privileged network extension. | 5.3 (v3.1, Medium) |
| [CVE-2026-50215](https://nvd.nist.gov/vuln/detail/CVE-2026-50215) | 2026-10-14 | Windows WFP use-after-free can crash the host under non-default IPv6 capture/redirect policy. | 4.4 (v3.1, Medium) |
| [CVE-2026-46449](https://nvd.nist.gov/vuln/detail/CVE-2026-46449) | 2026-10-14 | macOS wapptunneld interface-name handling can permit local command execution as root. | 6.7 (v3.1, Medium) |

## Threat intelligence and security research

Product-specific security updates reviewed in the six-month window:

- [Multiple vulnerabilities fixed in Akamai Guardicore Platform Agent 7.4](https://www.akamai.com/newsroom/security-advisories/guardicore-platform-agent-7-4) — 2026-09-10 UTC. Publisher advisory covering five product CVEs and recommending GPA 7.4 or later; two body IDs contain a year typo.
