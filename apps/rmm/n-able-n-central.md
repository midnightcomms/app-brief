---
title: N-able N-central
slug: n-able-n-central
category: rmm
summary: MSP RMM with classic and modern agents, monitoring, patching, and remote tasks.
vendor: N-able
website: https://www.n-able.com/products/n-central
updated: '2026-12-25'
updated_utc: '2026-12-25T16:43:13Z'
supported_os:
- name: Windows
  scope: Installed endpoint agent; feature support varies by edition and release.
  source: https://documentation.n-able.com/N-central/userguide/Content/Deploying/Agent/Agents_SupportedOSs.html
  source_party: first-party
- name: macOS
  scope: Installed endpoint agent; feature support varies by edition and release.
  source: https://documentation.n-able.com/N-central/userguide/Content/Deploying/Agent/Agents_SupportedOSs.html
  source_party: first-party
- name: Linux
  scope: Installed endpoint agent; feature support varies by edition and release.
  source: https://documentation.n-able.com/N-central/userguide/Content/Deploying/Agent/Agents_SupportedOSs.html
  source_party: first-party
indicators:
  binaries:
  - value: agent.exe
    role: N-central Windows agent or support component
    source: https://lolrmm.io/api/rmm_tools.json
    source_party: third-party
  - value: AgentMaint.exe
    role: N-central Windows agent or support component
    source: https://lolrmm.io/api/rmm_tools.json
    source_party: third-party
  - value: AgentMonitor.exe
    role: N-central Windows agent or support component
    source: https://lolrmm.io/api/rmm_tools.json
    source_party: third-party
  - value: msp-agent-core.exe
    role: N-central Windows agent or support component
    source: https://lolrmm.io/api/rmm_tools.json
    source_party: third-party
  paths:
  - value: C:\Program Files (x86)\N-able Technologies\Windows Agent\bin\
    role: Classic Windows agent directory
    source: https://lolrmm.io/api/rmm_tools.json
    source_party: third-party
  - value: C:\Program Files (x86)\Msp Agent\
    role: Modern agent directory
    source: https://lolrmm.io/api/rmm_tools.json
    source_party: third-party
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes: []
    paths:
    - value: /Library/MspAgent
      role: Modern N-central agent executable and support-file directory on macOS; context only because native executable name is unverified
      source: https://documentation.n-able.com/N-central/userguide/Content/Modern-agent/modern-agent.htm
      source_party: first-party
      detect: false
    - value: /Applications/Mac_agent.app/Contents/Daemon/etc/
      role: Classic N-central Mac Agent data/configuration directory for agent version 12.1 and later; context only
      source: https://documentation.n-able.com/N-central/troubleshooting/Content/kb/N-central-Mac-Agent-Exclusions-for-third-party-AV-products.htm
      source_party: first-party
      detect: false
recent_research:
- title: N-able security advisory (AV26-885) – Update 2
  url: https://www.cyber.gc.ca/en/alerts-advisories/n-able-security-advisory-av26-885
  published_utc: '2026-09-08'
  scope_note: Canadian Centre for Cyber Security reports CISA added N-central CVE-2026-86218 to KEV; this is a server flaw,
    not an endpoint agent indicator.
---

# N-able N-central

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:n-able:n-central:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=N-able+N-central). NVD's N-central family covers the management platform; a server CVE is not automatically an agent vulnerability.

## Application brief

