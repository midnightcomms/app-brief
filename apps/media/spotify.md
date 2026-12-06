---
title: Spotify
slug: spotify
category: media
summary: Music, podcast, and audiobook streaming client with account-based playback and offline content.
vendor: Spotify AB
website: https://www.spotify.com/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:15:19Z'
chart_aliases:
- source_type: windows
  source_id: 9NCBCSZSJRSB
  name: Spotify - Music and Podcasts
  identity_source: https://www.microsoft.com/en-us/p/spotify-music-and-podcasts/9ncbcszsjrsb
  corroboration_source: https://apps.microsoft.com/detail/9ncbcszsjrsb
  scope_note: The Store ID maps to the SpotifyAB.SpotifyMusic package family; this profile also covers separately installed desktop builds, whose paths differ.
supported_os:
- name: Windows
  scope: Windows 10 64-bit and Windows 11 desktop client; the Store package has its own install path.
  source: https://support.spotify.com/us/article/supported-devices-for-spotify/
  source_party: first-party
- name: macOS
  scope: macOS 13 or later desktop client; process and path observation below is scoped to a reported build.
  source: https://support.spotify.com/us/article/supported-devices-for-spotify/
  source_party: first-party
- name: Linux
  scope: Spotify supplies Snap and Debian packages but says Linux is not actively supported; the observed Flatpak is community packaged.
  source: https://www.spotify.com/sm-en/download/linux/
  source_party: first-party
- name: Android
  scope: Mobile client; not covered by these desktop endpoint indicators.
  source: https://support.spotify.com/us/article/supported-devices-for-spotify/
  source_party: first-party
- name: iOS
  scope: Mobile client; not covered by these desktop endpoint indicators.
  source: https://support.spotify.com/us/article/supported-devices-for-spotify/
  source_party: first-party
indicators:
  binaries:
  - value: Spotify.exe
    role: Windows desktop process observed in a signed standalone sample and in Store package reports
    source: https://www.freefixer.com/library/file/Spotify.exe-323637/
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\SpotifyAB.SpotifyMusic_
    role: Version-dependent Microsoft Store package directory prefix; not the standalone install path
    source: https://github.com/Intrinsec/WEF-handbook-appendix/blob/master/sysmon/sysmon-config.xml
    source_party: third-party
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: Spotify
      role: macOS desktop client executable observed in a Spotify Community crash report
      source: https://community.spotify.com/forum/en/discussion/7097869/macos-application-segmentation-fault
      source_party: third-party
    paths:
    - value: /Applications/Spotify.app/Contents/MacOS/Spotify
      role: macOS desktop executable path reported for version 1.2.70; verify the local package
      source: https://community.spotify.com/forum/en/discussion/7097869/macos-application-segmentation-fault
      source_party: third-party
  Linux:
    processes:
    - value: spotify
      role: Spotify client invoked by the com.spotify.Client Flatpak launcher
      source: https://github.com/flathub/com.spotify.Client/blob/a3afae117b3403923846053fac2bdfbc43a20a7d/spotify-bin
      source_party: third-party
    paths:
    - value: /app/extra/bin/spotify
      role: Client executable in the reviewed Flatpak build
      source: https://github.com/flathub/com.spotify.Client/blob/a3afae117b3403923846053fac2bdfbc43a20a7d/spotify-bin
      source_party: third-party
    - value: /app/bin/spotify
      role: Flatpak launcher script, distinct from the client executable
      source: https://github.com/flathub/com.spotify.Client/blob/a3afae117b3403923846053fac2bdfbc43a20a7d/com.spotify.Client.json
      source_party: third-party
recent_research:
- title: Free Spotify Premium hacks on social media are spreading infostealers
  url: https://www.malwarebytes.com/blog/news/2026/06/free-spotify-premium-hacks-on-social-media-are-spreading-infostealers
  published_utc: '2026-06-10'
  scope_note: Malwarebytes describes social videos promising Spotify Premium that led users to malicious scripts or downloads; this is brand abuse, not compromise of the official client.
