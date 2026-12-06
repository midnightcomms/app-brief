---
title: Vivaldi
slug: vivaldi
category: browsers
summary: Chromium-based web browser with built-in mail, calendar, feeds, and optional sync.
vendor: Vivaldi Technologies AS
website: https://vivaldi.com/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:13:06Z'
supported_os:
- name: Windows
  scope: Official desktop availability; executable evidence for this OS, if any, is stated separately.
  source: https://vivaldi.com/download/
  source_party: first-party
- name: macOS
  scope: Official desktop availability; executable evidence for this OS, if any, is stated separately.
  source: https://vivaldi.com/download/
  source_party: first-party
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/com.vivaldi.Vivaldi
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: Vivaldi
      role: Vivaldi browser executable observed on macOS in version 8.1
      source: https://github.com/NixOS/infra/issues/1167
      source_party: third-party
    paths:
    - value: /Applications/Vivaldi.app/Contents/MacOS/Vivaldi
      role: Vivaldi macOS executable observed for version 8.1; verify newer installed builds
      source: https://github.com/NixOS/infra/issues/1167
      source_party: third-party
  Linux:
    processes:
    - value: vivaldi
      role: Reviewed Flathub launch process
      source: https://github.com/flathub/com.vivaldi.Vivaldi/blob/master/cobalt.ini
      source_party: third-party
    paths:
    - value: /app/vivaldi/vivaldi
      role: Reviewed Flathub launch executable image
      source: https://github.com/flathub/com.vivaldi.Vivaldi/blob/master/cobalt.ini
      source_party: third-party
    - value: ~/.var/app/com.vivaldi.Vivaldi/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research:
- title: Minor update for Vivaldi Desktop 8.2
  url: https://vivaldi.com/blog/desktop/minor-update-8-2/
  published_utc: '2026-09-04'
  scope_note: First-party desktop update fixed upstream Chromium CVE-2026-85046, which the vendor
    says had a known exploit, and two Vivaldi-specific security issues without CVE IDs. Dependency
    CVE is not counted as Vivaldi-specific.
- title: Minor update (13) for Vivaldi Desktop 8.2
  url: https://vivaldi.com/blog/desktop/minor-update-thirteen-8-2/
  published_utc: '2026-10-23'
  scope_note: First-party update added compromised eMudhra intermediate certificates to Vivaldi’s
    built-in blocklist as defense in depth; not a Vivaldi product CVE.
- title: Minor update (2) for Desktop 8.3
  url: https://vivaldi.com/blog/desktop/minor-update-two-8-3/
  published_utc: '2026-11-10'
  scope_note: First-party desktop update included a fix for exploited upstream Chromium CVE-2026-125350.
    Counted only as an inherited-component CVE, not a Vivaldi-specific defect.
- title: Minor update (6) for Desktop 8.3
  url: https://vivaldi.com/blog/desktop/minor-update-six-8-3/
  published_utc: '2026-12-02'
  scope_note: First-party release matching the reviewed 8.3.4191.52 Flatpak manifest; updates
    Chromium 156 ESR with security fixes from Chromium 158.
---

# Vivaldi

## CPE and vulnerability identity

NVD CPE: **No current product CPE mapped**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Vivaldi+browser). No exact current NVD CPE was returned for the reviewed Vivaldi product search; similar names and dependencies are excluded. The only NVD keyword CPE found was historical Windows-only vivaldi_installer 1.7.735.46, not a current Vivaldi desktop-browser family. Do not match it to this Linux Flatpak or to arbitrary Chromium CVEs.

## Application brief

