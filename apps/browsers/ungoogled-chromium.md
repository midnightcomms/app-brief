---
title: Ungoogled Chromium
slug: ungoogled-chromium
category: browsers
summary: Community-maintained Chromium fork that removes Google web-service integration and adds privacy and control patches.
vendor: Ungoogled Software project
website: https://github.com/ungoogled-software/ungoogled-chromium
updated: '2026-12-25'
updated_utc: '2026-12-25T16:40:36Z'
supported_os:
- name: Linux
  scope: Verified Flathub desktop Flatpak io.github.ungoogled_software.ungoogled_chromium; other Linux packages have different layouts.
  source: https://flathub.org/apps/io.github.ungoogled_software.ungoogled_chromium
  source_party: third-party
- name: Windows
  scope: Project-supported platform through separate builds; this card has no verified Windows executable footprint.
  source: https://github.com/ungoogled-software/ungoogled-chromium/blob/master/docs/platforms.md
  source_party: first-party
- name: macOS
  scope: Project-supported platform through a separate Homebrew distribution; this card has no verified macOS bundle footprint.
  source: https://github.com/ungoogled-software/ungoogled-chromium/blob/master/README.md
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: chrome
      role: Browser executable selected by the exact Flathub package's cobalt.ini EntryPoint; require the exact in-sandbox image path because chrome is shared by other browsers.
      command_line_marker: /app/chromium/chrome
      require_marker: true
      source: https://github.com/flathub/io.github.ungoogled_software.ungoogled_chromium/blob/master/cobalt.ini
      source_party: third-party
    paths:
    - value: /app/chromium/chrome
      role: In-sandbox browser image selected by the Flathub package launcher; host EDR may resolve it to a versioned Flatpak OSTree path.
      source: https://github.com/flathub/io.github.ungoogled_software.ungoogled_chromium/blob/master/cobalt.ini
      source_party: third-party
      detect: false
    - value: ~/.var/app/io.github.ungoogled_software.ungoogled_chromium/
      role: User Flatpak data root inferred from the deeper profile path in the project issue; not an executable or current-installation proof.
      source: https://github.com/ungoogled-software/ungoogled-chromium/issues/3162
      source_party: third-party
      detect: false
recent_research: []
---

# Ungoogled Chromium

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Ungoogled+Chromium). The reviewed NVD keyword search for Ungoogled Chromium returned no exact current application CPE. Similar names, distribution wrappers, and dependencies are excluded.

## Application brief

