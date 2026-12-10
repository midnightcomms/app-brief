---
title: FirstOrder Authenticator App
slug: firstorder-authenticator
category: security
summary: FirstOrder's desktop TOTP and credential vault with optional cloud sync, browser autofill, and an MCP interface for AI clients.
vendor: FirstOrder.AI
website: https://authenticator.firstorder.ai/
updated: '2026-12-10'
updated_utc: '2026-12-10T14:11:34Z'
supported_os:
- name: Windows
  scope: Microsoft Store item 9N6GL0BVKPHN; observed WindowsApps family and image have not been tied to this exact Store ID by a package manifest.
  source: https://apps.microsoft.com/detail/9n6gl0bvkphn
  source_party: third-party
- name: macOS
  scope: Publisher advertises a separate Mac desktop edition; no Mac bundle or process identity was reviewed.
  source: https://authenticator.firstorder.ai/
  source_party: first-party
- name: Linux
  scope: Publisher advertises a Linux edition; no Linux package or executable identity was reviewed.
  source: https://authenticator.firstorder.ai/
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: Authenticator.exe
    role: WindowsApps image attributed to FirstOrder.AI; guard with the product-specific package prefix because unrelated authenticators share this basename
    source: https://www.file.net/process/authenticator.exe.html
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\FirstOrder.AI.AuthenticatorApp_
    role: Version-independent prefix of the FirstOrder.AI WindowsApps family observed by a third-party process inventory
    source: https://www.file.net/process/authenticator.exe.html
    source_party: third-party
  domains:
  - value: authenticator.firstorder.ai
    role: Publisher product site; browser visits and documentation traffic do not establish a desktop installation
    detect: false
    source: https://authenticator.firstorder.ai/
    source_party: first-party
  certificates: []
recent_research: []
---

# FirstOrder Authenticator App

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=FirstOrder%20Authenticator). No exact CPE was verified for FirstOrder Authenticator Windows Store item 9N6GL0BVKPHN.

## Application brief