Vivaldi is a Chromium-derived desktop browser with custom tab and workspace controls, ad and tracker blocking, extensions, mail, calendar, feed reader, and optional encrypted account sync. The reviewed com.vivaldi.Vivaldi Flatpak pins Vivaldi stable 8.3.4191.52 for x86-64 and ARM64 from Vivaldi’s Debian downloads. The manifest extracts vendor /opt/vivaldi and renames vivaldi-bin to native /app/vivaldi/vivaldi. The /app/bin/vivaldi shell launcher runs the Chromium BaseApp cobalt launcher; first-party Flatpak cobalt.ini sets EntryPoint=/app/vivaldi/vivaldi. The wrapper can call /app/vivaldi/update-ffmpeg --user and load extra media codecs in $XDG_DATA_HOME/vivaldi-extra-libs. The package grants network, all devices, desktop/download folders, camera and screen-share related resources, printing, smartcard, secret-service and KWallet integrations. [Official product](https://vivaldi.com/) (First party); [exact Flathub listing](https://flathub.org/apps/com.vivaldi.Vivaldi) (Third party).

## Operating system support

- **Windows:** Official desktop availability; executable evidence for this OS, if any, is stated separately. [Source](https://vivaldi.com/download/) (first-party).
- **macOS:** Official desktop availability; executable evidence for this OS, if any, is stated separately. [Source](https://vivaldi.com/download/) (first-party).
- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/com.vivaldi.Vivaldi) (third-party).

## Endpoint footprint

On macOS, a [version 8.1 installation report](https://github.com/NixOS/infra/issues/1167) records the `Vivaldi` executable at `/Applications/Vivaldi.app/Contents/MacOS/Vivaldi`. The [current Homebrew cask](https://formulae.brew.sh/cask/vivaldi) confirms `Vivaldi.app` at `/Applications` but does not identify the internal executable. Confirm the observed path for newer versions, other channels, or a relocated app.

The reviewed [Flatpak manifest](https://github.com/flathub/com.vivaldi.Vivaldi/blob/master/com.vivaldi.Vivaldi.yaml) declares `vivaldi` as its launch command. The Linux process inventory includes `vivaldi`, with executable path `/app/vivaldi/vivaldi`. The Flatpak per-app data and configuration root is `~/.var/app/com.vivaldi.Vivaldi/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

Browser traffic is user-driven and can reach arbitrary HTTP(S), WebSocket, media, DNS, and proxy destinations. Optional Vivaldi Sync sends encrypted bookmarks, passwords, history, extensions, settings, tabs, and notes to Vivaldi-operated servers after account setup; vivaldi.net is a service domain, not a sufficient installation indicator. The Flatpak wrapper may obtain alternative FFmpeg media codecs on first run and store them under the per-app data directory. Correlate /app/vivaldi/vivaldi with the com.vivaldi.Vivaldi Flatpak ID, user profile, update/codec events, and destination; a single domain or Chromium user-agent string cannot distinguish this browser from other Chromium products.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **Vivaldi Technologies** [on the package listing](https://flathub.org/apps/com.vivaldi.Vivaldi) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

Vivaldi Technologies AS was registered in Norway in 2013 and has headquarters in Oslo, with offices in Iceland and the United States. Jon von Tetzchner and Tatsuki Tomita founded the company after Opera. The Vivaldi red V icon and product logos are visible in the official download and Flathub package; these identify branding, not an installed binary signer. Vivaldi explicitly describes Linux packages as self-signed and separately lists its Security Group and disclosure process. [History source](https://virksomhet.brreg.no/nn/oppslag/enheter/912309975) (Third Party). [Flathub package and icon](https://flathub.org/apps/com.vivaldi.Vivaldi) (Third party).

## Analyst notes

Exact Flatpak command is vivaldi, wrapper is /app/bin/vivaldi, and cobalt.ini EntryPoint is /app/vivaldi/vivaldi. The manifest’s version 8.3.4191.52 corresponds to the vendor December 2, 2026 minor update. NVD CPE keyword search returned only historical cpe:2.3:a:vivaldi:vivaldi_installer:1.7.735.46:*:*:*:*:windows:*:*; that Windows installer is not a current desktop-browser CPE and must not be used to count browser CVEs. Vivaldi-specific security stories and Chromium dependency patches are listed as research, while no product-specific CVE newly published in the six-month window was verified. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Review extension policy, web content and download exposure, credential storage, browser profile encryption and access controls, sync enrollment and data location, mail/calendar account integration, proxy/DNS policy, camera/microphone and screen-share permissions, and update cadence. The Chromium engine receives urgent security backports; Vivaldi’s November 10, 2026 update explicitly fixed exploited upstream CVE-2026-125350, and the reviewed 8.3.4191.52 release is the December 2 minor update. Track upstream Chromium issues against the shipped engine version rather than counting every Chromium CVE as a Vivaldi-specific CVE. Vivaldi says its standalone Linux packages are self-signed; the Flathub wrapper and Debian hash do not prove a conventional code-signing certificate subject for this Flatpak.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**Vendor-confirmed inherited-component CVEs: at least 2.** These NVD CVEs were published from 2026-06-06 through 2026-12-06 UTC; checked 2026-12-06T20:20:13Z. The publisher's linked release notes document fixes in this application, while NVD names the shared component rather than mapping the CVEs to this product. Verify the affected application and component versions before treating an installed build as vulnerable. This is a minimum observed list, not an exhaustive product CVE count.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-125350](https://nvd.nist.gov/vuln/detail/CVE-2026-125350) | 2026-11-10 | Upstream Chromium XML use-after-free could allow a remote attacker to execute code inside the browser sandbox after a crafted page is opened. Vivaldi says its November 10 desktop update included the Chromium fix. [Vendor confirmation](https://vivaldi.com/blog/desktop/minor-update-two-8-3/) | 8.8 (v3.1, HIGH) |
| [CVE-2026-85046](https://nvd.nist.gov/vuln/detail/CVE-2026-85046) | 2026-09-03 | Upstream Chromium V8 type confusion could allow a remote attacker to execute code inside the browser sandbox after a crafted page is opened. Vivaldi says its September 4 desktop update included the Chromium fix. [Vendor confirmation](https://vivaldi.com/blog/desktop/minor-update-8-2/) | 8.8 (v3.1, HIGH) |

## Threat intelligence and security research

- [Minor update for Vivaldi Desktop 8.2](https://vivaldi.com/blog/desktop/minor-update-8-2/) (2026-09-04 UTC): First-party desktop update fixed upstream Chromium CVE-2026-85046, which the vendor says had a known exploit, and two Vivaldi-specific security issues without CVE IDs. Counted only as a vendor-confirmed inherited-component CVE, not as a Vivaldi-specific defect.
- [Minor update (13) for Vivaldi Desktop 8.2](https://vivaldi.com/blog/desktop/minor-update-thirteen-8-2/) (2026-10-23 UTC): First-party update added compromised eMudhra intermediate certificates to Vivaldi’s built-in blocklist as defense in depth; not a Vivaldi product CVE.
- [Minor update (2) for Desktop 8.3](https://vivaldi.com/blog/desktop/minor-update-two-8-3/) (2026-11-10 UTC): First-party desktop update included a fix for exploited upstream Chromium CVE-2026-125350. Counted only as an inherited-component CVE, not a Vivaldi-specific defect.
- [Minor update (6) for Desktop 8.3](https://vivaldi.com/blog/desktop/minor-update-six-8-3/) (2026-12-02 UTC): First-party release matching the reviewed 8.3.4191.52 Flatpak manifest; updates Chromium 156 ESR with security fixes from Chromium 158.

## Sources

- [Vivaldi Flathub package and icon](https://flathub.org/apps/com.vivaldi.Vivaldi) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/com.vivaldi.Vivaldi/blob/master/com.vivaldi.Vivaldi.yaml) (Third party)
- [Product-specific executable mapping](https://github.com/flathub/com.vivaldi.Vivaldi/blob/master/cobalt.ini) (Third Party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Platform availability](https://vivaldi.com/download/) (First party)
- [Publisher or project history](https://virksomhet.brreg.no/nn/oppslag/enheter/912309975) (Third Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Vivaldi+browser) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
