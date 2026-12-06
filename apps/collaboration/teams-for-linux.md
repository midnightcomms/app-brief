---
title: Portal for Teams
slug: teams-for-linux
category: collaboration
summary: Unofficial Electron desktop wrapper for the Microsoft Teams web app.
vendor: Ismael Martinez and Teams for Linux contributors
website: https://github.com/IsmaelMartinez/teams-for-linux
updated: '2026-12-06'
updated_utc: '2026-12-06T21:25:10Z'
supported_os:
- name: Windows
  scope: Official desktop availability; executable evidence for this OS, if any, is stated separately.
  source: https://github.com/IsmaelMartinez/teams-for-linux/releases
  source_party: first-party
- name: macOS
  scope: Project ships macOS Intel and ARM DMGs; executable inside the bundle remains unverified.
  source: https://github.com/IsmaelMartinez/teams-for-linux/releases
  source_party: first-party
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/com.github.IsmaelMartinez.teams_for_linux
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    paths:
    - value: /Applications/teams-for-linux.app/
      role: Project-documented macOS app bundle; inner executable not established, context only
      source: https://github.com/IsmaelMartinez/teams-for-linux/blob/main/docs-site/docs/troubleshooting.md
      source_party: first-party
      detect: false
  Linux:
    processes:
    - value: teams-for-linux
      role: Reviewed Flathub launch process
      source: https://github.com/flathub/com.github.IsmaelMartinez.teams_for_linux/blob/master/com.github.IsmaelMartinez.teams_for_linux.yml
      source_party: third-party
    paths:
    - value: /app/teams-for-linux/teams-for-linux
      role: Reviewed Flathub launch executable image
      source: https://github.com/flathub/com.github.IsmaelMartinez.teams_for_linux/blob/master/com.github.IsmaelMartinez.teams_for_linux.yml
      source_party: third-party
    - value: ~/.var/app/com.github.IsmaelMartinez.teams_for_linux/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research:
- title: Web content can capture screenshots of the user's desktop without any consent via leaked
    ipcRenderer (missing sender authorization on desktop-capturer-get-sources)
  url: https://github.com/IsmaelMartinez/teams-for-linux/security/advisories/GHSA-3vg9-cwq9-p773
  published_utc: '2026-10-03'
  scope_note: First-party GHSA; affected 2.5.2–2.23.0, patched in 2.24.0. X11 screen capture requires
    attacker-controlled script in the Teams window. No known CVE ID; the reviewed Flatpak pins
    2.33.1.
- title: Page script in the Teams window can still reach the raw ipcRenderer after GHSA-3vg9-cwq9-p773,
    and the preload exposes config secrets; no permission or navigation handlers
  url: https://github.com/IsmaelMartinez/teams-for-linux/security/advisories/GHSA-58j7-22f8-6xqp
  published_utc: '2026-11-07'
  scope_note: First-party GHSA; affected 2.5.2–2.29.0, patched in 2.30.0. Some findings were code-review-only,
    one permission behavior was reproduced. No known CVE ID; the reviewed Flatpak pins 2.33.1.
---

# Portal for Teams

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=teams-for-linux). No exact current NVD CPE was returned for the reviewed Portal for Teams product search; similar names and dependencies are excluded.

## Application brief

