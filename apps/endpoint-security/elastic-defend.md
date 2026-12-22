---
title: Elastic Defend (Elastic Endpoint)
slug: elastic-defend
category: endpoint-security
summary: Elastic Security endpoint integration that runs an Elastic Endpoint process under Elastic Agent policy.
vendor: Elastic
website: https://www.elastic.co/security/endpoint-security
updated: '2026-12-22'
updated_utc: '2026-12-22T22:23:02Z'
supported_os:
- name: Windows
  scope: Elastic Defend integration with the Windows Elastic Endpoint component.
  source: https://www.elastic.co/docs/reference/integrations/endpoint
  source_party: first-party
- name: macOS
  scope: Elastic Defend integration with the macOS Elastic Endpoint component.
  source: https://www.elastic.co/docs/reference/integrations/endpoint
  source_party: first-party
- name: Linux
  scope: Elastic Defend integration with the Linux Elastic Endpoint component.
  source: https://www.elastic.co/docs/reference/integrations/endpoint
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: elastic-endpoint.exe
    role: Windows Elastic Defend endpoint executable, distinct from generic Elastic Agent.
    source: https://www.elastic.co/docs/reference/security/endpoint-command-reference
    source_party: first-party
    detect: true
  paths:
  - value: C:\Program Files\Elastic\Endpoint\
    role: Vendor-documented Windows Elastic Endpoint installation directory.
    source: https://www.elastic.co/docs/reference/security/endpoint-command-reference
    source_party: first-party
    detect: true
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: elastic-endpoint
      role: macOS Elastic Defend component executable.
      source: https://www.elastic.co/docs/reference/security/endpoint-command-reference
      source_party: first-party
      detect: true
    paths:
    - value: /Library/Elastic/Endpoint/elastic-endpoint
      role: Vendor-documented macOS Elastic Endpoint executable path.
      source: https://www.elastic.co/docs/reference/security/endpoint-command-reference
      source_party: first-party
      detect: true
  Linux:
    processes:
    - value: elastic-endpoint
      role: Linux Elastic Defend component executable.
      source: https://www.elastic.co/docs/reference/security/endpoint-command-reference
      source_party: first-party
      detect: true
    paths:
    - value: /opt/Elastic/Endpoint/elastic-endpoint
      role: Vendor-documented Linux Elastic Endpoint executable path.
      source: https://www.elastic.co/docs/reference/security/endpoint-command-reference
      source_party: first-party
      detect: true
recent_research:
- title: Kibana 8.19.19, 9.3.8, 9.4.4 Security Update (ESA-2026-102; CVE-2026-72661)
  url: https://discuss.elastic.co/t/kibana-8-19-19-9-3-8-9-4-4-security-update-esa-2026-102/389513
  published_utc: '2026-08-13'
  scope_note: Kibana authorization flaw exposed Elastic Defend response-action records; this is a management-plane
    issue, not an endpoint binary CVE.
- title: Kibana 8.19.20, and 9.4.5 Security Update (ESA-2026-96; CVE-2026-72665)
  url: https://discuss.elastic.co/t/kibana-8-19-20-and-9-4-5-security-update-esa-2026-96/389528
  published_utc: '2026-08-13'
  scope_note: Kibana privilege flaw could trigger Elastic Defend host response actions when enrolled agents were
    present; management-plane issue.
- title: Kibana 9.4.5 Security Update (ESA-2026-89; CVE-2026-72672)
  url: https://discuss.elastic.co/t/kibana-9-4-5-security-update-esa-2026-89/389536
  published_utc: '2026-08-13'
  scope_note: Kibana field-value suggestions exposed Elastic Defend event data; management-plane issue.
---

# Elastic Defend (Elastic Endpoint)

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:elastic:endpoint_security:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Elastic%20Endpoint%20Security). NVD has an Elastic Endpoint Security application family. NVD also maps CVE-2026-56152 to this CPE, although its description identifies a Kibana response-action authorization flaw. This mapping does not establish an endpoint-agent binary vulnerability; assess the Kibana control plane and affected version separately.

## Application brief

