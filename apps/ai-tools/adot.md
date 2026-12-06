---
title: Adot
slug: adot
category: ai-tools
presence_mode: web
summary: SK Telecom's AI assistant for search, notes, and model-assisted answers.
vendor: SK Telecom
website: https://adot.ai/
updated: '2026-12-05'
updated_utc: '2026-12-05T23:06:58Z'
supported_os:
- name: Browser-based access
  scope: Web service; access depends on a supported browser and device. This profile does not assert a native client on any operating system.
  source: https://adot.ai/
indicators:
  binaries: []
  paths: []
  domains:
  - value: adot.ai
    role: Official web entry point; presence lead, not a complete backend allowlist
    source: https://adot.ai/
  certificates: []
recent_research: []
---

# Adot

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Adot). No exact NVD CPE for the Adot web service was established from the reviewed search; similarly named products are excluded.

## Application brief

**A.Dot (Adot)** is SK Telecom's AI assistant for search, notes, and model-assisted answers. [SK Telecom identifies `adot.ai` as its PC web service](https://news.sktelecom.com/207937). This profile covers browser access to the service; native clients and API integrations need separate evidence before they can be attributed at the endpoint.

## Endpoint footprint

Web access can appear as a browser process, browser history entry, proxy request, or network event. A shared browser executable cannot establish Adot installation. No service-specific Windows process or folder is asserted here. The generated web-presence KQL and DNS Sigma rule therefore use the official entry host, `adot.ai`, rather than a browser filename.

## Network telemetry

`adot.ai` is the documented web entry point from the [official product site](https://adot.ai/). The generated KQL matches this exact hostname in `DeviceNetworkEvents` and returns the initiating process and remote endpoint; the DNS rule matches the queried host. Backend APIs, CDNs, identity providers, and regional endpoints are not enumerated by this indicator. Correlate with proxy logs, browser history, account sign-in records, and tenant or workspace controls before attributing a user or data transfer.

## Signing certificates

No native executable is attributed in this web-access profile, so there is no service-specific local signing certificate to list. Validate the browser's own signature only when investigating the browser installation; it does not identify use of Adot.

## Company and iconography

The service is presented under the **A.Dot / Adot** brand and is operated by **SK Telecom Co., Ltd.** [SK Telecom's announcement](https://news.sktelecom.com/207937) connects the web domain with its AI assistant. Use the [official product site](https://adot.ai/) for current iconography. SK Telecom's [financial report](https://www.sktelecom.com/img/eng/audit/20250311/FY2024_Audit_Report%28Consolidated%29.pdf#page=15) records its 1984 incorporation in South Korea. Confirm the contracting entity, subprocessors, and regional data handling before procurement; no logo asset is redistributed here.

## Analyst notes

This product appears in [a16z's October 2026 top-50 generative AI web products](https://a16z.com/100-gen-ai-apps-7/), which ranks web traffic, not endpoint installations. DNS or URL presence is an inventory lead and may reflect an ordinary browser visit, preview, shared link, or embedded content. Verify session ownership and authenticated use before making an approval or enforcement decision.

## TPRM intake considerations

**Potential risk.** Search prompts may disclose internal plans or identifiers to an external service. Assess actual tenant settings, workflow design, and contractual terms before rating the vendor.

**Data and access to scope.** Search questions, retrieved pages, and any account-linked history need classification. Identify prompts, uploads, generated outputs, connected repositories or applications, account identifiers, and administrator actions that the organization permits.

**Evidence to request.** Obtain the vendor's DPA, subprocessor list, retention and deletion terms, data residency options, training and model-improvement settings, security assessment or audit report, SSO/MFA and role controls, audit export, incident notification terms, and business continuity commitments. Confirm whether enterprise controls differ from personal accounts. Define account, token, integration, and content offboarding.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No reviewed security or malware research is linked to this profile as of its last updated UTC timestamp. Check current vendor advisories and independent reporting before relying on this list.
