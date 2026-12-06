---
title: GPU Screen Recorder
slug: gpu-screen-recorder
category: media
summary: Linux GPU-based desktop, game, audio, webcam, and instant-replay recorder.
vendor: dec05eba
website: https://git.dec05eba.com/gpu-screen-recorder/about/
updated: '2026-12-06'
updated_utc: '2026-12-06T20:20:13Z'
supported_os:
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/com.dec05eba.gpu_screen_recorder
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: gpu-screen-recorder-gtk
      role: Reviewed Flathub launch process
      source: https://github.com/flathub/com.dec05eba.gpu_screen_recorder/blob/master/com.dec05eba.gpu_screen_recorder.yml
      source_party: third-party
    - source_party: third-party
      value: gpu-screen-recorder
      detect: true
      source: https://github.com/flathub/com.dec05eba.gpu_screen_recorder/blob/master/com.dec05eba.gpu_screen_recorder.yml
      role: Distinct native capture engine; packaged CLI can be launched directly.
    - source_party: third-party
      value: gsr-ui
      detect: true
      source: https://github.com/flathub/com.dec05eba.gpu_screen_recorder/blob/master/com.dec05eba.gpu_screen_recorder.yml
      role: Distinct packaged ShadowPlay-style UI binary.
    - source_party: third-party
      value: gsr-global-hotkeys
      detect: true
      source: https://github.com/flathub/com.dec05eba.gpu_screen_recorder/blob/master/com.dec05eba.gpu_screen_recorder.yml
      role: Packaged global-hotkeys helper for recorder controls.
    - source_party: third-party
      value: gsr-game-tracker
      detect: true
      source: https://github.com/flathub/com.dec05eba.gpu_screen_recorder/blob/master/com.dec05eba.gpu_screen_recorder.yml
      role: Packaged game-tracking helper.
    - source_party: third-party
      value: gsr-wayland-bridge
      detect: true
      source: https://github.com/flathub/com.dec05eba.gpu_screen_recorder/blob/master/com.dec05eba.gpu_screen_recorder.yml
      role: Packaged Wayland bridge helper.
    - source_party: third-party
      value: gsr-kms-server
      detect: true
      source: https://github.com/flathub/com.dec05eba.gpu_screen_recorder/blob/master/com.dec05eba.gpu_screen_recorder.yml
      role: Packaged KMS capture server helper; inspect privileges and parent process.
    - source_party: third-party
      value: kms-server-proxy
      detect: false
      source: https://github.com/flathub/com.dec05eba.gpu_screen_recorder/blob/master/com.dec05eba.gpu_screen_recorder.yml
      role: Packaged KMS proxy, but generic name; use full package path or Flatpak ID.
    paths:
    - value: /app/bin/gpu-screen-recorder-gtk
      role: Reviewed Flathub launch executable image
      source: https://github.com/flathub/com.dec05eba.gpu_screen_recorder/blob/master/com.dec05eba.gpu_screen_recorder.yml
      source_party: third-party
    - source_party: third-party
      value: /app/bin/gpu-screen-recorder
      detect: true
      source: https://github.com/flathub/com.dec05eba.gpu_screen_recorder/blob/master/com.dec05eba.gpu_screen_recorder.yml
      role: Native executable installed by the reviewed Flatpak build.
    - source_party: third-party
      value: /app/bin/gsr-ui
      detect: true
      source: https://github.com/flathub/com.dec05eba.gpu_screen_recorder/blob/master/com.dec05eba.gpu_screen_recorder.yml
      role: Native executable installed by the reviewed Flatpak build.
    - source_party: third-party
      value: /app/bin/gsr-global-hotkeys
      detect: true
      source: https://github.com/flathub/com.dec05eba.gpu_screen_recorder/blob/master/com.dec05eba.gpu_screen_recorder.yml
      role: Native executable installed by the reviewed Flatpak build.
    - source_party: third-party
      value: /app/bin/gsr-game-tracker
      detect: true
      source: https://github.com/flathub/com.dec05eba.gpu_screen_recorder/blob/master/com.dec05eba.gpu_screen_recorder.yml
      role: Native executable installed by the reviewed Flatpak build.
    - source_party: third-party
      value: /app/bin/gsr-wayland-bridge
      detect: true
      source: https://github.com/flathub/com.dec05eba.gpu_screen_recorder/blob/master/com.dec05eba.gpu_screen_recorder.yml
      role: Native executable installed by the reviewed Flatpak build.
    - source_party: third-party
      value: /app/bin/gsr-kms-server
      detect: true
      source: https://github.com/flathub/com.dec05eba.gpu_screen_recorder/blob/master/com.dec05eba.gpu_screen_recorder.yml
      role: Native executable installed by the reviewed Flatpak build.
    - source_party: third-party
      value: /app/bin/kms-server-proxy
      detect: false
      source: https://github.com/flathub/com.dec05eba.gpu_screen_recorder/blob/master/com.dec05eba.gpu_screen_recorder.yml
      role: Native executable installed by the reviewed Flatpak build.
    - value: ~/.var/app/com.dec05eba.gpu_screen_recorder/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# GPU Screen Recorder

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=GPU+Screen+Recorder). No exact current NVD CPE was returned for the reviewed GPU Screen Recorder product search; similar names and dependencies are excluded. No exact NVD CPE or published CVE was returned for dec05eba GPU Screen Recorder. Do not substitute unrelated screen recorders or bundled FFmpeg/GPU-driver CVEs without version and impact evidence.

