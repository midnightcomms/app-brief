---
title: Android Studio
slug: android-studio
category: developer-tools
summary: Google's Android development IDE for coding, Gradle builds, emulators, device debugging, profiling, and app signing.
vendor: Google LLC
website: https://developer.android.com/studio
updated: '2026-12-10'
updated_utc: '2026-12-10T14:11:34Z'
supported_os:
- name: Linux
  scope: Exact ranked com.google.AndroidStudio community-maintained Flathub wrapper, which fetches a Google Linux archive as extra-data.
  source: https://github.com/flathub/com.google.AndroidStudio
  source_party: third-party
- name: Windows
  scope: Google-distributed desktop IDE; paths and processes for the Windows installer are not attributed to the Linux Flatpak.
  source: https://developer.android.com/studio
  source_party: first-party
- name: macOS
  scope: Google-distributed desktop IDE; paths and processes for the Mac DMG are not attributed to the Linux Flatpak.
  source: https://developer.android.com/studio
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: studio
      role: Google Linux IDE launcher reached by exact Flathub wrapper; confirm runtime child image on the endpoint
      source: https://raw.githubusercontent.com/flathub/com.google.AndroidStudio/master/com.google.AndroidStudio.json
      source_party: third-party
    - value: android-studio-wrapper
      role: Flatpak entry script that invokes the downloaded Google IDE; may be transient
      detect: false
      source: https://raw.githubusercontent.com/flathub/com.google.AndroidStudio/master/com.google.AndroidStudio.json
      source_party: third-party
    paths:
    - value: /app/extra/bin/studio
      role: Google archive launcher invoked by the exact Flatpak wrapper after extra-data extraction
      source: https://raw.githubusercontent.com/flathub/com.google.AndroidStudio/master/com.google.AndroidStudio.json
      source_party: third-party
    - value: /app/bin/android-studio-wrapper
      role: Community Flatpak wrapper; contextual entry point
      detect: false
      source: https://raw.githubusercontent.com/flathub/com.google.AndroidStudio/master/com.google.AndroidStudio.json
      source_party: third-party
recent_research: []
---

# Android Studio

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Android%20Studio). Exact CPE for community com.google.AndroidStudio Flathub wrapper not verified; Android operating system and SDK component CVEs excluded.

## Application brief

[Android Studio](https://developer.android.com/studio) is Google's Android IDE. It edits Kotlin, Java, and C++ code, builds variants through Gradle, previews UI, runs an Android emulator, debugs physical or streamed devices, profiles apps, and creates release artifacts. Its current product page also advertises Gemini-assisted coding, which has separate data-flow implications. The ranked Linux identity is [Flathub `com.google.AndroidStudio`](https://flathub.org/apps/com.google.AndroidStudio). The [Flathub maintainers explicitly say](https://github.com/flathub/com.google.AndroidStudio) this package is community provided and is **not verified by, affiliated with, or supported by AOSP**. It downloads a Google IDE archive at install time; the Flatpak wrapper and update channel are separate from Google's direct tarball.

## Endpoint footprint

The [exact package manifest](https://raw.githubusercontent.com/flathub/com.google.AndroidStudio/master/com.google.AndroidStudio.json) declares `command: android-studio-wrapper`, installs that script to `/app/bin`, and extracts a pinned Google Linux archive into `/app/extra`. Its wrapper invokes `/app/extra/bin/studio`. The active IDE may also spawn a JetBrains runtime, Gradle, emulator, `adb`, and SDK tools; those generic child images are not standalone Android Studio identification. Pair the launcher path with installed Flatpak ID `com.google.AndroidStudio`, package commit, and Google archive hash. The Mac and Windows builds have different package layouts and are not represented by this Linux path.

## Network telemetry

The [manifest](https://raw.githubusercontent.com/flathub/com.google.AndroidStudio/master/com.google.AndroidStudio.json) grants network access, full home-folder visibility, device access, and SSH/GPG agent sockets. IDE operations can reach SDK, Gradle, Maven, Git, emulator, device streaming, and optional Gemini services; projects may define additional repositories. There is no single fixed hostname that proves Android Studio installation. Inspect process context, Gradle configuration, repository URL, device access, and user authorization.

## Signing certificates

The Flathub manifest pins a Google archive URL, size, and SHA-256, but this is an integrity check on downloaded extra-data, not evidence of a current executable leaf certificate. The community Flatpak is not a Google-verified Flathub publication. Verify the deployed Flatpak commit, archive hash, origin, and any platform-specific signer on the actual installed artifact.

## Company and iconography

**Google LLC** publishes Android Studio; the [official product page](https://developer.android.com/studio) carries its current Android Studio icon and release animal branding. Google was founded in **1998** in the **United States** according to its [company history](https://about.google/our-story/). Those corporate facts do not make the community Flatpak a first-party Google package. Use the `com.google.AndroidStudio` ID and observed package metadata for attribution, not icon shape alone.

## Analyst notes

A launcher hit is a development-tool presence lead, not proof that code was built, an APK was published, or Gemini was used. Review project paths, build logs, connected devices, signing-key access, plugin inventory, and package channel. Compare the Flathub-pinned archive with Google's current download before relying on version assertions.

## TPRM intake considerations

**Potential risk.** The IDE handles source code, API tokens, application signing keys, emulator images, device data, and build artifacts. Plugins, Gradle dependencies, Maven repositories, and optional AI features add software supply-chain and data-disclosure paths. The community Flatpak's broad home and device permissions deserve a separate package-maintainer review.

**Questions and evidence to request.** Record IDE distribution and update owner, package provenance, allowed plugins and build repositories, signing-key custody, use of physical/streamed devices, emulator data handling, Gradle caching, AI-assistant configuration and data retention, vulnerability response, build reproducibility, and offboarding of local projects, SDK caches, credentials, and emulators.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T13:56:00Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific Android Studio IDE security research article in the six-month window was verified for this profile. Android OS bulletins are not IDE findings.

## Sources

- [Google Android Studio product and downloads](https://developer.android.com/studio) (First party; features and OS support)
- [Flathub wrapper repository](https://github.com/flathub/com.google.AndroidStudio) (Third party; non-affiliation and package design)
- [Exact Flathub manifest](https://raw.githubusercontent.com/flathub/com.google.AndroidStudio/master/com.google.AndroidStudio.json) (Third party; ID, process/path, Google archive, permissions)
- [Google company history](https://about.google/our-story/) (First party; founding context)
