---
title: Gradia
slug: gradia
category: graphics
summary: Linux screenshot annotation and image framing utility with optional OCR and sharing.
vendor: Alexander Vanhee
website: https://gradia.alexandervanhee.be/
updated: '2026-12-25'
updated_utc: '2026-12-25T16:30:17Z'
supported_os:
- name: Linux
  scope: Exact stable Flathub Flatpak be.alexandervanhee.gradia; source and distro builds may have other paths.
  source: https://flathub.org/apps/be.alexandervanhee.gradia
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: gradia
      role: Main executable and Flatpak launch command
      source: https://github.com/flathub/be.alexandervanhee.gradia/blob/master/be.alexandervanhee.gradia.json
      source_party: third-party
    paths:
    - value: /app/bin/gradia
      role: Flatpak executable path derived from the Flathub manifest's pinned source commit, upstream Meson install rule, and Flatpak/Meson default prefix and bindir; verify installed ref
      source: https://raw.githubusercontent.com/AlexanderVanhee/Gradia/3ac3d8170233c835ea6b69f608a3d773c90950bb/gradia/meson.build
      source_party: first-party
    - value: ~/.var/app/be.alexandervanhee.gradia/
      role: Flatpak per-user data root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Gradia

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Gradia+screenshot). Exact searches for the Gradia screenshot and image annotation application returned zero NVD CPEs on 2026-12-10. Other Gradia-named products are not equivalent to the reviewed Flatpak.

## Application brief

Gradia prepares screenshots for sharing by adding arrows, text, censor regions, background gradients, padding, shadows, and framing. The [Flathub listing](https://flathub.org/apps/be.alexandervanhee.gradia) also describes OCR and an optional quick upload workflow. The [developer repository](https://github.com/AlexanderVanhee/Gradia) documents screenshot capture through the GNOME portal and shows the exact Flatpak ID `be.alexandervanhee.gradia`. This is an image editor and capture helper, not an RMM or screen-recording agent.

## Operating system support

The reviewed product is a Linux GNOME desktop application. The [Flatpak manifest](https://github.com/flathub/be.alexandervanhee.gradia/blob/master/be.alexandervanhee.gradia.json) builds for the GNOME runtime; its x86-64 and ARM64 packages are listed on Flathub. No first-party Windows or macOS desktop build was verified. GNOME Shell integrations are separate components and do not by themselves establish Gradia installation.

## Endpoint footprint

The exact [Flathub manifest](https://github.com/flathub/be.alexandervanhee.gradia/blob/master/be.alexandervanhee.gradia.json) declares `id: be.alexandervanhee.gradia`, `command: gradia`, and pins source commit `3ac3d8170233c835ea6b69f608a3d773c90950bb`. At that [same pinned commit, the upstream Meson rule](https://raw.githubusercontent.com/AlexanderVanhee/Gradia/3ac3d8170233c835ea6b69f608a3d773c90950bb/gradia/meson.build) installs the executable named `gradia` into `bindir`. [Flatpak Builder defaults its app prefix to `/app`](https://docs.flatpak.org/en/latest/flatpak-builder-command-reference.html), and [Meson defaults `bindir` to `bin`](https://mesonbuild.com/Builtin-options.html), yielding `/app/bin/gradia` for this manifest. This is a source-derived package path, not a sampled endpoint; confirm the installed Flatpak ref and build. User data is under `~/.var/app/be.alexandervanhee.gradia/` in a standard Flatpak installation. The same manifest bundles Tesseract and Leptonica for OCR; their process/library presence alone should not be attributed to Gradia.

## Network telemetry

Editing a local screenshot does not require network access. Gradia offers optional upload/sharing, and the [manifest](https://github.com/flathub/be.alexandervanhee.gradia/blob/master/be.alexandervanhee.gradia.json) grants network access and access to the Pictures directory. The [Flathub description](https://flathub.org/apps/be.alexandervanhee.gradia) names Imgur as one sharing option, but no version-stable Gradia-only hostname or endpoint was verified. Distinguish user-selected image upload from routine local editing by process, chosen destination, and user activity.

## Signing certificates

No product-specific executable certificate subject or fingerprint was established for this Linux Flatpak. The Flathub package origin and [developer source repository](https://github.com/AlexanderVanhee/Gradia) identify distribution and source, not a cryptographic signer name for the process. Check the configured Flatpak remote and installed ref before a trust conclusion.

## Company and iconography

Flathub credits **Alexander Vanhee** as the individual developer, and his [public developer profile](https://github.com/alexandervanhee) lists Belgium. An incorporated publisher or company founding date was not established; Belgium is the developer's stated location, not independently proven incorporation. The current Gradia icon and screenshots appear on the [Flathub listing](https://flathub.org/apps/be.alexandervanhee.gradia) and developer website. Use the Flatpak ID and process evidence rather than the icon to confirm installation.

## Analyst notes

Screenshots can contain secrets, customer information, internal URLs, and credentials. The presence hunt should pair `gradia` with `be.alexandervanhee.gradia`; the short process name alone can collide. An optional upload is a different behavior from taking or editing a screenshot. A separate GNOME extension, source checkout, or look-alike Gradia product is outside this package identity.

## TPRM intake considerations

**Potential risk.** The app can capture and retain sensitive screen content, read the Pictures directory, perform OCR, and upload an image if the user chooses to share it. Blurring or censoring could be reversible or incomplete depending on export workflow. Third-party image hosting can create data-retention and cross-border disclosure issues.

**Questions and evidence to request.** Record approved screen-content classes, screenshot and OCR use cases, whether network upload is permitted, destination and retention controls, redaction testing, package source and update owner, Flatpak permissions, exported-file locations, endpoint monitoring, and offboarding. Disable or restrict sharing if policy does not permit external image hosting.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T13:59:55Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month security or malware research was verified as specifically assessing this Gradia screenshot application. Vulnerabilities in GNOME portals, Tesseract, or image decoders should be assessed as separate dependencies against installed versions.

## Sources

- [Exact Gradia Flathub application](https://flathub.org/apps/be.alexandervanhee.gradia) (Third party)
- [Exact Flatpak manifest, command, and permissions](https://github.com/flathub/be.alexandervanhee.gradia/blob/master/be.alexandervanhee.gradia.json) (Third party)
- [Pinned Gradia Meson executable install rule](https://raw.githubusercontent.com/AlexanderVanhee/Gradia/3ac3d8170233c835ea6b69f608a3d773c90950bb/gradia/meson.build) (First party; exact source commit from Flathub manifest)
- [Flatpak Builder prefix](https://docs.flatpak.org/en/latest/flatpak-builder-command-reference.html) and [Meson bindir default](https://mesonbuild.com/Builtin-options.html) (Third party; installation path derivation)
- [Developer Gradia repository](https://github.com/AlexanderVanhee/Gradia) (First party)
- [Developer profile and location](https://github.com/alexandervanhee) (First party)
- [NVD exact Gradia screenshot CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Gradia+screenshot) (Third party)