[Ungoogled Chromium](https://github.com/ungoogled-software/ungoogled-chromium) is a community-maintained Chromium fork that removes Google web-service dependencies and applies patches for additional privacy, control, and transparency. It is a full browser capable of opening external sites, running extensions, downloading files, and storing local profiles. The [verified Flathub listing](https://flathub.org/apps/io.github.ungoogled_software.ungoogled_chromium) publishes this Linux desktop package under the `io.github.ungoogled_software.ungoogled_chromium` ID; it is distinct from older `com.github.Eloston.UngoogledChromium` packages and from non-Flatpak builds.

## Operating system support

The [project's platform documentation](https://github.com/ungoogled-software/ungoogled-chromium/blob/master/docs/platforms.md) covers Linux and other desktop build targets, and its [README](https://github.com/ungoogled-software/ungoogled-chromium/blob/master/README.md) lists Windows and macOS distribution routes. The researched chart identity is only the **Linux Flathub package**. No Windows or macOS endpoint selector is claimed by this brief.

## Endpoint footprint

The [Flathub manifest](https://github.com/flathub/io.github.ungoogled_software.ungoogled_chromium/blob/master/io.github.ungoogled_software.ungoogled_chromium.yaml) declares the exact app ID and `command: chromium`. Its [desktop entry](https://github.com/flathub/io.github.ungoogled_software.ungoogled_chromium/blob/master/io.github.ungoogled_software.ungoogled_chromium.desktop) launches `/app/bin/chromium`; that wrapper [executes `cobalt`](https://github.com/flathub/io.github.ungoogled_software.ungoogled_chromium/blob/master/chromium.sh). The package's [cobalt.ini](https://github.com/flathub/io.github.ungoogled_software.ungoogled_chromium/blob/master/cobalt.ini) selects `/app/chromium/chrome` as the browser entry point. The generated Linux hunt requires the generic `chrome` process name together with this in-sandbox command-line marker. Depending on EDR visibility, the host may report a versioned path under the Flatpak OSTree instead, so verify the package ID and actual host path before declaring coverage complete in a tenant.

A [project issue](https://github.com/ungoogled-software/ungoogled-chromium/issues/3162) places one user's Flatpak profile beneath `~/.var/app/io.github.ungoogled_software.ungoogled_chromium/config/chromium/`. That folder can persist after removal and is context only, excluded from generated selectors.

The macOS distribution has no verified bundle path or process selector in this review; obtain a signed installation sample before extending this endpoint hunt to Mac devices.

## Network telemetry

The browser can contact arbitrary sites selected by users, extensions, or web apps. The [project description](https://github.com/ungoogled-software/ungoogled-chromium) says it removes background requests to Google services; this does not create a stable product-only destination for a presence hunt. Correlate browser process and package telemetry with browsing, extension, and proxy records rather than treating a destination domain as proof of this Flatpak.

## Signing certificates

The [Flathub listing](https://flathub.org/apps/io.github.ungoogled_software.ungoogled_chromium) verifies ownership of the app ID by the `ungoogled-software` GitHub organization. This is package-publisher verification, not an executable signing-certificate observation. No product-scoped leaf subject, issuer, serial, or fingerprint was established for `/app/chromium/chrome`.

## Company and iconography

Ungoogled Chromium is maintained as an open-source project by the [Ungoogled Software organization](https://github.com/ungoogled-software), not presented as a conventional vendor company. A company founding year and country of incorporation were not established. The current browser icon and project name are visible on the [verified Flathub page](https://flathub.org/apps/io.github.ungoogled_software.ungoogled_chromium); icon similarity is not a reliable identity control.

## Analyst notes

The `chrome` image name alone is common to Chromium-based browsers. Require the exact Flatpak ID and product-specific image path or installed-package evidence. The old Eloston Flatpak ID and other Linux packages should be reviewed separately. Inspect installed version and distribution channel before applying upstream Chromium vulnerability advisories.

## TPRM intake considerations

**Potential risk.** A browser handles untrusted web content, downloads, extensions, saved credentials, and potentially regulated data. The project's privacy changes may affect standard enterprise browser-management and telemetry integrations; the Flatpak sandbox and portal permissions also affect file and device access.

**Questions and evidence to request.** Confirm the approved build channel and update owner, patch cadence relative to Chromium security releases, extension allowlisting, enterprise-policy support, profile storage and backup, certificate trust handling, proxy and SSO compatibility, incident contact, and offboarding of local browser data. Obtain a known-good Flatpak package ID, version, host image path, and integrity record from a managed endpoint.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-25 through 2026-12-25 UTC; checked 2026-12-25T16:29:28Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month malware or security research article was verified as specifically assessing this Flatpak package. Upstream Chromium security news is relevant patch context only after version and code lineage review.

## Sources

- [Ungoogled Chromium project](https://github.com/ungoogled-software/ungoogled-chromium) (First party; capabilities and distribution scope; GET reviewed 2026-12-25 UTC)
- [Flathub package](https://flathub.org/apps/io.github.ungoogled_software.ungoogled_chromium) (Third-party platform; exact desktop ID, verified publisher ownership, version and icon; GET reviewed 2026-12-25 UTC)
- [Flathub manifest](https://github.com/flathub/io.github.ungoogled_software.ungoogled_chromium/blob/master/io.github.ungoogled_software.ungoogled_chromium.yaml) (Third-party package source; command and package ID; GET reviewed 2026-12-25 UTC)
- [Flathub desktop entry](https://github.com/flathub/io.github.ungoogled_software.ungoogled_chromium/blob/master/io.github.ungoogled_software.ungoogled_chromium.desktop) (Third-party package source; launch path; GET reviewed 2026-12-25 UTC)
- [Flathub launcher](https://github.com/flathub/io.github.ungoogled_software.ungoogled_chromium/blob/master/chromium.sh) (Third-party package source; cobalt handoff; GET reviewed 2026-12-25 UTC)
- [Flathub cobalt configuration](https://github.com/flathub/io.github.ungoogled_software.ungoogled_chromium/blob/master/cobalt.ini) (Third-party package source; exact browser entry point; GET reviewed 2026-12-25 UTC)
- [Profile path observation](https://github.com/ungoogled-software/ungoogled-chromium/issues/3162) (Third party; user profile context; GET reviewed 2026-12-25 UTC)
