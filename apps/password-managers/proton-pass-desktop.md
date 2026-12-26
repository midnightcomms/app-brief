---
title: Proton Pass Desktop
slug: proton-pass-desktop
category: password-managers
summary: Proton's encrypted credential vault client for logins, passkeys, notes, aliases, and shared secrets.
vendor: Proton AG
website: https://proton.me/pass
updated: '2026-12-26'
updated_utc: '2026-12-26T21:28:09Z'
chart_aliases:
- source_type: linux
  source_id: me.proton.Pass
  name: Proton Pass
  identity_source: https://flathub.org/apps/me.proton.Pass
  corroboration_source: https://github.com/flathub/me.proton.Pass/blob/master/me.proton.Pass.yml
  scope_note: The exact Flathub manifest builds Proton Pass Desktop and installs a launcher that executes the packaged Electron image. Flathub marks this app ID ownership unverified; confirm the remote and installed revision.
supported_os:
- name: Linux
  scope: Reviewed community Flathub package me.proton.Pass; the Linux process and path selectors apply to that Flatpak build only.
  source: https://flathub.org/apps/me.proton.Pass
  source_party: third-party
- name: Windows
  scope: Proton supplies a separate Windows desktop build; its executable and installer layout are outside this Linux Flatpak review.
  source: https://proton.me/pass/download
  source_party: first-party
- name: macOS
  scope: Proton supplies a separate Mac desktop build; no Mac bundle path or process selector was reviewed for this card.
  source: https://proton.me/pass/download
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: Proton Pass
      role: Electron executable installed by the exact Flathub manifest; require the in-sandbox image path and Flatpak ID.
      command_line_marker: /app/proton-pass/
      require_marker: true
      source: https://github.com/flathub/me.proton.Pass/blob/master/me.proton.Pass.yml
      source_party: third-party
    paths:
    - value: /app/proton-pass/Proton Pass
      role: Full in-sandbox Electron image executed by the Flatpak's start-proton-pass launcher.
      source: https://github.com/flathub/me.proton.Pass/blob/master/me.proton.Pass.yml
      source_party: third-party
      detect: false
    - value: /app/bin/start-proton-pass
      role: Flatpak launch script, which replaces itself with the Electron image; context only.
      source: https://github.com/flathub/me.proton.Pass/blob/master/me.proton.Pass.yml
      source_party: third-party
      detect: false
recent_research:
- title: 'CVE-2026-126605: Proton Pass for iOS Face ID app-lock bypass'
  url: https://nvd.nist.gov/vuln/detail/CVE-2026-126605
  published_utc: '2026-11-24'
  source_party: third-party
  scope_note: NVD names the iOS app before 1.21.1 and physical access to an already unlocked device; it does not identify this Linux Flatpak as affected.
---

# Proton Pass Desktop

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Proton+Pass+Desktop). The reviewed NVD search returned no exact current CPE for Proton Pass Desktop scoped to this linux package. Similar names, other editions, hardware, and bundled dependencies are excluded.

## Application brief

