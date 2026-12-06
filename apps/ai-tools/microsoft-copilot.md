---
title: Microsoft Copilot
slug: microsoft-copilot
category: ai-tools
presence_mode: web
summary: an AI assistant for web questions, content creation, and Microsoft account workflows.
vendor: Microsoft
website: https://copilot.microsoft.com/
updated: '2026-12-05'
updated_utc: '2026-12-05T23:06:58Z'
supported_os:
- name: Browser-based access
  scope: Web service; access depends on a supported browser and device. This profile does not assert a native client on any operating system.
  source: https://copilot.microsoft.com/
indicators:
  binaries: []
  paths: []
  domains:
  - value: copilot.microsoft.com
    role: Official web entry point; presence lead, not a complete backend allowlist
    source: https://copilot.microsoft.com/
  certificates: []
recent_research:
- title: 'AI brands as bait: How threat actors are using the AI hype in social engineering'
  url: https://www.microsoft.com/en-us/security/blog/2026/06/08/ai-brands-as-bait-how-threat-actors-are-using-the-ai-hype-in-social-engineering/
  published_utc: '2026-06-08'
  scope_note: Microsoft notes Copilot branding used in AI-themed social engineering; the report does not claim the consumer
    Copilot service was compromised.
---

# Microsoft Copilot

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Microsoft+Copilot). NVD lists GitHub Copilot and Microsoft 365 Copilot; this brief covers the separate consumer Copilot web service.

## Application brief

**Microsoft Copilot** is an AI assistant for web questions, content creation, and Microsoft account workflows. The reviewed [product site](https://copilot.microsoft.com/) is the source for its current product positioning. This profile covers browser access to the service; native clients and API integrations need separate evidence before they can be attributed at the endpoint.

## Endpoint footprint

Web access can appear as a browser process, browser history entry, proxy request, or network event. A shared browser executable cannot establish Microsoft Copilot installation. No service-specific Windows process or folder is asserted here. The generated web-presence KQL and DNS Sigma rule therefore use the official entry host, `copilot.microsoft.com`, rather than a browser filename.

## Network telemetry

`copilot.microsoft.com` is the documented web entry point from the [official product site](https://copilot.microsoft.com/). The generated KQL matches this exact hostname in `DeviceNetworkEvents` and returns the initiating process and remote endpoint; the DNS rule matches the queried host. Backend APIs, CDNs, identity providers, and regional endpoints are not enumerated by this indicator. Correlate with proxy logs, browser history, account sign-in records, and tenant or workspace controls before attributing a user or data transfer.

## Signing certificates

No native executable is attributed in this web-access profile, so there is no service-specific local signing certificate to list. Validate the browser's own signature only when investigating the browser installation; it does not identify use of Microsoft Copilot.

## Company and iconography

The service is presented under the **Microsoft** brand. The [official product site](https://copilot.microsoft.com/) is the current reference for product naming, logo, and visual identity. Confirm the contracting legal entity, service operator, subprocessors, and any reseller before procurement; no logo asset is redistributed here.

## Analyst notes

This product appears in [a16z's October 2026 top-50 generative AI web products](https://a16z.com/100-gen-ai-apps-7/), which ranks web traffic, not endpoint installations. DNS or URL presence is an inventory lead and may reflect an ordinary browser visit, preview, shared link, or embedded content. Verify session ownership and authenticated use before making an approval or enforcement decision.

## TPRM intake considerations

**Potential risk.** Business and consumer Copilot experiences have different governance; distinguish accounts and data boundaries. Assess actual tenant settings, workflow design, and contractual terms before rating the vendor.

**Data and access to scope.** Prompts, files, account identity, generated outputs, and any Microsoft 365 grounding scope need review. Identify prompts, uploads, generated outputs, connected repositories or applications, account identifiers, and administrator actions that the organization permits.

**Evidence to request.** Obtain the vendor's DPA, subprocessor list, retention and deletion terms, data residency options, training and model-improvement settings, security assessment or audit report, SSO/MFA and role controls, audit export, incident notification terms, and business continuity commitments. Confirm whether enterprise controls differ from personal accounts. Define account, token, integration, and content offboarding.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

Reviewed research published in the past six calendar months as of 2026-12-05:

- [AI brands as bait: How threat actors are using the AI hype in social engineering](https://www.microsoft.com/en-us/security/blog/2026/06/08/ai-brands-as-bait-how-threat-actors-are-using-the-ai-hype-in-social-engineering/) — 2026-06-08 UTC. Microsoft notes Copilot branding used in AI-themed social engineering; the report does not claim the consumer Copilot service was compromised.