[FirstOrder's product page](https://authenticator.firstorder.ai/) describes a vault for time-based one-time password (TOTP) codes, passwords, and passkeys. It advertises local code generation, encrypted backup to a user's cloud account, browser extensions, and optional integration with an AI client. The [publisher's MCP repository](https://github.com/firstorderai/authenticator_mcp) states that the MCP server can provide authorized AI clients with OTP codes and passwords. The ranked [Windows Store item](https://apps.microsoft.com/detail/9n6gl0bvkphn) is published as **Authenticator App · 2FA by FirstOrder**. This is a separate product from Microsoft Authenticator, Google Authenticator, and other software named `Authenticator.exe`.

## Operating system support

The exact ranked item targets **Windows desktop**. [FirstOrder advertises](https://authenticator.firstorder.ai/) Windows, macOS, and Linux desktop clients, plus mobile and browser editions. That marketing claim does not identify the Mac or Linux package, and the Windows Store identity does not transfer across those platforms.

## Endpoint footprint

An [independent executable inventory](https://www.file.net/process/authenticator.exe.html) places `Authenticator.exe` under `C:\Program Files\WindowsApps\FirstOrder.AI.AuthenticatorApp_3.0.5.0_x64__8vmr2j06510pw\`. This is a product-specific WindowsApps observation, so generated hunts pair the basename with the package prefix. The [publisher's MCP repository](https://github.com/firstorderai/authenticator_mcp) links Store item 9N6GL0BVKPHN but also offers a separate Windows installer. The observed WindowsApps family has not been independently tied to the exact Store ID by a package manifest; keep that chart identity in progress until the mapping is verified. Generic `Authenticator.exe` matches several unrelated products.

The publisher advertises macOS and Linux editions, but no product-specific Mac bundle executable or Linux package path was verified. Those platforms are recorded as research gaps and do not generate endpoint detections.

## Network telemetry

The publisher describes offline TOTP generation and optional sync through iCloud, Google Drive, or OneDrive on its [product page](https://authenticator.firstorder.ai/). Its [product-specific privacy policy](https://authenticator.firstorder.ai/privacy-policy-authenticator) describes Google Drive synchronization and mentions Firebase, advertising, and analytics services across its apps. This does not establish which services the Windows Store build uses at runtime. `authenticator.firstorder.ai` is the product website, so it is context only, not a presence indicator. Validate destinations and data types on a managed reference installation.

## Signing certificates

The Store display name **FirstOrder.AI** and the [process inventory](https://www.file.net/process/authenticator.exe.html) attribution do not establish the Authenticode subject, package certificate, issuer, or fingerprint of an installed Windows image. No signer-based detection is offered. Verify the Store package family, manifest publisher, and image signature on a reference endpoint.

## Company and iconography

FirstOrder's [privacy policy](https://authenticator.firstorder.ai/privacy-policy-authenticator) names **Shanghai FirstOrder Technology Co., Ltd.**, which supports **China** as the stated company location. A company founding year was **not established**; the copyright year and domain registration are not founding dates. The [company page](https://www.firstorder.ai/) shows an Authenticator app icon and lists authentication, printing, and streaming products. The icon and similar MFA branding are visual context only.

## Analyst notes

This is a sensitive credential store, not evidence of unauthorized behavior by itself. Distinguish its Store package from the publisher's separate installer and from other authenticator apps. If an AI or CLI integration is enabled, identify which client has a token, what secrets it can request, how access is logged, and whether its token can be revoked. The publisher's claims of end-to-end encryption and zero knowledge should be verified in the deployed edition and contract, not inferred from a web description. A [December 2025 sandbox report](https://any.run/report/9cf793591148fb9870955036e1d944d73ca3fdc5bcf6c8f6c05b8b5ed0ae1f1b/77869f10-9d73-4b9a-aa30-8a24e5545e7a) labeled a direct-installer run malicious, but that run is outside the six-month research window and does not establish that the current Store package is malicious. It warrants independent file-hash, signature, and behavior review before a trust decision.

## TPRM intake considerations

**Potential risk.** TOTP seeds, passwords, recovery codes, and passkeys may grant access to many enterprise accounts. Cloud backup, autofill extensions, and the optional [MCP interface](https://github.com/firstorderai/authenticator_mcp) widen the number of components that can read or move credentials. The privacy policy's broad references to sync and analytics require product- and platform-specific clarification.

**Questions and evidence to request.** Confirm the contracting and data-processing entity, hosting regions, exact cryptographic design and key custody, independent security review, supported recovery and revocation, backup retention, breach notification, browser-extension permissions, MCP token scope and logging, whether AI clients can retrieve passwords and OTPs, and Store package signing and update provenance. Request a data-flow diagram for the Windows build and an inventory of subprocesses, folders, and network destinations.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T13:35:49Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific security or malware research story published in the reviewed six-month window was verified. A generic malware report for an `Authenticator.exe` basename would not establish that the exact Store package was affected.

## Sources

- [Windows Store item 9N6GL0BVKPHN](https://apps.microsoft.com/detail/9n6gl0bvkphn) (Third party; exact ranked item)
- [FirstOrder product and iconography](https://authenticator.firstorder.ai/) (First party; features and platform claims)
- [FirstOrder MCP repository](https://github.com/firstorderai/authenticator_mcp) (First party; AI-client credential access and Windows installer distinction)
- [Product-specific privacy policy](https://authenticator.firstorder.ai/privacy-policy-authenticator) (First party; entity and data claims)
- [FirstOrder company page](https://www.firstorder.ai/) (First party; brand and product portfolio)
- [FirstOrder WindowsApps process and package family](https://www.file.net/process/authenticator.exe.html) (Third party; guarded endpoint lead)
- [Historical direct-installer sandbox analysis](https://any.run/report/9cf793591148fb9870955036e1d944d73ca3fdc5bcf6c8f6c05b8b5ed0ae1f1b/77869f10-9d73-4b9a-aa30-8a24e5545e7a) (Third party; unconfirmed security lead outside the six-month window)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=FirstOrder%20Authenticator) (Third party; CPE review)
