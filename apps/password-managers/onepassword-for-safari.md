---
title: 1Password for Safari
slug: onepassword-for-safari
category: password-managers
summary: Safari browser extension companion app for 1Password vault access and autofill.
vendor: 1Password
website: https://1password.com/
updated: '2026-12-07'
updated_utc: '2026-12-07T03:44:53Z'
supported_os:
- name: macOS
  scope: Mac App Store item 1569813296 and bundle com.1password.safari; other distributions require separate evidence.
  source: https://apps.apple.com/us/app/1password-for-safari/id1569813296
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: 1Password for Safari
      role: Observed Mac product process or contained extension
      source: https://forum.c-command.com/uploads/short-url/cz4ifLNcj3j0nxnXS7lcKVxxpJz.pdf#page=59
      source_party: third-party
    paths:
    - value: /Applications/1Password for Safari.app/Contents/MacOS/1Password for Safari
      role: Observed executable within exact Mac app bundle
      source: https://forum.c-command.com/uploads/short-url/cz4ifLNcj3j0nxnXS7lcKVxxpJz.pdf#page=59
      source_party: third-party
recent_research: []
---

# 1Password for Safari

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=1Password+for+Safari). No exact CPE was verified for this Mac App Store product; broader brand or platform records require affected-build matching.

## Application brief

1Password for Safari supplies vault retrieval, password generation, and autofill in Safari through a companion app and browser extension. App Store ID 1569813296 maps to com.1password.safari. It is distinct from the full 1Password desktop app, even where both integrate. [Mac App Store item](https://apps.apple.com/us/app/1password-for-safari/id1569813296) (third-party distribution metadata).

## Endpoint footprint

A Mac diagnostic ties process 1Password for Safari, its full executable path, bundle com.1password.safari, Team ID 2BUA8C4S2C, and App Item ID 1569813296. It also reports a SafariExtension executable within that bundle. The sampled version is historical; verify the current signature and extension state. [Endpoint source](https://forum.c-command.com/uploads/short-url/cz4ifLNcj3j0nxnXS7lcKVxxpJz.pdf#page=59) (third-party observation). Presence hunting should pair process 1Password for Safari with /Applications/1Password for Safari.app/Contents/MacOS/1Password for Safari, then validate bundle com.1password.safari, Store receipt, version, and signer.

## Operating system support

The verified app identity is macOS item [1569813296](https://apps.apple.com/us/app/1password-for-safari/id1569813296). This card does not infer a Windows or Linux binary from the same brand or service.

## Network telemetry

Vault sync and sign-in depend on account configuration; an extension process is not proof of vault unlock. No extension-only destination set was verified. Correlate Safari enablement, tenant, and authentication events.

## Signing certificates

The diagnostic reports Team ID 2BUA8C4S2C for the exact App Store item. It is a signer-team observation, not a current certificate fingerprint or chain; verify the installed bundle.

## Company and iconography

1Password says it was established in 2005 and is based in Toronto, Canada. The Store seller is AgileBits Inc.; confirm the enterprise contracting entity. Its keyhole icon is shown by Store and vendor assets. [Company source](https://1password.com/files/modern-slavery-transparency-statement.pdf) (first party).

## Analyst notes

Installation, process launch, account sign-in, and product use are separate observations. Preserve exact App Store item and bundle identifiers when reconciling asset inventory; a historic crash or sample path must be checked against the current endpoint.

## TPRM intake considerations

**Potential risk.** Browser credential access is highly sensitive. Extension permissions, vault sharing, recovery, phishing resistance, and session lock policy need review.

**Questions and evidence to request.** Require SSO and MFA configuration, vault ownership, sharing and recovery controls, audit export, data region, retention, incident notification, and updates.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T03:44:53Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month article was verified as specifically assessing this exact App Store build. User diagnostics and broad vendor advisories are not attributed as product incidents without matching version and component evidence.

## Sources

- [Mac App Store product](https://apps.apple.com/us/app/1password-for-safari/id1569813296) (Third party)
- [Apple lookup metadata](https://itunes.apple.com/lookup?id=1569813296&country=us) (Third party)
- [Endpoint executable evidence](https://forum.c-command.com/uploads/short-url/cz4ifLNcj3j0nxnXS7lcKVxxpJz.pdf#page=59) (Third party)
- [Company information](https://1password.com/files/modern-slavery-transparency-statement.pdf) (First party)
- [NVD CPE lookup](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=1Password+for+Safari) (Third party)