[Proton Pass](https://proton.me/pass) stores and synchronizes encrypted logins, passkeys, notes, payment details, and hide-my-email aliases. The [desktop app guide](https://proton.me/support/how-to-use-proton-pass-desktop-app) covers vault items, 2FA, sharing, monitoring, and offline access for eligible accounts. The ranked Linux identity is specifically [Flathub package `me.proton.Pass`](https://flathub.org/apps/me.proton.Pass). Proton offers direct desktop builds and browser extensions as separate distributions; their presence cannot be inferred from this Flatpak alone.

## Operating system support

Proton documents desktop builds for **Windows, macOS, and Linux** on its [download page](https://proton.me/pass/download) and in its [desktop guide](https://proton.me/support/how-to-use-proton-pass-desktop-app). This card's endpoint indicators cover the Linux Flatpak. The Windows executable and macOS application bundle remain research gaps; they are not assigned the Flatpak paths.

## Endpoint footprint

The [Flathub manifest](https://github.com/flathub/me.proton.Pass/blob/master/me.proton.Pass.yml) pins app ID `me.proton.Pass`, declares launch command `start-proton-pass`, copies the Electron bundle to `/app/proton-pass`, and installs `/app/bin/start-proton-pass`. Its embedded launcher executes `/app/proton-pass/Proton Pass`, which is the full image used by the guarded Linux hunt. Check the installed Flatpak ID, remote, commit, image path, and hash when triaging a hit; the in-sandbox `/app` path may be represented by a versioned OSTree host path in EDR telemetry. The [Flathub listing](https://flathub.org/apps/me.proton.Pass) explicitly says app-ID ownership is unverified, so a display name alone is not a publisher attestation.

The vendor's macOS desktop build is a separate installer. Its current app-bundle executable and path remain a research gap for this Linux Flatpak review.

## Network telemetry

The client exchanges account and vault state with Proton services, while eligible paid users can access vault content offline according to the [desktop guide](https://proton.me/support/how-to-use-proton-pass-desktop-app). Shared Proton account, browser-extension, and web-app traffic is not an exclusive Linux installation signal. No fixed Flatpak-only domain or IP was verified; correlate process-owned connections with the package ID, account activity, local vault access, and approved egress. A browser visit to `proton.me` is insufficient evidence of desktop presence.

## Signing certificates

No leaf executable signing certificate subject, serial, issuer, or fingerprint was sampled for this Linux Flatpak. Proton is the product publisher, but [Flathub marks this package's app-ID ownership unverified](https://flathub.org/apps/me.proton.Pass). Verify the Flatpak remote signature and installed commit separately from any executable signing assertion.

## Company and iconography

[Proton's company page](https://proton.me/about) dates the organization to **2014 in Switzerland** and identifies **Proton AG** as the Swiss operating company. Its [official Pass page](https://proton.me/pass) supplies current product branding; the [Flathub listing](https://flathub.org/apps/me.proton.Pass) shows the Linux package icon. The icon, organization name, and unverified Flathub publisher display are visual and business context, not binary identity controls.

## Analyst notes

A presence hit suggests a local vault client, not that a user has signed in or any secret was accessed. Similar Proton Pass browser-extension, web, and direct-download processes can coexist. Review Flatpak metadata, account ownership, executable signature or package integrity, version, and observed network activity before attributing a host. The iOS Face ID CVE does not apply to this Linux image based on the reviewed record.

## TPRM intake considerations

**Potential risk.** A vault may contain administrator credentials, API keys, passkeys, recovery codes, payment information, and shared business secrets. Synchronization, sharing links, emergency access, device unlock, and account recovery affect who can retrieve them. The [business feature page](https://proton.me/business/pass/features) describes organizational sharing and activity controls, but their availability depends on plan and tenant configuration.

**Questions and evidence to request.** Identify the tenant and business owner, SSO/MFA and recovery design, vault-sharing policy, privileged-secret rules, audit-log availability, offline-device handling, key rotation, data residency and subprocessors, breach notification, patch ownership for the community Flatpak, signed package verification, export and offboarding, and whether the organization will allow this unverified Flathub channel or require a direct vendor build.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-26 through 2026-12-26 UTC; checked 2026-12-26T21:28:01Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [CVE-2026-126605: Proton Pass for iOS Face ID app-lock bypass](https://nvd.nist.gov/vuln/detail/CVE-2026-126605) — NVD, 24 November 2026. Physical access to an already unlocked iOS device is required; no Linux Flatpak impact is asserted.

## Sources

- [Proton Pass product](https://proton.me/pass) and [desktop guide](https://proton.me/support/how-to-use-proton-pass-desktop-app) (First party; features and supported desktop OS; GET reviewed 2026-12-26 UTC)
- [Proton downloads](https://proton.me/pass/download) (First party; Windows, Mac, and Linux distribution; GET reviewed 2026-12-26 UTC)
- [Flathub package listing](https://flathub.org/apps/me.proton.Pass) (Third party; exact Linux app ID, desktop classification, icon, unverified ownership; GET reviewed 2026-12-26 UTC)
- [Flathub package manifest](https://github.com/flathub/me.proton.Pass/blob/master/me.proton.Pass.yml) (Third party; exact ID, launcher, install and executable paths; GET reviewed 2026-12-26 UTC)
- [Proton company history](https://proton.me/about) and [business controls](https://proton.me/business/pass/features) (First party; company and TPRM context; GET reviewed 2026-12-26 UTC)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Proton+Pass) and [iOS CVE](https://nvd.nist.gov/vuln/detail/CVE-2026-126605) (Third party; product-scope exclusion; GET reviewed 2026-12-26 UTC)