## Application brief

GPU Screen Recorder captures X11/Wayland displays or windows, game video, audio, and optional webcam input using GPU-assisted encoding. It can record locally, keep an instant-replay buffer, or live-stream to a user-selected endpoint; the first-party CLI also supports screenshots. The exact com.dec05eba.gpu_screen_recorder Flatpak contains native /app/bin/gpu-screen-recorder-gtk as its desktop command and /app/bin/gpu-screen-recorder as its capture engine. It additionally installs /app/bin/gsr-ui, dedicated hotkey/game/Wayland bridge helpers, and KMS helper components. The package is Linux-specific; an unrelated Windows port must not be assigned to this upstream product. [Official product](https://git.dec05eba.com/gpu-screen-recorder/about/) (First party); [exact Flathub listing](https://flathub.org/apps/com.dec05eba.gpu_screen_recorder) (Third party).

## Operating system support

- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/com.dec05eba.gpu_screen_recorder) (third-party).

## Endpoint footprint

The reviewed [Flatpak manifest](https://github.com/flathub/com.dec05eba.gpu_screen_recorder/blob/master/com.dec05eba.gpu_screen_recorder.yml) declares `gpu-screen-recorder-gtk` as its launch command. The Linux process inventory includes `gpu-screen-recorder-gtk`, with executable path `/app/bin/gpu-screen-recorder-gtk`. The Flatpak per-app data and configuration root is `~/.var/app/com.dec05eba.gpu_screen_recorder/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

Local recording and replay do not require a publisher cloud endpoint. The reviewed Flatpak grants network access so the user can live-stream through FFmpeg-supported protocols such as RTMP or WHIP to a chosen service; the destination and any stream key are user-configured. Do not convert Twitch, YouTube, or generic FFmpeg traffic into a fixed GPU Screen Recorder presence indicator. Correlate the exact recorder binary/Flatpak ID, recording command line, output file or stream URI, and child helper process. Avoid logging stream keys from command lines into broadly readable reports.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **dec05eba** [on the package listing](https://flathub.org/apps/com.dec05eba.gpu_screen_recorder) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

GPU Screen Recorder is an independent open-source project credited to dec05eba and contributors. A public mirror of dec05eba-authored commits records project activity in 2020; its upstream documentation and exact Flathub page display the product name and recording icon. The Flathub packaging repository existed by October 2022. No incorporated publisher, verified exact founding date, or country of origin was found. The project is separate from NVIDIA ShadowPlay despite a functional comparison, and iconography is not signer evidence. [History source](https://git.polynom.me/PapaTutuWawa/gpu-screen-recorder/commit/e223556b5d) (Third Party). [Flathub package and icon](https://flathub.org/apps/com.dec05eba.gpu_screen_recorder) (Third party).

## Analyst notes

The upstream author uses the handle dec05eba; a legal company and national origin were not established. A public mirror of dec05eba-authored Git history dates the project name and README to March–June 2020. This establishes activity by 2020, not an incorporation or exact founding date; Flathub distribution began in October 2022. The reviewed Flatpak AppStream version is 7.0.0. The manifest explicitly installs the listed native binaries; generic host GPU drivers, PipeWire, FFmpeg, and display-server processes are not application-presence indicators. No verified code-signing certificate was established for the Linux Flatpak. NVD exact GPU Screen Recorder CPE/CVE searches returned zero product records in the six-month window; dependency CVEs require separate build-specific impact review. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Screen, window, webcam, microphone, and desktop-audio capture can expose credentials, meetings, regulated data, and private notifications. Define approved capture targets, hotkeys, replay-buffer length, retention, output directory, cloud upload, and stream-key handling. The Flatpak grants host filesystem, all devices, PipeWire, audio, X11/Wayland, and selected desktop D-Bus interfaces, including access to active-window titles. Assess KMS/helper privilege and patched driver dependencies, especially FFmpeg and GPU codecs. Require an explicit owner for incident response when recordings are produced or streamed.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-06 through 2026-12-06 UTC; checked 2026-12-06T20:20:13Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence, security, or malware research story from the reviewed six-month window was verified. This is a research disposition, not a safety verdict.

## Sources

- [GPU Screen Recorder Flathub package and icon](https://flathub.org/apps/com.dec05eba.gpu_screen_recorder) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/com.dec05eba.gpu_screen_recorder/blob/master/com.dec05eba.gpu_screen_recorder.yml) (Third party)
- [Product-specific executable mapping](https://github.com/flathub/com.dec05eba.gpu_screen_recorder/blob/master/com.dec05eba.gpu_screen_recorder.yml) (Third Party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Platform availability](https://git.dec05eba.com/gpu-screen-recorder/about/) (First party)
- [Publisher or project history](https://git.polynom.me/PapaTutuWawa/gpu-screen-recorder/commit/e223556b5d) (Third Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=GPU+Screen+Recorder) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
