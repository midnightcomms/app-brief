---
title: Sunshine
slug: sunshine
category: remote-access
summary: Self-hosted GameStream-compatible host for remote desktop and game streaming to Moonlight
  clients.
vendor: LizardByte / SunshineStream
website: https://app.lizardbyte.dev/Sunshine/
updated: '2026-12-07'
updated_utc: '2026-12-07T01:02:06Z'
supported_os:
- name: Windows
  scope: Official desktop availability; no executable path for this OS was reviewed here.
  source: https://app.lizardbyte.dev/Sunshine/
  source_party: first-party
- name: macOS
  scope: Experimental Mac desktop package; a DMG app image is documented below.
  source: https://app.lizardbyte.dev/Sunshine/
  source_party: first-party
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/dev.lizardbyte.app.Sunshine
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: sunshine
      role: Reviewed Flathub launch process
      source: https://github.com/flathub/dev.lizardbyte.app.Sunshine/blob/master/dev.lizardbyte.app.Sunshine.yml
      source_party: third-party
    paths:
    - value: /app/bin/sunshine
      role: Reviewed Flathub launch executable image
      source: https://github.com/flathub/dev.lizardbyte.app.Sunshine/blob/master/dev.lizardbyte.app.Sunshine.yml
      source_party: third-party
    - value: ~/.var/app/dev.lizardbyte.app.Sunshine/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
  macOS:
    processes:
    - value: Sunshine
      role: Mac streaming-host executable observed in a project issue for DMG package
      source: https://github.com/LizardByte/Sunshine/issues/5259
      source_party: third-party
    paths:
    - value: /Applications/Sunshine.app/Contents/MacOS/Sunshine
      role: Mac streaming-host app executable in project-specific issue report
      source: https://github.com/LizardByte/Sunshine/issues/5259
      source_party: third-party
recent_research:
- title: Untrusted GUI modules can execute with Sunshine's Linux capabilities
  url: https://github.com/SunshineStream/Sunshine/security/advisories/GHSA-fp6g-27w5-489j
  published_utc: '2026-09-15'
  scope_note: 'First-party GHSA: local Linux environment/module-loading escalation in releases
    through v2026.906.222525, fixed in v2026.914.233613; no CVE ID assigned.'
- title: Unauthenticated denial of service via short ENet control packet
  url: https://github.com/SunshineStream/Sunshine/security/advisories/GHSA-c428-87f8-rrv5
  published_utc: '2026-09-07'
  scope_note: 'First-party GHSA: malformed control packet can terminate a streaming host; fixed
    in v2026.906.222525; no CVE ID assigned.'
- title: Improper input packet validation causes an out-of-bounds heap write
  url: https://github.com/SunshineStream/Sunshine/security/advisories/GHSA-26q2-58j6-qmvv
  published_utc: '2026-09-07'
  scope_note: 'First-party GHSA: a paired client with an active stream could corrupt host memory;
    fixed in v2026.906.222525; no CVE ID assigned.'
- title: Pairing PIN can be applied to an unintended client session
  url: https://github.com/SunshineStream/Sunshine/security/advisories/GHSA-36ff-frg7-492f
  published_utc: '2026-09-07'
  scope_note: 'First-party GHSA: a network actor can race a legitimate pairing and gain client
    capability; fixed in v2026.906.222525; no CVE ID assigned.'
- title: Disabled Sunshine clients can bypass revocation with a derived client certificate
  url: https://github.com/SunshineStream/Sunshine/security/advisories/GHSA-6jvv-jqr7-m6m3
  published_utc: '2026-09-07'
  scope_note: 'First-party GHSA for CVE-2026-111044: previously paired client can bypass Disable;
    fixed in v2026.906.222525. The CVE record was published October 16, after the advisory.'
- title: Improper validation of Unicode input packets
  url: https://github.com/SunshineStream/Sunshine/security/advisories/GHSA-6w33-pjh7-p77c
  published_utc: '2026-09-07'
  scope_note: 'First-party GHSA: paired client packet length can cause host memory disclosure
    or crash; fixed in v2026.906.222525; no CVE ID assigned.'