Teams for Linux is an independent Electron client that embeds the Microsoft Teams web application and adds Linux tray and notification integration, screen sharing, multiple account profiles, WebAuthn, and optional Graph API features. It is not published or supported by Microsoft. The reviewed com.github.IsmaelMartinez.teams_for_linux Flathub manifest pins upstream v2.33.1 DEB packages for x86-64 and ARM64 and unpacks their opt/ and usr/ trees into /app. Its /app/bin/teams-for-linux shell launcher execs zypak-wrapper with the native Electron image /app/teams-for-linux/teams-for-linux. The Flatpak grants network, full home filesystem, all devices, audio, and PipeWire access. Upstream documents contextIsolation and Electron sandbox disabled in the Teams web window for DOM integration; later IPC defenses are therefore important. [Official product](https://github.com/IsmaelMartinez/teams-for-linux) (First party); [exact Flathub listing](https://flathub.org/apps/com.github.IsmaelMartinez.teams_for_linux) (Third party).

## Operating system support

- **Windows:** Official desktop availability; executable evidence for this OS, if any, is stated separately. [Source](https://github.com/IsmaelMartinez/teams-for-linux/releases) (first-party).
- **macOS:** Project ships macOS Intel and ARM DMGs; executable inside the bundle remains unverified. [Source](https://github.com/IsmaelMartinez/teams-for-linux/releases) (first-party).
- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/com.github.IsmaelMartinez.teams_for_linux) (third-party).

## Endpoint footprint

The independent project ships Mac Intel and ARM DMGs and [documents](https://github.com/IsmaelMartinez/teams-for-linux/blob/main/docs-site/docs/troubleshooting.md) `/Applications/teams-for-linux.app/` as a possible bundle location. Its documentation says these builds are ad-hoc signed and not notarized. The bundle directory is context only; no exact `Contents/MacOS` process was verified, and this app must not be conflated with the official Microsoft Teams client. (First party).

The reviewed [Flatpak manifest](https://github.com/flathub/com.github.IsmaelMartinez.teams_for_linux/blob/master/com.github.IsmaelMartinez.teams_for_linux.yml) declares `teams-for-linux` as its launch command. The Linux process inventory includes `teams-for-linux`, with executable path `/app/teams-for-linux/teams-for-linux`. The Flatpak per-app data and configuration root is `~/.var/app/com.github.IsmaelMartinez.teams_for_linux/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

The first-party configuration reference defaults app.url to https://teams.cloud.microsoft, and sign-in can contact login.microsoftonline.com, login.microsoft.com, login.live.com, or a tenant-specific federated identity provider. Teams media, files, calendar, Graph, CDN, and optional custom-host integrations can add destinations. A Teams domain seen from a generic browser is not this client; correlate traffic with /app/teams-for-linux/teams-for-linux, Flatpak ID, persistent profile under ~/.var/app/com.github.IsmaelMartinez.teams_for_linux/config/teams-for-linux/, and user session. App URL and extra auth hosts are configurable, so do not hard-code only one FQDN as comprehensive presence evidence.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **Ismael Martinez** [on the package listing](https://flathub.org/apps/com.github.IsmaelMartinez.teams_for_linux) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

This GPL-3.0 community project is maintained by Ismael Martinez and contributors. The official README explicitly states it is independent of Microsoft and provides its own icon and branding, though it displays the familiar Teams service context. The author and release artifacts establish publisher identity for the project, not Microsoft affiliation or a verified Flatpak code-signing certificate. No incorporated vendor, founding country, or Linux certificate subject was established. [History source](https://www.gitgenius.co/repos/IsmaelMartinez/teams-for-linux) (Third Party). [Flathub package and icon](https://flathub.org/apps/com.github.IsmaelMartinez.teams_for_linux) (Third party).

## Analyst notes

Exact Flathub command is teams-for-linux. Its manifest-created launcher invokes exec zypak-wrapper /app/teams-for-linux/teams-for-linux, so native process-image hunts should target the latter path. Version 2.33.1 is the reviewed manifest source; upstream 2.34.0 was a pre-release on December 5, 2026, so do not infer an installed update. The GitHub repository was created October 3, 2018 according to a third-party repository index; no incorporated company or project country was verified. NVD search found no exact Teams for Linux CPE or product CVE published in the six-month window. The two upstream GHSAs are tracked in recent research, not counted as CVEs. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Treat this as a third-party Microsoft 365 client with access to user identity, chats, meetings, files, camera, microphone, screen sharing, and possibly Graph API tokens. Review tenant authorization, data-processing and support responsibilities, Electron update cadence, extension/custom URL exposure, profile encryption, local logs, home/device grants, and media capture permission behavior. Two first-party advisories published in October and November 2026 describe IPC exposure and screen-capture/config-secret risks in older releases. They explicitly have no known CVE IDs. The reviewed v2.33.1 package is newer than the 2.24.0 and 2.30.0 patched versions, but verify the installed Flatpak revision and avoid treating a GitHub signed release commit as a code-signing certificate. Upstream says macOS builds use ad-hoc signatures and are not notarized; that statement does not establish the Linux Flatpak signer.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-06 through 2026-12-06 UTC; checked 2026-12-06T20:20:13Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [Web content can capture screenshots of the user's desktop without any consent via leaked ipcRenderer (missing sender authorization on desktop-capturer-get-sources)](https://github.com/IsmaelMartinez/teams-for-linux/security/advisories/GHSA-3vg9-cwq9-p773) (2026-10-03 UTC): First-party GHSA; affected 2.5.2–2.23.0, patched in 2.24.0. X11 screen capture requires attacker-controlled script in the Teams window. No known CVE ID; the reviewed Flatpak pins 2.33.1.
- [Page script in the Teams window can still reach the raw ipcRenderer after GHSA-3vg9-cwq9-p773, and the preload exposes config secrets; no permission or navigation handlers](https://github.com/IsmaelMartinez/teams-for-linux/security/advisories/GHSA-58j7-22f8-6xqp) (2026-11-07 UTC): First-party GHSA; affected 2.5.2–2.29.0, patched in 2.30.0. Some findings were code-review-only, one permission behavior was reproduced. No known CVE ID; the reviewed Flatpak pins 2.33.1.

## Sources

- [Portal for Teams Flathub package and icon](https://flathub.org/apps/com.github.IsmaelMartinez.teams_for_linux) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/com.github.IsmaelMartinez.teams_for_linux/blob/master/com.github.IsmaelMartinez.teams_for_linux.yml) (Third party)
- [Product-specific executable mapping](https://github.com/flathub/com.github.IsmaelMartinez.teams_for_linux/blob/master/com.github.IsmaelMartinez.teams_for_linux.yml) (Third Party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Platform availability](https://github.com/IsmaelMartinez/teams-for-linux/releases) (First party)
- [Publisher or project history](https://www.gitgenius.co/repos/IsmaelMartinez/teams-for-linux) (Third Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=teams-for-linux) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
