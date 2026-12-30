---
title: MuseScore 3
slug: musescore-3
category: music
summary: Legacy desktop music-notation editor for composing, editing, playing back, and exporting scores.
vendor: MuseScore BVBA
website: https://musescore.org/
updated: '2026-12-30'
updated_utc: '2026-12-30T00:03:13Z'
supported_os:
- name: Windows
  scope: Exact ranked Microsoft Store item 9P0CNR9RWZSX targets Windows.Desktop and remains the older MuseScore 3 line. Its package-family path is catalog-derived; verify installed executable and version.
  source: https://displaycatalog.mp.microsoft.com/v7.0/products/9P0CNR9RWZSX?market=US&languages=en-US
  source_party: third-party
- name: macOS
  scope: Vendor distributed MuseScore 3 separately for Mac; this brief's process and path selector is Windows-only.
  source: https://musescore.org/en/handbook/3/command-line-options
  source_party: first-party
- name: Linux
  scope: Vendor distributed MuseScore 3 separately for Linux; this brief's process and path selector is Windows-only.
  source: https://musescore.org/en/handbook/3/command-line-options
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: MuseScore3.exe
    role: MuseScore 3 Windows notation-editor process documented by vendor handbook and discussed for the exact Store item
    source: https://musescore.org/en/handbook/3/command-line-options
    source_party: first-party
  paths:
  - value: C:\Program Files\MuseScore 3\bin\MuseScore3.exe
    role: Vendor-documented conventional WinGet installation image; this is not an observed Microsoft Store package path.
    source: https://musescore.org/en/print/book/export/html/278606
    source_party: first-party
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes: []
    paths: []
  Linux:
    processes: []
    paths: []
recent_research: []
chart_aliases:
- source_type: windows
  source_id: 9P0CNR9RWZSX
  name: MuseScore 3
  identity_source: https://www.microsoft.com/en-mt/p/musescore-3/9p0cnr9rwzsx
  corroboration_source: https://musescore.org/en/print/book/export/html/278606
  scope_note: The exact ranked Microsoft Store item is the legacy MuseScore 3 package published by MuseScore BVBA. The vendor documents MuseScore3.exe at C:\Program Files\MuseScore 3\bin\MuseScore3.exe for the separate conventional WinGet package, and explicitly says the same Store ID installs an outdated sandboxed 3.3.4 build. The active path guard therefore covers the conventional installation only; the Store package executable and full path are not independently measured. Confirm channel, package family, image path, version, and signature before Store-specific attribution.
---

# MuseScore 3

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=MuseScore%203). Live NVD keyword search returned no exact MuseScore 3 product CPE on 2026-12-30; do not merge legacy Store build with MuseScore Studio 4.

## Application brief