---

# Spotify

## CPE and vulnerability identity

NVD CPE: **No current product CPE mapped**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Spotify). NVD returned only historical desktop CPE cpe:2.3:a:spotify:spotify:1.0.69.336:*:*:*:*:*:*:*, not a maintained family for current clients; Spotify Luigi is unrelated.

## Application brief

[Spotify](https://www.spotify.com/) is an account-based streaming client for music, podcasts, and audiobooks. The desktop client authenticates a user, retrieves catalog metadata and media, controls playback, and can cache offline content under eligible plans. The Microsoft Store edition is a package identity within the wider Spotify desktop product: `9NCBCSZSJRSB` maps to `SpotifyAB.SpotifyMusic`. Installation type matters because the Store package and standalone installer have different locations and update channels.

## Endpoint footprint

A [Windows sample record](https://www.freefixer.com/library/file/Spotify.exe-323637/) (Third party) identifies `Spotify.exe` version `1.3.6.1921`, signed by Spotify AB, with a standalone per-user install under `AppData\Roaming\Spotify`. A [Sysmon configuration](https://github.com/Intrinsec/WEF-handbook-appendix/blob/master/sysmon/sysmon-config.xml) (Third party) documents the Store package prefix `C:\Program Files\WindowsApps\SpotifyAB.SpotifyMusic_`; the full directory changes with package version and architecture. Validate the observed path and Store package identity before attributing `Spotify.exe`.

The [pinned Flathub manifest](https://github.com/flathub/com.spotify.Client/blob/a3afae117b3403923846053fac2bdfbc43a20a7d/com.spotify.Client.json) (Third party) installs a launcher at `/app/bin/spotify`. Its [launcher script](https://github.com/flathub/com.spotify.Client/blob/a3afae117b3403923846053fac2bdfbc43a20a7d/spotify-bin) invokes the actual client at `/app/extra/bin/spotify`. These paths describe this Flatpak packaging, not Spotify's Snap or Debian packages. The package grants network and audio access and read-only access to the user's music and pictures directories, which matters for Linux intake. A [macOS crash report for Spotify 1.2.70](https://community.spotify.com/forum/en/discussion/7097869/macos-application-segmentation-fault) (Third party) identifies the `Spotify` image at `/Applications/Spotify.app/Contents/MacOS/Spotify`. Confirm the installed build and code signature before applying the Mac image or path searches.

## Operating system support

[Spotify's requirements](https://support.spotify.com/us/article/supported-devices-for-spotify/) (First party) cover Windows, macOS, Android, and iOS. Its [Linux download page](https://www.spotify.com/sm-en/download/linux/) (First party) supplies Snap and Debian instructions while expressly saying Linux is not an actively supported platform. The Flathub package is community maintained; record its app ID `com.spotify.Client` and package source when investigating Linux use.

## Network telemetry

The client needs network access for authentication, catalog data, media, and updates, but no stable process-specific destination set was verified in this review. The generated network searches therefore pivot from the identified process to observed connections rather than match the homepage or all Spotify owned domains. Confirm domain, SNI, certificate, process lineage, account, and timing before classifying a connection. The [Linux installation page](https://www.spotify.com/sm-en/download/linux/) identifies `repository.spotify.com` as an APT package source, not a reliable runtime destination.

## Signing certificates

The [standalone Windows sample](https://www.freefixer.com/library/file/Spotify.exe-323637/) (Third party) reports signer **Spotify AB**, issuer DigiCert Trusted G4 Code Signing RSA4096 SHA384 2021 CA1, and certificate serial `07254ffc49ecc010b316ee4cac418635`. That page provides a file hash, not a certificate fingerprint, so no full certificate record is emitted. The signer observation must not be assumed for every Store or future build; validate the installed file's Authenticode chain and hash.

## Company and iconography

[Spotify's timeline](https://newsroom.spotify.com/spotify-timeline/) (First party) dates the founding to April 2006 and names Daniel Ek and Martin Lorentzon. The [Spotify AB LEI record](https://lei.bloomberg.com/leis/view/5493004INDUJX1TDHI57) (Third party) places the named publisher in Sweden and records its legal creation in May 2006. This brief's country of origin refers to Spotify AB, not the parent company's separate incorporation jurisdiction. [Spotify's brand asset page](https://newsroom.spotify.com/media-kit/logo-and-brand-assets/) (First party) identifies the green, black, and white logo variants; use that source to verify current iconography rather than copying an unverified icon.

## Analyst notes

Spotify use can be benign on a personal or approved endpoint. Check package identity, user, installation owner, update channel, signer, and observed behavior. A copied `Spotify.exe` name or a connection to a music service does not establish a legitimate installation. The recent infostealer report concerns unauthorized Premium offers and malicious instructions, so separate brand impersonation from official client behavior.

## TPRM intake considerations

**Potential risk.** The client handles employee accounts, media preferences, playback history, and cached content. Personal subscriptions and advertising flows may create privacy and acceptable-use issues on managed devices. Community Linux packaging adds a separate supply-chain and update dependency.

**Questions and evidence to request.**

- Identify the business owner, intended users, approved edition, package source, and whether personal accounts or paid subscriptions are allowed on corporate devices.
- Review the applicable privacy notice, data categories, retention, regional processing, subprocessors, and employee notice requirements for account and listening data.
- Confirm installation rights, Store versus standalone versus Linux update channel, patch cadence, package verification, and removal procedure. For Flatpak, assess the manifest's network, audio, and read-only local file permissions.
- Obtain current incident contact, vulnerability disclosure path, and evidence that offboarding clears tokens and cached content from managed endpoints.

## CVEs published in the past six months

**NVD count: not established.** No current product CPE was mapped for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [Free Spotify Premium hacks on social media are spreading infostealers](https://www.malwarebytes.com/blog/news/2026/06/free-spotify-premium-hacks-on-social-media-are-spreading-infostealers) — 2026-06-10 UTC. Malwarebytes describes social videos promising Spotify Premium that led users to malicious scripts or downloads; the story concerns brand abuse, not a compromised official client.

## Sources

- [Spotify desktop and mobile requirements](https://support.spotify.com/us/article/supported-devices-for-spotify/) (First party)
- [Spotify for Linux installation and support status](https://www.spotify.com/sm-en/download/linux/) (First party)
- [Spotify company timeline](https://newsroom.spotify.com/spotify-timeline/) (First party)
- [Spotify logo and brand assets](https://newsroom.spotify.com/media-kit/logo-and-brand-assets/) (First party)
- [Spotify AB LEI](https://lei.bloomberg.com/leis/view/5493004INDUJX1TDHI57) (Third party)
- [Microsoft Store package identity](https://learn.microsoft.com/en-us/answers/questions/4335844/windows-10-app-update-mystery) (Third party user report)
- [Windows Store path observation](https://github.com/Intrinsec/WEF-handbook-appendix/blob/master/sysmon/sysmon-config.xml) (Third party)
- [Spotify.exe sample and signer](https://www.freefixer.com/library/file/Spotify.exe-323637/) (Third party)
- [Pinned Flathub manifest](https://github.com/flathub/com.spotify.Client/blob/a3afae117b3403923846053fac2bdfbc43a20a7d/com.spotify.Client.json) (Third party)
- [Pinned Flathub launcher](https://github.com/flathub/com.spotify.Client/blob/a3afae117b3403923846053fac2bdfbc43a20a7d/spotify-bin) (Third party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Spotify) (Third party)
- [Malwarebytes brand abuse report](https://www.malwarebytes.com/blog/news/2026/06/free-spotify-premium-hacks-on-social-media-are-spreading-infostealers) (Third party)
