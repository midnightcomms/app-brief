---
title: SuperOps
slug: superops
category: rmm
summary: Unified MSP PSA and RMM with endpoint automation and remote support.
vendor: SuperOps
website: https://superops.com/
updated: '2026-12-06'
updated_utc: '2026-12-06T02:12:09Z'
supported_os:
- name: Windows
  scope: Installed endpoint agent; feature support varies by edition and release.
  source: https://support.superops.com/en/articles/12068179-defining-support-for-operating-systems-nearing-end-of-life
  source_party: first-party
- name: macOS
  scope: Installed endpoint agent; feature support varies by edition and release.
  source: https://support.superops.com/en/articles/12068179-defining-support-for-operating-systems-nearing-end-of-life
  source_party: first-party
indicators:
  binaries:
  - value: superops.exe
    role: Windows endpoint agent
    source: https://lolrmm.io/api/rmm_tools.json
    source_party: third-party
  - value: superopsticket.exe
    role: Windows ticket/support component
    source: https://lolrmm.io/api/rmm_tools.json
    source_party: third-party
  paths: []
  domains: []
  certificates:
  - subject: CN=Superops Inc.,O=Superops Inc.,ST=Delaware,C=US
    issuer: CN=Sectigo Public Code Signing CA R36,O=Sectigo Limited,C=GB
    serial: 3E4F07839D574985804DA55C80B5D9C0
    sha256: 9B0A013788114170919CF3EFFBC0DA9FB8D90CE8A960C88ACE6A82A0153F7690
    valid_to: '2026-07-13'
    source: https://lolrmm.io/api/rmm_tools.json
    source_party: third-party
recent_research: []
---

# SuperOps

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=SuperOps). No exact NVD CPE for the SuperOps endpoint agent was returned by the reviewed search.

## Application brief

SuperOps combines endpoint monitoring, patching, automation, and remote support with PSA and ticket workflows. Its published OS policy identifies supported Windows and macOS agent versions; a broad marketing claim of Linux support does not establish the same local process names. [Product information](https://superops.com/).

## Endpoint footprint

LOLRMM lists superops.exe and superopsticket.exe. These are third-party observations; an installation directory was not established from the reviewed sources.

## Network telemetry

The agent reports to a cloud tenant. A stable exact agent endpoint was not verified; generated network KQL collects destinations initiated by the two documented Windows processes.

## Signing certificates

The Superops Inc. DER certificate in LOLRMM has expired. It documents historical signing only. Other certificates in the feed belong to an ISL Online remote-access component and are intentionally excluded.

## Company and iconography

SuperOps says it began in 2020. Its press room provides current logos, positioning, and company facts. [Company evidence](https://superops.com/press-room). This catalog links to vendor imagery instead of copying its logo.

## Analyst notes

The generated KQL, Sigma, and LogScale files are application-presence leads. Compare process name with full image path, observed file signature, tenant enrollment, installer lineage, and an authorized support ticket. Names can be imitated, and a signed vendor installer can enroll a device into an attacker-controlled tenant.

## TPRM intake considerations

**Potential risk.** Combining RMM and PSA can expose both endpoint control and client service data to a compromised technician or integration. This is a capability-based scenario, not an allegation about the vendor.

**Questions and evidence to request.**

- Confirm the contracting entity, hosting model, management tenant, MSP and subcontractor access, supported endpoint groups, and any bundled remote-control products.
- Require MFA or SSO, scoped technician roles, script approval, remote-session controls, audit-log retention and export. Request screenshots or configuration exports from the proposed tenant.
- Map collected inventory, command output, credentials, file-transfer content, and personal data; obtain the DPA, region, retention, subprocessors, and incident-notification terms.
- Ask for current independent assurance evidence with service scope and exceptions, a penetration-test summary, resilience objectives, and evidence of vulnerability remediation.
- Define offboarding: revoke administrators and API tokens, disable remote sessions, remove agents and add-ons, export required logs, and confirm tenant-data deletion.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No reviewed security or malware research is linked to this profile as of its last updated UTC timestamp. Check current vendor advisories and independent reporting before relying on this list.
