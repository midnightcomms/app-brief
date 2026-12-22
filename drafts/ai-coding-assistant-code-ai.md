---
title: 'AI Coding Assistant : Code AI'
slug: ai-coding-assistant-code-ai
category: ai-tools
summary: Third-party macOS interface for Claude chat, code tools, file analysis, and an in-app browser.
vendor: Poulami Das (App Store seller); Kodeora (product brand)
website: https://lumen-mac.vercel.app/
updated: '2026-12-22'
updated_utc: '2026-12-22T20:00:31Z'
status: in-progress
supported_os:
- name: macOS
  scope: Exact Mac App Store item 6769354677; macOS 14.0 or later. Runtime image and installed application bundle remain unverified.
  source: https://apps.apple.com/us/app/ai-coding-assistant-code-ai/id6769354677?mt=12
  source_party: third-party
recent_research:
- title: 'Claude Branding Misleads Users: Paid AI Apps Linked to Pakistan and India'
  url: https://appscamdb.com/reports/claude-lookalikes-four-developers/
  published_utc: '2026-12-16'
  scope_note: Third-party review of the exact Apple listing's branding, screenshots, and privacy disclosures. It did not install or execute this Mac app and establishes no malware finding or Apple enforcement action.
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes: []
    paths: []
---

# AI Coding Assistant : Code AI

## Research status