[MuseScore 3](https://musescore.org/en/handbook/3/command-line-options) is the older open-source desktop notation editor used to create, arrange, play back, print, and export sheet music. Its `MuseScore3.exe` executable opens native score files and can export formats such as PDF, MIDI, audio, and MusicXML. This card concerns application presence and operations; a score file alone does not establish that this Store package was installed. The current MuseScore Studio 4 product has a separate executable and release channel.

The ranked [Microsoft Store item 9P0CNR9RWZSX](https://www.microsoft.com/en-us/p/musescore-3/9p0cnr9rwzsx) is **MuseScore 3** by **MuseScore BVBA**. The live [catalog record](https://displaycatalog.mp.microsoft.com/v7.0/products/9P0CNR9RWZSX?market=US&languages=en-US) names package family `64051MuseScoreBVBA.MuseScoreNotationSoftware_pz631wrhsw9tj`. A [MuseScore maintainer discussion](https://github.com/musescore/MuseScore/issues/27994) identifies the exact Store ID and says that its package stayed on the 3.3.4 line, while newer MuseScore Studio versions are distributed separately. Do not merge this item with `MuseScore Studio` or a third-party score viewer.

## Operating system support

MuseScore 3's [vendor handbook](https://musescore.org/en/handbook/3/command-line-options) documents **Windows, macOS, and Linux** command-line forms. The ranked Store item and generated endpoint indicator cover **Windows** only. The Mac and Linux distributions may have different app bundles, executables, or package paths, and MuseScore Studio 4 is a different major release.

## Endpoint footprint

The [vendor's MuseScore 3 installation guide](https://musescore.org/en/print/book/export/html/278606) documents `MuseScore3.exe` at `C:\Program Files\MuseScore 3\bin\MuseScore3.exe` for the **conventional WinGet package**. The same guide separately calls out the exact ranked Microsoft Store ID and says it installs an older sandboxed build. The active process hunt combines the conventional executable name and full image path. The Store family `64051MuseScoreBVBA.MuseScoreNotationSoftware_pz631wrhsw9tj` comes from the [Microsoft catalog](https://displaycatalog.mp.microsoft.com/v7.0/products/9P0CNR9RWZSX?market=US&languages=en-US), but a current Store executable and full installation path were not independently measured; a conventional-path hit must not be labeled a Store install. The Mac and Linux distributions are documented, but their exact MuseScore 3 process names and installed image paths remain research gaps here; neither OS has an active selector in this brief.

## Network telemetry

The desktop editor can run locally for score creation and playback. Online account use, score sharing, update checks, or sound downloads may produce service traffic, but no verified app-exclusive hostname or fixed connection pattern was established for this older Store build. Review guarded process activity with browser/proxy logs and user account context rather than treating a visit to a MuseScore site as installation proof.

## Signing certificates

The [Microsoft catalog](https://displaycatalog.mp.microsoft.com/v7.0/products/9P0CNR9RWZSX?market=US&languages=en-US) lists package publisher DN `CN=DEF3DEFA-A62A-42FA-8D21-69112980101A` and display publisher **MuseScore BVBA**. That DN is Store package identity metadata, not a sampled leaf Authenticode certificate or current file-signing thumbprint. Validate the installed package and binary signature before adding signer hunts.

## Company and iconography

The exact Store item uses the historical **MuseScore BVBA** publisher. [Muse Group's company update](https://www.mu.se/posts/i125mfl9s1-muse-group-opens-its-headquarters-in-lim) says MuseScore BVBA moved from **Belgium** to Cyprus as part of corporate consolidation begun in 2021; that history should not be confused with the current Muse Group entity or the origin of a particular Store binary. An exact founding year for MuseScore BVBA was not established in reviewed sources. The Store and vendor handbook use MuseScore's score/music-note visual branding, which can help recognize the UI but cannot authenticate a program.

## Analyst notes

The Store package is old compared with MuseScore Studio 4, so version and update-channel review are important. Distinguish package presence from usage: inspect the guarded process, score-file open/export events, user session, and any external uploads. A generic `MuseScore3.exe` name is shared by direct installations. The package-prefix selector is an identity-derived lead that should be tested against a current managed host.

## TPRM intake considerations

**Potential risk.** Local scores can contain unreleased creative work, licensing data, education records, or project metadata. Optional sharing and external sounds/plugins can change data flows and supply-chain exposure. The Store line's older version may receive updates at a different cadence from the current product.

**Questions and evidence to request.** Confirm the approved version and source, patch support for the Store build, signed installer/package verification, permitted plugins and sound assets, account and upload controls, retention of shared scores, licensing rights, managed-device deployment, and offboarding of accounts and local files. Review whether the organization actually needs the legacy major version.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-30 through 2026-12-30 UTC; checked 2026-12-30T00:02:55Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No dated threat-intelligence, malware, or security research story from the past six months was verified for the exact MuseScore 3 Store application. Coverage of MuseScore Studio 4, the score-sharing service, or unrelated music software is a separate scope.

## Sources

- [Microsoft Store catalog item 9P0CNR9RWZSX](https://displaycatalog.mp.microsoft.com/v7.0/products/9P0CNR9RWZSX?market=US&languages=en-US) (Third party; exact title, publisher, package identity, Windows.Desktop; reviewed 2026-12-30 UTC)
- [MuseScore 3 command-line handbook](https://musescore.org/en/handbook/3/command-line-options) (First party; Windows executable and supported desktop platforms; reviewed 2026-12-30 UTC)
- [MuseScore 3 installation guide](https://musescore.org/en/print/book/export/html/278606) (First party; conventional WinGet image path, separate Store ID and sandboxed channel, Mac and Linux distribution; reviewed 2026-12-30 UTC)
- [MuseScore issue 27994](https://github.com/musescore/MuseScore/issues/27994) (Mixed first/third party; exact Store ID, historical 3.3.4 line and WindowsApps process discussion; reviewed 2026-12-30 UTC)
- [Muse Group corporate update](https://www.mu.se/posts/i125mfl9s1-muse-group-opens-its-headquarters-in-lim) (First party; legacy Belgian publisher context; reviewed 2026-12-30 UTC)
