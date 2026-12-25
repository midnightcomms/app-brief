---
title: Authenticator
slug: gnome-authenticator
category: security
summary: Linux desktop app for generating time-based, counter-based, and Steam two-factor codes.
vendor: Bilal Elmoussaoui
website: https://gitlab.gnome.org/World/Authenticator
chart_aliases:
- source_type: linux
  source_id: com.belmoussaoui.Authenticator
  name: Authenticator
  identity_source: https://flathub.org/apps/com.belmoussaoui.Authenticator
  corroboration_source: https://apps.gnome.org/Authenticator/
  scope_note: This card covers the exact com.belmoussaoui.Authenticator Flathub app, not other apps named Authenticator.
updated: '2026-12-25'
updated_utc: '2026-12-25T16:43:13Z'
supported_os:
- name: Linux
  scope: Exact stable com.belmoussaoui.Authenticator Flathub Flatpak; distro and other package channels need separate endpoint verification.
  source: https://flathub.org/apps/com.belmoussaoui.Authenticator
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: authenticator
      role: Exact command in the reviewed Flathub manifest; generic basename requires package identity confirmation
      source: https://github.com/flathub/com.belmoussaoui.Authenticator/blob/master/com.belmoussaoui.Authenticator.json
      source_party: third-party
    paths:
    - value: /app/bin/authenticator
      role: Flathub launch image derived from manifest command and standard Flatpak application prefix; confirm installed ref and revision
      source: https://github.com/flathub/com.belmoussaoui.Authenticator/blob/master/com.belmoussaoui.Authenticator.json
      source_party: third-party
    - value: ~/.var/app/com.belmoussaoui.Authenticator/
      role: Flatpak per-user data root, not a process image path
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Authenticator

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=GNOME+Authenticator). The reviewed NVD keyword search for GNOME Authenticator returned no exact current application CPE. Similar names, distribution wrappers, and dependencies are excluded.

## Application brief

[Authenticator](https://apps.gnome.org/Authenticator/) is a desktop one-time-password generator for time-based, counter-based, and Steam authentication codes. It supports SHA-1, SHA-256, and SHA-512 code algorithms, camera or screenshot QR import, an application lock, and backup import/export for several authenticator formats. The exact chart package is [Flathub `com.belmoussaoui.Authenticator`](https://flathub.org/apps/com.belmoussaoui.Authenticator), whose app ID ownership Flathub verifies against the developer's domain. It stores sensitive account seeds and should be treated as a credential-bearing application even when ordinary code generation is offline.

## Operating system support

This card covers the **Linux** desktop Flatpak. The [GNOME app page](https://apps.gnome.org/Authenticator/) links the Flathub release. Other Linux packages may have different process paths or sandbox permissions. No native Windows or macOS release for this exact product was verified.

## Endpoint footprint

The [exact Flatpak manifest](https://github.com/flathub/com.belmoussaoui.Authenticator/blob/master/com.belmoussaoui.Authenticator.json) declares app ID `com.belmoussaoui.Authenticator`, command `authenticator`, GNOME runtime 50, and an upstream Meson source archive for version 4.6.2. Flatpak [sets the application build prefix to `/app`](https://docs.flatpak.org/en/latest/conventions.html); `/app/bin/authenticator` is the expected launch image for this packaged command. The `authenticator` basename alone is too broad for confident attribution, so pair it with the Flatpak ref, remote, and installed commit. The per-user `~/.var/app/com.belmoussaoui.Authenticator/` directory is useful for scope and data handling, but is not by itself evidence of a running process.

## Network telemetry

The manifest grants `--share=network`, but one-time-code generation does not require a vendor cloud connection. QR import, backup transfer, or user-selected links can create other activity; no stable product-exclusive domain was established. Attribute network events by the originating process and exact Flatpak ref rather than a hostname alone.

## Signing certificates

No product-specific executable signer subject, serial, or certificate fingerprint was verified for this Flatpak. The Flathub verified app ID is a package-ownership assertion, not a leaf code-signing certificate. Confirm the installed Flatpak remote and commit during endpoint review.

## Company and iconography

[Flathub](https://flathub.org/apps/com.belmoussaoui.Authenticator) credits **Bilal Elmoussaoui** and verifies app ID ownership using his domain; [Apps for GNOME](https://apps.gnome.org/Authenticator/) presents the product in the GNOME catalog. This is an individual-led open-source project, not evidence of an incorporated Authenticator vendor. A company founding year and country were not established for the individual project. The product pages show its two-factor-code icon and interface; icon matching is supporting context, not an endpoint indicator.

## Analyst notes

Prioritize the exact Flatpak ID and installed commit over process-name-only matches. On a device under investigation, establish who provisioned the OTP seeds, whether exports or screenshots occurred, and whether the app's keyring or secret-portal integration is healthy. A legitimate Authenticator process does not establish that the enrolled accounts or backup files are authorized.

## TPRM intake considerations

**Potential risk.** The app can hold OTP seeds that protect enterprise accounts. Its [manifest](https://github.com/flathub/com.belmoussaoui.Authenticator/blob/master/com.belmoussaoui.Authenticator.json) grants network access, talks to `org.freedesktop.secrets`, and permits GVfs access. Screenshot or camera QR import and backup export create data-transfer paths. A compromised desktop, weak backup handling, or seed loss can affect account recovery and access controls.

**Questions and evidence to request.** Record whether enterprise OTP secrets are allowed on user desktops, seed enrollment and offboarding controls, keyring and app-lock configuration, backup encryption and destination, approved Flathub remote and revision, network and QR-import policy, vulnerability/update owner, and recovery procedure when the user's device or local secret store is unavailable.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-25 through 2026-12-25 UTC; checked 2026-12-25T16:29:28Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No security or malware article published in the six months before this review was verified as specifically analyzing this Flathub product. Reports about other products named Authenticator must not be merged into this card.

## Sources

- [GNOME Authenticator product and features](https://apps.gnome.org/Authenticator/) (First party; product and Linux app scope; reviewed 2026-12-25 UTC)
- [Exact Flathub app and developer verification](https://flathub.org/apps/com.belmoussaoui.Authenticator) (Third party; app ID, developer, icon, release channel; reviewed 2026-12-25 UTC)
- [Exact Flathub manifest](https://github.com/flathub/com.belmoussaoui.Authenticator/blob/master/com.belmoussaoui.Authenticator.json) (Third party; command, source version, sandbox permissions; reviewed 2026-12-25 UTC)
- [Flatpak application prefix and per-app conventions](https://docs.flatpak.org/en/latest/conventions.html) (Third party; package path convention; reviewed 2026-12-25 UTC)
