---
title: LibreWolf
slug: librewolf
category: browsers
summary: Privacy-focused Firefox-derived desktop browser with modified defaults.
vendor: LibreWolf Community
website: https://librewolf.net/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:22:09Z'
supported_os:
- name: Windows
  scope: Project-supported desktop build; no Windows indicator is asserted here.
  source: https://librewolf.net/docs/installation/
  source_party: first-party
- name: macOS
  scope: Project DMG desktop build; product-scoped third-party Mac image evidence is listed below.
  source: https://librewolf.net/docs/installation/
  source_party: first-party
- name: Linux
  scope: Reviewed Flathub package and browser executable.
  source: https://flathub.org/apps/io.gitlab.librewolf-community
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: librewolf
      role: Main Linux Flatpak process
      source: https://github.com/flathub/io.gitlab.librewolf-community/blob/master/io.gitlab.librewolf-community.json
      source_party: third-party
    paths:
    - value: /app/lib/librewolf/librewolf
      role: Main Linux Flatpak executable image
      source: https://github.com/flathub/io.gitlab.librewolf-community/blob/master/io.gitlab.librewolf-community.json
      source_party: third-party
  macOS:
    processes:
    - value: librewolf
      role: LibreWolf Mac browser image observed in product-specific installation and update guidance
      source: https://gist.github.com/jackylamhk/c730a8408d430d6ff49316302302c21a
      source_party: third-party
    paths:
    - value: /Applications/LibreWolf.app/Contents/MacOS/librewolf
      role: Mac browser image at the Applications location used by a LibreWolf update workflow
      source: https://gist.github.com/jackylamhk/c730a8408d430d6ff49316302302c21a
      source_party: third-party
recent_research: []
---

# LibreWolf

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=librewolf). An exact current NVD CPE for the LibreWolf Linux Flatpak build was not established in this review; do not match unrelated products or bundled components.

## Application brief

LibreWolf is a Firefox-derived browser with privacy-oriented defaults and an independent release cadence. It renders untrusted web content, stores browser profiles, and can run extensions. Browser telemetry must distinguish LibreWolf from Firefox even though the two share much upstream code. [Official product](https://librewolf.net/) (First party); [Flathub package](https://flathub.org/apps/io.gitlab.librewolf-community) (Third party).

## Operating system support

- **Windows:** Project-supported desktop build; no Windows indicator is asserted here. [Vendor source](https://librewolf.net/docs/installation/) (first-party).
- **macOS:** Project-supported desktop build; no macOS indicator is asserted here. [Vendor source](https://librewolf.net/docs/installation/) (first-party).
- **Linux:** Reviewed Flathub package and browser executable. [Store source](https://flathub.org/apps/io.gitlab.librewolf-community) (third-party).

## Endpoint footprint

LibreWolf [publishes macOS DMG builds](https://librewolf.net/installation/macos/) (first-party). A [product-specific third-party update workflow](https://gist.github.com/jackylamhk/c730a8408d430d6ff49316302302c21a) checks `/Applications/LibreWolf.app/Contents/MacOS/librewolf` for a running installation, and [Homebrew's current cask](https://formulae.brew.sh/cask/librewolf) installs the app bundle at `/Applications/LibreWolf.app` (third-party; reviewed 2026-12-06T21:22:09Z). This is a Mac package lead, not a claim that every DMG has the same install root or executable capitalization; check the actual bundle and process path on the endpoint.

The Flathub manifest installs `/app/bin/librewolf` as a script that executes `/app/lib/librewolf/librewolf`. The latter is the browser image used for presence detection. The package may have content, GPU, and extension child processes; do not treat a shared Mozilla component as product-specific without the Flatpak ID. The reviewed Linux process is `librewolf` and its executable path is `/app/lib/librewolf/librewolf`. [Endpoint evidence](https://github.com/flathub/io.gitlab.librewolf-community/blob/master/io.gitlab.librewolf-community.json) (Third party). No Windows or macOS process or path is inferred from this Linux package.

## Network telemetry

Normal browsing reaches arbitrary user-selected websites. Update and distribution traffic can use project infrastructure, but no single fixed destination establishes a running LibreWolf instance. Join network events to the `librewolf` initiating process and investigate visited destinations only in the context of user activity.

## Signing certificates

No product-specific code-signing certificate subject, serial, or fingerprint was established for this Linux Flatpak image. Verify the configured Flathub remote, installed app ID, build revision, and package provenance locally. Publisher display name is **LibreWolf Community** from the [store listing](https://flathub.org/apps/io.gitlab.librewolf-community) (Third party); it is not a cryptographic signer assertion.

## Company and iconography

The official installation docs identify a community project with Linux, Windows, and macOS builds. The Flathub listing names LibreWolf Community, not a verified corporate entity. Project founding country and formal company year were not established; iconography is supplied by the project site and package metadata.

## Analyst notes

Firefox security advisories are relevant to the shared codebase but cannot be copied into a LibreWolf CVE count without version and affected-build matching. The generated search is limited to the Flatpak image. Generated KQL, Sigma, and LogScale hunts use only the sourced Linux executable identity. They are presence leads and require endpoint context.

## TPRM intake considerations

**Potential risk.** Browser extensions, downloads, profile data, and modified privacy controls may diverge from an organization’s managed browser baseline. Ask about extension policy, update lag from upstream Firefox, enterprise controls, profile encryption, sync and backup, and incident evidence retention.

**Intake evidence to request.** Confirm the business owner, approved use, installation source and version, data classification, license, update owner, security contact, incident reporting route, and offboarding procedure. Record local Flatpak permissions and user overrides for the deployed build.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence or security-research story from the reviewed six-month window was verified. This is a research disposition, not a safety verdict.

## Sources

- [LibreWolf official site](https://librewolf.net/) (First party)
- [Flathub product listing and icon](https://flathub.org/apps/io.gitlab.librewolf-community) (Third party)
- [Product and executable evidence](https://github.com/flathub/io.gitlab.librewolf-community/blob/master/io.gitlab.librewolf-community.json) (Third party)
- [NVD CPE keyword search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=librewolf) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
