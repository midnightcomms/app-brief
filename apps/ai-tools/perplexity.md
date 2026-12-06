---
title: Perplexity
slug: perplexity
category: ai-tools
presence_mode: web
summary: an AI answer engine that combines search with generated responses and citations.
vendor: Perplexity
website: https://www.perplexity.ai/
updated: '2026-12-05'
updated_utc: '2026-12-05T23:06:58Z'
supported_os:
- name: Browser-based access
  scope: Web service; access depends on a supported browser and device. This profile does not assert a native client on any operating system.
  source: https://www.perplexity.ai/
indicators:
  binaries: []
  paths: []
  domains:
  - value: www.perplexity.ai
    role: Official web entry point; presence lead, not a complete backend allowlist
    source: https://www.perplexity.ai/
  certificates: []
recent_research:
- title: How Perplexity defended against an autonomous AI attacker
  url: https://www.perplexity.ai/en-GB/hub/blog/how-perplexity-defended-against-an-autonomous-ai-attacker
  published_utc: '2026-12-02'
  scope_note: Perplexity reports automated probing for cloud credentials against its infrastructure and says its controls
    blocked access to internal systems and customer data.
---

# Perplexity

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Perplexity). No exact NVD CPE for the Perplexity web service was established from the reviewed search; similarly named products are excluded.

## Application brief

**Perplexity** is an AI answer engine that combines search with generated responses and citations. The reviewed [product site](https://www.perplexity.ai/) is the source for its current product positioning. This profile covers browser access to the service; native clients and API integrations need separate evidence before they can be attributed at the endpoint.

## Endpoint footprint

Web access can appear as a browser process, browser history entry, proxy request, or network event. A shared browser executable cannot establish Perplexity installation. No service-specific Windows process or folder is asserted here. The generated web-presence KQL and DNS Sigma rule therefore use the official entry host, `www.perplexity.ai`, rather than a browser filename.

## Network telemetry

`www.perplexity.ai` is the documented web entry point from the [official product site](https://www.perplexity.ai/). The generated KQL matches this exact hostname in `DeviceNetworkEvents` and returns the initiating process and remote endpoint; the DNS rule matches the queried host. Backend APIs, CDNs, identity providers, and regional endpoints are not enumerated by this indicator. Correlate with proxy logs, browser history, account sign-in records, and tenant or workspace controls before attributing a user or data transfer.

## Signing certificates

No native executable is attributed in this web-access profile, so there is no service-specific local signing certificate to list. Validate the browser's own signature only when investigating the browser installation; it does not identify use of Perplexity.

## Company and iconography

The service is presented under the **Perplexity** brand. The [official product site](https://www.perplexity.ai/) is the current reference for product naming, logo, and visual identity. Confirm the contracting legal entity, service operator, subprocessors, and any reseller before procurement; no logo asset is redistributed here.

## Analyst notes

This product appears in [a16z's October 2026 top-50 generative AI web products](https://a16z.com/100-gen-ai-apps-7/), which ranks web traffic, not endpoint installations. DNS or URL presence is an inventory lead and may reflect an ordinary browser visit, preview, shared link, or embedded content. Verify session ownership and authenticated use before making an approval or enforcement decision.

## TPRM intake considerations

**Potential risk.** Search questions and file uploads can reveal strategic or regulated information to an external service. Assess actual tenant settings, workflow design, and contractual terms before rating the vendor.

**Data and access to scope.** Queries, uploaded files, research history, account identity, and cited sources need review. Identify prompts, uploads, generated outputs, connected repositories or applications, account identifiers, and administrator actions that the organization permits.

**Evidence to request.** Obtain the vendor's DPA, subprocessor list, retention and deletion terms, data residency options, training and model-improvement settings, security assessment or audit report, SSO/MFA and role controls, audit export, incident notification terms, and business continuity commitments. Confirm whether enterprise controls differ from personal accounts. Define account, token, integration, and content offboarding.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

Reviewed research published in the past six calendar months as of 2026-12-05:

- [How Perplexity defended against an autonomous AI attacker](https://www.perplexity.ai/en-GB/hub/blog/how-perplexity-defended-against-an-autonomous-ai-attacker) — 2026-12-02 UTC. Perplexity reports automated probing for cloud credentials against its infrastructure and says its controls blocked access to internal systems and customer data.
