---
title: ChatGPT
slug: chatgpt
category: ai-tools
presence_mode: web
summary: a general-purpose AI assistant for chat, analysis, writing, coding, and multimodal tasks.
vendor: OpenAI
website: https://chatgpt.com/
first_party_domains: [openai.com]
updated: '2026-12-05'
updated_utc: '2026-12-05T23:06:58Z'
supported_os:
- name: Browser-based access
  scope: Web service; access depends on a supported browser and device. This profile does not assert a native client on any operating system.
  source: https://chatgpt.com/
- name: Windows
  scope: Separate ChatGPT desktop app; web detection on this page does not identify its installation.
  source: https://help.openai.com/en/articles/20001276-moving-to-the-new-chatgpt-desktop-app
- name: macOS
  scope: Separate ChatGPT desktop app; web detection on this page does not identify its installation.
  source: https://help.openai.com/en/articles/9275200-downloading-the-chatgpt-macos-app
indicators:
  binaries: []
  paths: []
  domains:
  - value: chatgpt.com
    role: Official web entry point; presence lead, not a complete backend allowlist
    source: https://chatgpt.com/
  certificates: []
recent_research:
- title: 'ChatGPT Lockdown Mode Bypass: Phishing, Malware Delivery, and Silent Data
    Exfiltration'
  url: https://research.checkpoint.com/2026/chatgpt-lockdown-mode-bypass-phishing-malware-delivery-and-silent-data-exfiltration/
  published_utc: '2026-11-05'
  scope_note: Check Point reports a since-fixed ChatGPT sandbox bypass.
- title: 'AI brands as bait: How threat actors are using the AI hype in social engineering'
  url: https://www.microsoft.com/en-us/security/blog/2026/06/08/ai-brands-as-bait-how-threat-actors-are-using-the-ai-hype-in-social-engineering/
  published_utc: '2026-06-08'
  scope_note: Microsoft documented ChatGPT-branded phishing and fraud lures; this is impersonation and does not indicate compromise
    of ChatGPT.
---

# ChatGPT

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ChatGPT). NVD results refer to third-party ChatGPT plugins and wrappers, not OpenAI’s ChatGPT web service.

## Application brief

**ChatGPT** is a general-purpose AI assistant for chat, analysis, writing, coding, and multimodal tasks. The reviewed [product site](https://chatgpt.com/) is the source for its current product positioning. This profile covers browser access to the service; native clients and API integrations need separate evidence before they can be attributed at the endpoint.

## Endpoint footprint

Web access can appear as a browser process, browser history entry, proxy request, or network event. A shared browser executable cannot establish ChatGPT installation. No service-specific Windows process or folder is asserted here. The generated web-presence KQL and DNS Sigma rule therefore use the official entry host, `chatgpt.com`, rather than a browser filename.

OpenAI documents separate ChatGPT desktop apps for Windows and macOS; their installations and signing require package-specific evidence.

## Network telemetry

`chatgpt.com` is the documented web entry point from the [official product site](https://chatgpt.com/). The generated KQL matches this exact hostname in `DeviceNetworkEvents` and returns the initiating process and remote endpoint; the DNS rule matches the queried host. Backend APIs, CDNs, identity providers, and regional endpoints are not enumerated by this indicator. Correlate with proxy logs, browser history, account sign-in records, and tenant or workspace controls before attributing a user or data transfer.

## Signing certificates

No native executable is attributed in this web-access profile, so there is no service-specific local signing certificate to list. Validate the browser's own signature only when investigating the browser installation; it does not identify use of ChatGPT.

## Company and iconography

The service is presented under the **OpenAI** brand. The [official product site](https://chatgpt.com/) is the current reference for product naming, logo, and visual identity. Confirm the contracting legal entity, service operator, subprocessors, and any reseller before procurement; no logo asset is redistributed here.

## Analyst notes

This product appears in [a16z's October 2026 top-50 generative AI web products](https://a16z.com/100-gen-ai-apps-7/), which ranks web traffic, not endpoint installations. DNS or URL presence is an inventory lead and may reflect an ordinary browser visit, preview, shared link, or embedded content. Verify session ownership and authenticated use before making an approval or enforcement decision.

## TPRM intake considerations

**Potential risk.** Uploads and connected data sources can expose regulated or proprietary information if tenant controls are misconfigured. Assess actual tenant settings, workflow design, and contractual terms before rating the vendor.

**Data and access to scope.** Prompts, uploaded files, connectors, conversation history, generated outputs, and workspace roles need review. Identify prompts, uploads, generated outputs, connected repositories or applications, account identifiers, and administrator actions that the organization permits.

**Evidence to request.** Obtain the vendor's DPA, subprocessor list, retention and deletion terms, data residency options, training and model-improvement settings, security assessment or audit report, SSO/MFA and role controls, audit export, incident notification terms, and business continuity commitments. Confirm whether enterprise controls differ from personal accounts. Define account, token, integration, and content offboarding.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

Reviewed research published in the past six calendar months as of 2026-12-05:

- [ChatGPT Lockdown Mode Bypass: Phishing, Malware Delivery, and Silent Data Exfiltration](https://research.checkpoint.com/2026/chatgpt-lockdown-mode-bypass-phishing-malware-delivery-and-silent-data-exfiltration/) — 2026-11-05 UTC. Check Point reports a since-fixed ChatGPT sandbox bypass.
- [AI brands as bait: How threat actors are using the AI hype in social engineering](https://www.microsoft.com/en-us/security/blog/2026/06/08/ai-brands-as-bait-how-threat-actors-are-using-the-ai-hype-in-social-engineering/) — 2026-06-08 UTC. Microsoft documented ChatGPT-branded phishing and fraud lures; this is impersonation and does not indicate compromise of ChatGPT.