N-central combines monitoring, patch and software deployment, scheduled scripts, and remote control. Vendor documentation distinguishes a classic Windows Agent from the newer MSP Agent; installation and process evidence can therefore differ across migration states. [Product information](https://www.n-able.com/products/n-central).

## Endpoint footprint

N-able's [Modern Agent guide](https://documentation.n-able.com/N-central/userguide/Content/Modern-agent/modern-agent.htm) places its macOS executable and support files in `/Library/MspAgent` and names the `MspAgent` daemon. It says this agent runs alongside the classic N-central agent on macOS agent 3.10.0 and later. The guide does not name the macOS native executable, so `MspAgent` is retained as a service label in prose rather than turned into a process detection. A separate [classic-agent exclusion guide](https://documentation.n-able.com/N-central/troubleshooting/Content/kb/N-central-Mac-Agent-Exclusions-for-third-party-AV-products.htm) lists `/Applications/Mac_agent.app/Contents/Daemon/etc/` for version 12.1 and later. Both directories are first-party, product-scoped context (reviewed 2026-12-06T21:15:27Z); neither is an asserted executable path. N-sight RMM uses a different Mac Agent and is not interchangeable here.

LOLRMM lists classic AgentMaint.exe and AgentMonitor.exe alongside msp-agent-core.exe and two Windows directories. A generic agent.exe filename is lower confidence and should be corroborated with the N-able path and signature.

## Network telemetry

N-central may be self-hosted or tenant-hosted. Agent communication is deployment-specific, so no fixed RemoteUrl is automatically treated as an indicator. Use the process network hunt to identify the actual management host.

## Signing certificates

No complete product-scoped certificate was verified. The signing KQL joins process SHA1 with Defender certificate telemetry; review observed signers rather than assuming a fixed publisher certificate.

## Company and iconography

N-able originated in Ottawa in 2000 and publishes N-central under its current brand. Its official product page is the iconography source. [Company evidence](https://www.n-able.com/it/blog/happy-anniversary-to-me). This catalog links to vendor imagery instead of copying its logo.

## Analyst notes

The generated KQL, Sigma, and LogScale files are application-presence leads. Compare process name with full image path, observed file signature, tenant enrollment, installer lineage, and an authorized support ticket. Names can be imitated, and a signed vendor installer can enroll a device into an attacker-controlled tenant.

## TPRM intake considerations

**Potential risk.** Server-side compromise could affect many enrolled clients. N-central has a recent exploited server CVE, so intake should include server version, hotfix status, external exposure, and incident response ownership. This is a capability-based scenario, not an allegation about the vendor.

**Questions and evidence to request.**

- Confirm the contracting entity, hosting model, management tenant, MSP and subcontractor access, supported endpoint groups, and any bundled remote-control products.
- Require MFA or SSO, scoped technician roles, script approval, remote-session controls, audit-log retention and export. Request screenshots or configuration exports from the proposed tenant.
- Map collected inventory, command output, credentials, file-transfer content, and personal data; obtain the DPA, region, retention, subprocessors, and incident-notification terms.
- Ask for current independent assurance evidence with service scope and exceptions, a penetration-test summary, resilience objectives, and evidence of vulnerability remediation.
- Define offboarding: revoke administrators and API tokens, disable remote sessions, remove agents and add-ons, export required logs, and confirm tenant-data deletion.

## CVEs published in the past six months

**NVD count for mapped CPE: 11.** CVEs published from 2026-06-25 through 2026-12-25 UTC and associated with the mapped CPE family; checked 2026-12-25T16:29:28Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-148710](https://nvd.nist.gov/vuln/detail/CVE-2026-148710) | 2026-12-09 | Multiple pages in the N-able N-central web interface before 2026.4.1 HF5 display stored text as HTML without neutralising it, including names and values entered by users, data reported by monitored devices and agents, and data returned by PSA integrations. An attacker who can supply such data can execute script in the browser of an authenticated user who… | 6.3 (v4.0, MEDIUM) |
| [CVE-2026-148709](https://nvd.nist.gov/vuln/detail/CVE-2026-148709) | 2026-12-09 | Multiple pages in the N-able N-central web interface before 2026.4.1 HF5 write request parameters into the response without neutralising them, and the main panel loader accepts a content address on another origin. A remote attacker can execute script in the browser of an authenticated user who opens a crafted link, and act in N-central with that user's… | 6.3 (v4.0, MEDIUM) |
| [CVE-2026-148708](https://nvd.nist.gov/vuln/detail/CVE-2026-148708) | 2026-12-09 | N-able N-central before 2026.4.1 HF5 does not check permissions on the outbound mail relay (SMTP authentication) and disk diagnostics administration pages, or permissions and ownership when returning automation policy information. An authenticated attacker with low privileges can read and change the server's outbound mail relay settings and read… | 8.6 (v4.0, HIGH) |
| [CVE-2026-148707](https://nvd.nist.gov/vuln/detail/CVE-2026-148707) | 2026-12-09 | The custom branding function in N-able N-central before 2026.4.1 HF5 passes user-supplied values to the LESS stylesheet compiler without validation. An authenticated attacker who can edit branding settings can inject LESS directives, including plugin directives, to execute arbitrary code on the N-central server. | 8.6 (v4.0, HIGH) |
| [CVE-2026-148706](https://nvd.nist.gov/vuln/detail/CVE-2026-148706) | 2026-12-09 | N-able N-central before 2026.4.1 HF5 loads a Java class named by the stored value type of a profile setting, and request parameter binding allows a user to change that value type. An authenticated attacker with low privileges can cause the server to load a class of their choosing and execute arbitrary code as the N-central service account. | 8.7 (v4.0, HIGH) |
| [CVE-2026-148705](https://nvd.nist.gov/vuln/detail/CVE-2026-148705) | 2026-12-09 | Multiple web interface functions in N-able N-central before 2026.4.1 HF5, including the page title, branding custom text and report category handling, evaluate user-supplied text as OGNL expressions. An authenticated attacker can use this to write files to the server and execute arbitrary code as the N-central service account. | 8.7 (v4.0, HIGH) |
| [CVE-2026-148704](https://nvd.nist.gov/vuln/detail/CVE-2026-148704) | 2026-12-09 | System scripts in N-able N-central before 2026.4.1 HF5 that run as root use the stored UI Port setting without validating that it is a port number. An attacker who can modify the stored setting can execute arbitrary operating system commands as root on the N-central server. | 8.6 (v4.0, HIGH) |
| [CVE-2026-148703](https://nvd.nist.gov/vuln/detail/CVE-2026-148703) | 2026-12-09 | The device filter import function in N-able N-central before 2026.4.1 HF5 does not validate filter column names against the set of known filter fields before using them in database queries. An authenticated attacker with low privileges can import a crafted filter to execute arbitrary SQL statements against the N-central database. | 8.7 (v4.0, HIGH) |
| [CVE-2026-86218](https://nvd.nist.gov/vuln/detail/CVE-2026-86218) | 2026-09-06 | N-central is vulnerable to a pre-auth remote code execution This issue affects N-central: before 2026.3.1.14. | 10.0 (v4.0, CRITICAL) |
| [CVE-2026-18577](https://nvd.nist.gov/vuln/detail/CVE-2026-18577) | 2026-08-02 | An incomplete patch for CVE-2026-18556 allows for authentication bypass and account takeover in N-central Versions through 2026.3.1 | 8.2 (v4.0, HIGH) |
| [CVE-2026-18556](https://nvd.nist.gov/vuln/detail/CVE-2026-18556) | 2026-08-01 | Authentication bypass using an alternate path or channel vulnerability in N-able N-central allows Authentication Bypass. This issue affects N-central: through 2026.1. | 8.2 (v4.0, HIGH) |

## Threat intelligence and security research

Reviewed research published in the past six calendar months:

- [N-able security advisory (AV26-885) – Update 2](https://www.cyber.gc.ca/en/alerts-advisories/n-able-security-advisory-av26-885) — 2026-09-08 UTC. Canadian Centre for Cyber Security reports CISA added N-central CVE-2026-86218 to KEV; this is a server flaw, not an endpoint agent indicator.