---

# Sunshine

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:lizardbyte:sunshine:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=LizardByte+Sunshine). NVD has the product family a:lizardbyte:sunshine; match affected versions to the installed Flathub build.

## Application brief

Sunshine runs on the host computer and streams the host display, audio and launched applications to paired Moonlight clients; it also accepts remote keyboard, mouse, gamepad and other input. The reviewed dev.lizardbyte.app.Sunshine Flatpak builds a native /app/bin/sunshine image from the upstream source at a pinned commit corresponding to v2026.914.233613. It exposes an HTTPS configuration UI and pairing flow, while separate GameStream-compatible channels carry discovery, control and media. It is a host/server product and must not be confused with the Moonlight client. The Flatpak requires an additional host udev-rule installation step and grants all-device, home-directory, audio, display, Avahi and network permissions. [Official product](https://app.lizardbyte.dev/Sunshine/) (First party); [exact Flathub listing](https://flathub.org/apps/dev.lizardbyte.app.Sunshine) (Third party).

## Operating system support

- **Windows:** Official desktop availability; no executable path for this OS was reviewed here. [Source](https://app.lizardbyte.dev/Sunshine/) (first-party).
- **macOS:** Official desktop availability; no executable path for this OS was reviewed here. [Source](https://app.lizardbyte.dev/Sunshine/) (first-party).
- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/dev.lizardbyte.app.Sunshine) (third-party).

## Endpoint footprint

The [Sunshine project installation guide](https://github.com/LizardByte/Sunshine/blob/master/docs/getting_started.md) describes a macOS `Sunshine.app` package under Applications (first-party). A [DMG issue report](https://github.com/LizardByte/Sunshine/issues/5259) records the executable `/Applications/Sunshine.app/Contents/MacOS/Sunshine` on an Apple Silicon Mac (third-party product report; reviewed 2026-12-06T21:22:09Z). The Mac package and app image are separate from the Linux Flatpak's lowercase `/app/bin/sunshine`; macOS features and package paths vary by release.

The reviewed [Flatpak manifest](https://github.com/flathub/dev.lizardbyte.app.Sunshine/blob/master/dev.lizardbyte.app.Sunshine.yml) declares `sunshine` as its launch command. The Linux process inventory includes `sunshine`, with executable path `/app/bin/sunshine`. The Flatpak per-app data and configuration root is `~/.var/app/dev.lizardbyte.app.Sunshine/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

Sunshine is an inbound streaming host. Official documentation says its HTTPS configuration UI listens on port 47990 by default and the configurable base port defaults to 47989, offsetting related streaming ports. Expect LAN discovery, pairing, control and audio/video streams to Moonlight clients; the exact port set and remote address depend on configuration. Correlate /app/bin/sunshine with dev.lizardbyte.app.Sunshine, listeners, paired-client identities, UI logins and active streams. A connection to a Moonlight peer is not evidence that the peer runs Sunshine.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **LizardByte** [on the package listing](https://flathub.org/apps/dev.lizardbyte.app.Sunshine) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

Sunshine is a community-developed LizardByte project, with its GitHub repository created in December 2021. In November 2026 LizardByte clarified that SunshineStream is the project-specific GitHub home under the same community, while the Flathub app ID retains dev.lizardbyte.app.Sunshine. Both organization profiles list the United States; that is a reported project-organization location rather than proof of a registered corporate domicile. The project site and Flathub listing show iconography, but no product-specific code-signing certificate for the Linux Flatpak was verified. [History source](https://api.github.com/repos/SunshineStream/Sunshine) (Third Party). [Flathub package and icon](https://flathub.org/apps/dev.lizardbyte.app.Sunshine) (Third party).

## Analyst notes

The exact Flathub manifest sets command sunshine and SUNSHINE_EXECUTABLE_PATH=/app/bin/sunshine; the upstream template corroborates this build path. The package manifest pins BUILD_VERSION 2026.914.233613, a release after six September advisories. The matched NVD product family is a:lizardbyte:sunshine. One product CVE, CVE-2026-111044, was published October 16; five other September advisories lacked assigned CVE IDs at review and belong in research, not the CVE count. The SunshineStream/LizardByte GitHub organization self-reports US location; legal incorporation was not established. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Require an approved host owner, strong Web UI credentials, LAN-scoped management exposure, trusted paired-client inventory, explicit client revocation, patch ownership, and documented remote-control scope. Review screen and audio content, virtual input, child app launches, device grants, self-signed local Web UI certificate, UPnP or internet exposure settings, and the extra host udev rules. Version v2026.914.233613 includes September 2026 fixes; verify installed version and whether stale paired clients remain. Do not equate the Web UI TLS certificate with a code-signing certificate.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**Verified NVD product mentions: at least 1.** These CVEs were published from 2026-06-06 through 2026-12-06 UTC and mention this product explicitly; checked 2026-12-06T20:05:38Z. Product mentions were reviewed alongside the mapped CPE family, so this is a minimum observed list, not an exhaustive product CVE count. Check the affected edition, OS, and version for each row.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-111044](https://nvd.nist.gov/vuln/detail/CVE-2026-111044) | 2026-10-16 | Sunshine versions 2026.329.165800 through before 2026.906.222525 can let a previously paired client with its private key present a derived certificate and bypass a Disable action; an unpaired client cannot use this path. | 7.6 (v3.1, HIGH) |

## Threat intelligence and security research

- [Untrusted GUI modules can execute with Sunshine's Linux capabilities](https://github.com/SunshineStream/Sunshine/security/advisories/GHSA-fp6g-27w5-489j) (2026-09-15 UTC): First-party GHSA: local Linux environment/module-loading escalation in releases through v2026.906.222525, fixed in v2026.914.233613; no CVE ID assigned.
- [Unauthenticated denial of service via short ENet control packet](https://github.com/SunshineStream/Sunshine/security/advisories/GHSA-c428-87f8-rrv5) (2026-09-07 UTC): First-party GHSA: malformed control packet can terminate a streaming host; fixed in v2026.906.222525; no CVE ID assigned.
- [Improper input packet validation causes an out-of-bounds heap write](https://github.com/SunshineStream/Sunshine/security/advisories/GHSA-26q2-58j6-qmvv) (2026-09-07 UTC): First-party GHSA: a paired client with an active stream could corrupt host memory; fixed in v2026.906.222525; no CVE ID assigned.
- [Pairing PIN can be applied to an unintended client session](https://github.com/SunshineStream/Sunshine/security/advisories/GHSA-36ff-frg7-492f) (2026-09-07 UTC): First-party GHSA: a network actor can race a legitimate pairing and gain client capability; fixed in v2026.906.222525; no CVE ID assigned.
- [Disabled Sunshine clients can bypass revocation with a derived client certificate](https://github.com/SunshineStream/Sunshine/security/advisories/GHSA-6jvv-jqr7-m6m3) (2026-09-07 UTC): First-party GHSA for CVE-2026-111044: previously paired client can bypass Disable; fixed in v2026.906.222525. The CVE record was published October 16, after the advisory.
- [Improper validation of Unicode input packets](https://github.com/SunshineStream/Sunshine/security/advisories/GHSA-6w33-pjh7-p77c) (2026-09-07 UTC): First-party GHSA: paired client packet length can cause host memory disclosure or crash; fixed in v2026.906.222525; no CVE ID assigned.

## Sources

- [Sunshine Flathub package and icon](https://flathub.org/apps/dev.lizardbyte.app.Sunshine) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/dev.lizardbyte.app.Sunshine/blob/master/dev.lizardbyte.app.Sunshine.yml) (Third party)
- [Product-specific executable mapping](https://github.com/flathub/dev.lizardbyte.app.Sunshine/blob/master/dev.lizardbyte.app.Sunshine.yml) (Third Party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Platform availability](https://app.lizardbyte.dev/Sunshine/) (First party)
- [Publisher or project history](https://api.github.com/repos/SunshineStream/Sunshine) (Third Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=LizardByte+Sunshine) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
