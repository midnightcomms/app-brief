---
title: Cursor
slug: cursor
category: ai-tools
presence_mode: web
summary: an AI-assisted code editor and development environment.
vendor: Cursor
website: https://cursor.com/
updated: '2026-12-05'
updated_utc: '2026-12-05T23:06:58Z'
supported_os:
- name: Browser-based access
  scope: Web service; access depends on a supported browser and device. This profile does not assert a native client on any operating system.
  source: https://cursor.com/
- name: Windows
  scope: Separate desktop editor; this profile detects web access only.
  source: https://cursor.com/download
- name: macOS
  scope: Separate desktop editor; this profile detects web access only.
  source: https://cursor.com/download
- name: Linux
  scope: Separate desktop editor; this profile detects web access only.
  source: https://cursor.com/download
indicators:
  binaries: []
  paths: []
  domains:
  - value: cursor.com
    role: Official web entry point; presence lead, not a complete backend allowlist
    source: https://cursor.com/
  certificates: []
recent_research:
- title: 'From Inference Vendor to IDE Backdoor: The Fireworks–Cursor Chain'
  url: https://labs.cloudsecurityalliance.org/research/csa-research-note-fireworks-cursor-extension-chain-20261116/
  published_utc: '2026-11-16'
  scope_note: Supply chain analysis of the Cursor marketplace incident.
- title: Trojanized Claude Code Extension on Cursor’s Marketplace
  url: https://labs.cloudsecurityalliance.org/research/csa-research-note-cursor-claude-code-extension-trojan-202611/
  published_utc: '2026-11-03'
  scope_note: Tampered extension builds were distributed through Cursor’s marketplace.
---

# Cursor

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Cursor). NVD lists the separate Cursor desktop IDE; this brief tracks browser access only, so desktop vulnerabilities are outside this page’s scope.

## Application brief

**Cursor** is an AI-assisted code editor and development environment. The reviewed [product site](https://cursor.com/) is the source for its current product positioning. This profile covers browser access to the service; native clients and API integrations need separate evidence before they can be attributed at the endpoint.

## Endpoint footprint

Web access can appear as a browser process, browser history entry, proxy request, or network event. A shared browser executable cannot establish Cursor installation. No service-specific Windows process or folder is asserted here. The generated web-presence KQL and DNS Sigma rule therefore use the official entry host, `cursor.com`, rather than a browser filename.

Cursor distributes a separate desktop editor for Windows, macOS, and Linux. Browser traffic to the product site does not identify a local editor installation or repository access.

## Network telemetry

`cursor.com` is the documented web entry point from the [official product site](https://cursor.com/). The generated KQL matches this exact hostname in `DeviceNetworkEvents` and returns the initiating process and remote endpoint; the DNS rule matches the queried host. Backend APIs, CDNs, identity providers, and regional endpoints are not enumerated by this indicator. Correlate with proxy logs, browser history, account sign-in records, and tenant or workspace controls before attributing a user or data transfer.

## Signing certificates

No native executable is attributed in this web-access profile, so there is no service-specific local signing certificate to list. Validate the browser's own signature only when investigating the browser installation; it does not identify use of Cursor.

## Company and iconography

The service is presented under the **Cursor** brand. The [official product site](https://cursor.com/) is the current reference for product naming, logo, and visual identity. Confirm the contracting legal entity, service operator, subprocessors, and any reseller before procurement; no logo asset is redistributed here.

## Analyst notes

This product appears in [a16z's October 2026 top-50 generative AI web products](https://a16z.com/100-gen-ai-apps-7/), which ranks web traffic, not endpoint installations. DNS or URL presence is an inventory lead and may reflect an ordinary browser visit, preview, shared link, or embedded content. Verify session ownership and authenticated use before making an approval or enforcement decision.

## TPRM intake considerations

**Potential risk.** Agentic edits and model context can expose source code or execute unreviewed changes with developer privileges. Assess actual tenant settings, workflow design, and contractual terms before rating the vendor.

**Data and access to scope.** Repository content, code prompts, terminal output, agent actions, extensions, and model routing need review. Identify prompts, uploads, generated outputs, connected repositories or applications, account identifiers, and administrator actions that the organization permits.

**Evidence to request.** Obtain the vendor's DPA, subprocessor list, retention and deletion terms, data residency options, training and model-improvement settings, security assessment or audit report, SSO/MFA and role controls, audit export, incident notification terms, and business continuity commitments. Confirm whether enterprise controls differ from personal accounts. Define account, token, integration, and content offboarding.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

Reviewed research published in the past six calendar months as of 2026-12-05:

- [From Inference Vendor to IDE Backdoor: The Fireworks–Cursor Chain](https://labs.cloudsecurityalliance.org/research/csa-research-note-fireworks-cursor-extension-chain-20261116/) — 2026-11-16 UTC. Supply chain analysis of the Cursor marketplace incident.
- [Trojanized Claude Code Extension on Cursor’s Marketplace](https://labs.cloudsecurityalliance.org/research/csa-research-note-cursor-claude-code-extension-trojan-202611/) — 2026-11-03 UTC. Tampered extension builds were distributed through Cursor’s marketplace.