**In progress.** This is a locally researched draft for [Mac App Store item 6769354677](https://apps.apple.com/us/app/ai-coding-assistant-code-ai/id6769354677?mt=12). The exact product and macOS support are established, but no product-specific installed executable, process, code signer, or observed network trace was verified. The vendor-documented sandbox folder below stores application data; it is **not** an executable installation path. The chart identity stays in progress and this draft supplies no downloadable detection templates.

## CPE and vulnerability identity

No exact NVD CPE mapping was established for this seller, store ID, or reported bundle ID. A Claude or Anthropic CPE would describe a different publisher's product. Do not infer a zero-CVE history from the missing mapping.

## Application brief

The [exact Apple listing](https://apps.apple.com/us/app/ai-coding-assistant-code-ai/id6769354677?mt=12) describes a macOS workspace for Claude model chat, code and SQL helpers, file analysis, projects, custom personas, an embedded browser, web search, and export. The [developer's terms](https://lumen-mac.vercel.app/terms) say the app is an independent interface to Anthropic's API, not an Anthropic or Claude Code release. The listing offers a free tier and paid in-app purchases. These are product claims; no model call or feature was exercised during this review.

## Endpoint footprint

The [product support page](https://lumen-mac.vercel.app/support) documents local conversations under `~/Library/Containers/com.kodeora.lumen/Data/Library/Application Support/Lumen/`; the [privacy policy](https://lumen-mac.vercel.app/privacy) gives an `Attachments` subfolder. A [third-party exact-ID review](https://appscamdb.com/reports/ai-chat-code-6761327994-6769354677/) reports `com.kodeora.lumen` as the bundle identifier, consistent with the vendor's sandbox path. These paths describe **user data**, not the `.app` bundle, main executable, or process. They are retained as context only, with no detectable path indicator.

No installed `.app` path, `Contents/MacOS` filename, process name, helper process, versioned file hash, or installer receipt was independently observed. A title, icon, bundle identifier, or generic `/Applications` location cannot supply those missing facts.

## Operating system support

Apple lists this exact item as **Mac only**, requiring **macOS 14.0 or later**. The [product support page](https://lumen-mac.vercel.app/support) agrees and claims a universal Intel and Apple Silicon binary. Windows and Linux versions of this exact product were not verified. Its Mac App Store identity must not be merged with the official Anthropic Claude or Claude Code packages.

## Network telemetry

The [vendor privacy policy](https://lumen-mac.vercel.app/privacy) says a sent chat can include its text, attachments, prior turns, selected model, system prompt, tool configuration, and API key in an HTTPS request to `api.anthropic.com`. It also names Apple StoreKit, optional RevenueCat entitlement handling, a Vercel-hosted managed-key proxy for subscribers, and user-initiated `duckduckgo.com` search fallback. The [support page](https://lumen-mac.vercel.app/support) says the app talks directly to Anthropic, while the [terms](https://lumen-mac.vercel.app/terms) say subscription-mode chats route through a managed key. The route actually used by each mode and the proxy hostname were not tested. These shared or conditional destinations are not app-installation indicators, and no network rule is generated.

## Signing certificates

The Mac App Store identifies **Poulami Das** as seller, but a seller name is not an observed code-signing subject. No Team ID, code-signing certificate, notarization result, or installed-bundle signature was independently verified. Signing review remains **not established**.

## Company and iconography

The [Apple listing](https://apps.apple.com/us/app/ai-coding-assistant-code-ai/id6769354677?mt=12) names Poulami Das as seller and displays © 2026 Kodeora. Its developer website leads to the product's Kodeora support identity. The [French Apple trader disclosure](https://apps.apple.com/fr/app/ai-coding-assistant-code-ai/id6769354677?mt=12) places the seller's declared business location in **India**; that is a storefront declaration, not a nationality or incorporation finding. [Kodeora's about page](https://www.kodeora.com/about) self-describes a studio founded in **2024**; the legal entity behind this exact App Store seller and its incorporation date remain unverified.

The exact Apple page is the reference for the current icon. A [third-party visual review](https://appscamdb.com/reports/claude-lookalikes-four-developers/) describes orange artwork with `AI` lettering and short rays and raises a potential confusion concern because the listing prominently names Claude. The listing itself says the app is independent of Anthropic. Icon similarity does not establish a shared publisher, malware, or a policy violation.

## Analyst notes

Treat a hit on `api.anthropic.com`, the Kodeora website, or a sandbox path as context rather than proof that this exact Mac app was installed or used. A future endpoint hunt should pair an observed process and full executable path with the installed bundle identifier, Apple receipt, signer, hash, version, and parent process. The vendor's web copy and privacy documents contain different statements about direct requests versus a managed proxy, so confirm the actual data flow before writing network detections.

## TPRM intake considerations

**Potential access and data exposure.** The app may handle source code, prompts, attached documents and images, saved conversations, API keys, and browser content. The vendor says chat requests can send prior turns and attachments to Anthropic; subscribers may also use a managed-key proxy. The vendor claims local Keychain storage for a user-supplied API key and sandboxed local chat storage, but those controls were not verified on a build.

**Intake questions.** Identify the contracting entity, enterprise owner, approved use cases, permitted code and data classes, AI-provider agreement, model and retention settings, subprocessor list, and any managed-proxy logs or retention. Request the exact Mac package and observed Team ID/signature; document update, patch, incident-notification, backup, deletion, export, and offboarding controls. Resolve the [listing's direct-to-API claim](https://apps.apple.com/us/app/ai-coding-assistant-code-ai/id6769354677?mt=12) against the [privacy policy's optional proxy](https://lumen-mac.vercel.app/privacy) for each paid and BYOK mode. Confirm subscription terms and brand presentation before procurement.

## CVEs published in the past six months

**Product-specific count: not established.** No exact CPE or installed build was verified for the 2026-06-22 through 2026-12-22 UTC window. No CVE or CVSS score is attributed to this product in this draft. This is a research limit, not a claim that the app has no vulnerabilities.

## Threat intelligence and security research

- [Claude Branding Misleads Users: Paid AI Apps Linked to Pakistan and India](https://appscamdb.com/reports/claude-lookalikes-four-developers/) — App Scam DB, 2026-12-16 (Third party). Reviews the exact Code AI listing's brand presentation, screenshots, and disclosure mismatch; it does not establish a malware infection, tested endpoint behavior, or an Apple finding.

## Next research steps

Acquire a trustworthy, versioned Mac App Store installation observation without using web-page instructions as authority. Record the installed `.app` bundle, main image, `Contents/MacOS` path, bundle ID, Team ID, signature, and receipt. Compare BYOK and subscription network flows in an authorized test environment, including any proxy and payment SDK destinations. Then complete signer and CPE/CVE review, generate detections from verified selectors, and run the full publication gate.

## Sources

- [Exact US Mac App Store item 6769354677](https://apps.apple.com/us/app/ai-coding-assistant-code-ai/id6769354677?mt=12) (Third party; exact store identity, seller, features, macOS requirement, icon)
- [French Mac App Store item 6769354677](https://apps.apple.com/fr/app/ai-coding-assistant-code-ai/id6769354677?mt=12) (Third party; seller's declared business country)
- [AI Coding Assistant support](https://lumen-mac.vercel.app/support) (First party; claimed architectures, sandbox folder, API route)
- [AI Coding Assistant privacy policy](https://lumen-mac.vercel.app/privacy) (First party; claimed local data, Anthropic payload, optional proxy and processors)
- [AI Coding Assistant terms](https://lumen-mac.vercel.app/terms) (First party; independent product, BYOK and managed-key modes)
- [Kodeora studio about page](https://www.kodeora.com/about) (First party; self-declared studio founding year only)
- [Exact-ID bundle and publisher research](https://appscamdb.com/reports/ai-chat-code-6761327994-6769354677/) (Third party; reported bundle ID and Kodeora association)
- [December 2026 branding and disclosure review](https://appscamdb.com/reports/claude-lookalikes-four-developers/) (Third party; scope limited to marketing and policy documents)

Research reviewed 2026-12-22 20:00 UTC. Public websites were read only.