[Elastic Defend](https://www.elastic.co/security/endpoint-security) is the endpoint protection integration in Elastic Security. An Elastic Agent policy enables the Defend integration, which deploys the separate `elastic-endpoint` component for prevention, event collection, and response. An `elastic-agent` process alone cannot establish Defend installation. Elastic appeared in both the [2026 business-security comparison](https://av-comparatives.org/tests/business-security-test-august-september-2026-factsheet/) and [2026 EPR test](https://av-comparatives.org/endpoint-prevention-response-epr-test-2026/).

## Endpoint footprint

Elastic's [Endpoint command reference](https://www.elastic.co/docs/reference/security/endpoint-command-reference) gives `C:\Program Files\Elastic\Endpoint\elastic-endpoint.exe` on Windows, `/Library/Elastic/Endpoint/elastic-endpoint` on macOS, and `/opt/Elastic/Endpoint/elastic-endpoint` on Linux. The [integration reference](https://www.elastic.co/docs/reference/integrations/endpoint) covers all three OSs. These are product-component paths; Elastic Agent installation, Fleet enrollment, and an active Defend policy should be checked separately.

Reviewed 2026-12-10T15:40:12Z UTC. Package managers and managed upgrades may change ancillary directories, but the listed endpoint executable paths are vendor-documented identity leads.

## Network telemetry

Defend traffic is governed through Elastic Agent/Fleet and the deployment's configured Fleet Server, Elasticsearch, proxy, and artifact sources. The reviewed endpoint reference does not name one fixed universal hostname. Use policy and Fleet output configuration to identify expected destinations, then correlate process-level egress; generic `elastic.co` traffic is not proof that Defend is running.

## Signing certificates

Elastic's [Endpoint Security 8.1 release note](https://www.elastic.co/guide/en/security/8.19/release-notes-header-8.1.0.html) says the Windows `elastic-endpoint.exe` primary signer changed from **ELASTICSEARCH B.V.** to **Elasticsearch, Inc.** This is a product-specific historical signer transition, not a guarantee for every installed build. No current leaf certificate SHA-256 fingerprint was verified; inspect the observed file's signature and chain.

## Company and iconography

[Elastic's corporate filing](https://www.sec.gov/Archives/edgar/data/1707753/000170775323000039/annualreport-fiscalyear2023.pdf#page=18) says Elastic N.V. was established in **2012** in the **Netherlands**; its corporate seat is Amsterdam. The current [Elastic Endpoint Security product page](https://www.elastic.co/security/endpoint-security) is the reference for the multicolor Elastic mark and Defend naming. Confirm the contracting subsidiary and cloud region for the actual tenant.

## Analyst notes

Check that `elastic-endpoint` is present under the documented OS path and belongs to an active Elastic Defend policy. Confirm package signature, Fleet enrollment, policy version, protection state, and output endpoint. The August 2026 Kibana advisories concern management-plane rights over Defend data/actions and must not be misreported as vulnerabilities in the endpoint executable.

## TPRM intake considerations

**Potential risk.** Defend collects host telemetry and may run response actions. The surrounding Kibana/Fleet privileges govern who can view endpoint data, author detections, and act on hosts; the linked 2026 Kibana advisories show concrete access-control failure modes.

**Questions and evidence to request.** Obtain the Elastic Cloud or self-managed topology, version matrix for Kibana/Fleet/Endpoint, RBAC and API-key scopes, SSO/MFA, audit logging, action approval, data/index retention, sample collection, encryption and region, Fleet outputs, agent policy changes, package updates, and remediation evidence for the linked management-plane advisories.

## CVEs published in the past six months

**NVD count for mapped CPE: 1.** CVEs published from 2026-06-22 through 2026-12-22 UTC and associated with the mapped CPE family; checked 2026-12-22T22:10:05Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-56152](https://nvd.nist.gov/vuln/detail/CVE-2026-56152) | 2026-07-01 | Incorrect Authorization (CWE-863) in Kibana can lead to unauthorized information disclosure via Accessing Functionality Not Properly Constrained by ACLs (CAPEC-1). Under certain conditions, a low-privileged authenticated user can access response action data that they are not authorized to view. | 5.3 (v3.1, MEDIUM) |

## Threat intelligence and security research

Reviewed research published in the past six calendar months as of 2026-12-10:

- [Kibana 8.19.19, 9.3.8, 9.4.4 Security Update (ESA-2026-102; CVE-2026-72661)](https://discuss.elastic.co/t/kibana-8-19-19-9-3-8-9-4-4-security-update-esa-2026-102/389513) — 2026-08-13 UTC. Kibana authorization flaw exposed Elastic Defend response-action records; this is a management-plane issue, not an endpoint binary CVE.
- [Kibana 8.19.20, and 9.4.5 Security Update (ESA-2026-96; CVE-2026-72665)](https://discuss.elastic.co/t/kibana-8-19-20-and-9-4-5-security-update-esa-2026-96/389528) — 2026-08-13 UTC. Kibana privilege flaw could trigger Elastic Defend host response actions when enrolled agents were present; management-plane issue.
- [Kibana 9.4.5 Security Update (ESA-2026-89; CVE-2026-72672)](https://discuss.elastic.co/t/kibana-9-4-5-security-update-esa-2026-89/389536) — 2026-08-13 UTC. Kibana field-value suggestions exposed Elastic Defend event data; management-plane issue.
