---
title: HP Wolf Security / Sure Click
slug: hp-wolf-security
category: endpoint-security
summary: HP Windows endpoint isolation suite component, Sure Click, with optional Wolf controller and related protection
  modules.
vendor: HP Inc.
website: https://www.hpwolf.com/en/solutions/sure-click/
updated: '2026-12-10'
updated_utc: '2026-12-10T16:11:23Z'
supported_os:
- name: Windows
  scope: HP Sure Click/HP Wolf Security for Business on supported Windows endpoints.
  source: https://enterprisesecurity.hp.com/cloud-login/s/article/Bromium-and-Third-Party-Software-Interoperability-Guide?language=en_US
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: BrService.exe
    role: Sure Click host management service.
    source: https://enterprisesecurity.hp.com/cloud-login/s/article/Bromium-Isolation-Monitoring-Services-Defined?language=en_US
    source_party: first-party
    detect: true
  - value: BrHostSvr.exe
    role: Sure Click host-to-micro-VM broker.
    source: https://enterprisesecurity.hp.com/cloud-login/s/article/Bromium-Isolation-Monitoring-Services-Defined?language=en_US
    source_party: first-party
    detect: true
  - value: Br-uxendm.exe
    role: Sure Click isolated micro-VM process; appears during content isolation.
    source: https://enterprisesecurity.hp.com/cloud-login/s/article/Bromium-Isolation-Monitoring-Services-Defined?language=en_US
    source_party: first-party
    detect: false
  - value: BemSvc.exe
    role: Endpoint monitoring service for Enterprise configuration.
    source: https://enterprisesecurity.hp.com/cloud-login/s/article/Bromium-Isolation-Monitoring-Services-Defined?language=en_US
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files\HP\Sure Click\servers\
    role: Sure Click Enterprise service component directory.
    source: https://enterprisesecurity.hp.com/cloud-login/s/article/Bromium-and-Third-Party-Software-Interoperability-Guide?language=en_US
    source_party: first-party
    detect: true
  domains: []
  certificates: []
platform_indicators: {}
recent_research:
- title: HP Sure Click Kernel Buffer Overflow
  url: https://nvd.nist.gov/vuln/detail/CVE-2026-106177
  published_utc: '2026-10-08'
  scope_note: CVE-2026-106177 affects HP Sure Click before 4.4.33, including specified Wolf packages.
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=HP%20Wolf%20Security%20/%20Sure%20Click
  scope_note: No exact HP Wolf umbrella CPE was verified; the listed CVE is a vendor-confirmed Sure Click component
    issue.
cve_snapshot:
  checked_utc: '2026-12-10T16:11:23Z'
  window_start_utc: '2026-06-10'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves:
  - id: CVE-2026-106177
    published_utc: '2026-10-08'
    summary: Kernel buffer overflow in Sure Click before 4.4.33 may permit local privilege escalation or arbitrary
      code execution.
    score: 6.4
    score_version: '3.1'
    severity: MEDIUM
    evidence_url: https://support.hp.com/us-en/document/ish_15759419-15759442-16/hpsbhf04157
    scope_note: Applies to installed Sure Click component in named Wolf editions before 4.4.33.
  cve_basis: vendor-confirmed-component
first_party_domains:
- hp.com
---

# HP Wolf Security / Sure Click

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=HP%20Wolf%20Security%20/%20Sure%20Click). No exact HP Wolf umbrella CPE was verified; the listed CVE is a vendor-confirmed Sure Click component issue.


## Application brief

HP Wolf Security is an umbrella for hardware and software controls. This card scopes the installed **Sure Click** Windows isolation client, which opens untrusted documents and web sessions in micro-VMs; Sure Sense and controller-only deployments are distinct capabilities. Detection of the Sure Click service cannot establish every Wolf module.

## Endpoint footprint

The [HP service guide](https://enterprisesecurity.hp.com/cloud-login/s/article/Bromium-Isolation-Monitoring-Services-Defined?language=en_US) names `BrService.exe`, `BrHostSvr.exe`, optional `Br-uxendm.exe`, and `BemSvc.exe`. HP [interoperability guidance](https://enterprisesecurity.hp.com/cloud-login/s/article/Bromium-and-Third-Party-Software-Interoperability-Guide?language=en_US) gives `C:\Program Files\HP\Sure Click\servers\`; runtime micro-VM processes are intermittent. Correlate service image path, product display name, and management enrollment. Reviewed 2026-12-10T16:11:23Z UTC.

## Operating system support

Windows: HP Sure Click/HP Wolf Security for Business on supported Windows endpoints.

## Network telemetry

Sure Click can connect to a tenant or on-prem Wolf/Sure Controller for policy and event upload. No unique global FQDN is valid across controller modes; inspect the configured controller URL and the service initiating TLS.

## Signing certificates

No current Sure Click leaf certificate subject or serial was established. Review HP-signed installer and on-host `BrService.exe` signature, including the acquired Bromium component lineage.

## Company and iconography

[HP Inc.](https://www.hp.com/us-en/hp-information.html) is the U.S. company formed by the 2015 Hewlett-Packard split; the broader Hewlett-Packard heritage dates to 1939. Wolf uses a stylized wolf head and dark blue security identity. Bromium technology is part of Sure Click lineage.

## Analyst notes

The October 2026 [HP Sure Click kernel buffer overflow advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-106177) affects builds before 4.4.33 and names Wolf for Business/Pro and Sure Click Enterprise. Validate installed build and exploit preconditions, not just the product umbrella.

## TPRM intake considerations

**Potential risk.** Micro-VM isolation and kernel components operate with high privilege. A local elevation issue affects unpatched builds.

**Questions and evidence to request.** Request Sure Click build and license, 4.4.33+ patch evidence, controller deployment mode and region, isolation policy, browser/Office integration, event retention, admin MFA/audit, signing chain, and removal plan.

## CVEs published in the past six months

**Vendor-confirmed inherited-component CVEs: at least 1.** These NVD CVEs were published from 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T16:11:23Z. The publisher's linked release notes document fixes in this application, while NVD names the shared component rather than mapping the CVEs to this product. Verify the affected application and component versions before treating an installed build as vulnerable. This is a minimum observed list, not an exhaustive product CVE count.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-106177](https://nvd.nist.gov/vuln/detail/CVE-2026-106177) | 2026-10-08 | Kernel buffer overflow in Sure Click before 4.4.33 may permit local privilege escalation or arbitrary code execution. [Vendor confirmation](https://support.hp.com/us-en/document/ish_15759419-15759442-16/hpsbhf04157) | 6.4 (v3.1, MEDIUM) |


## Threat intelligence and security research

Reviewed research published in the past six calendar months as of 2026-12-10:

- [HP Sure Click Kernel Buffer Overflow](https://nvd.nist.gov/vuln/detail/CVE-2026-106177) — 2026-10-08 UTC. CVE-2026-106177 affects HP Sure Click before 4.4.33, including specified Wolf packages.
