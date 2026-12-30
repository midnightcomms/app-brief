---
title: Screenpresso
slug: screenpresso
category: productivity
summary: Windows screen capture and video recording client with editing, annotation, and sharing workflows.
vendor: Learnpulse SAS
website: https://www.en.screenpresso.com/
updated: '2026-12-29'
updated_utc: '2026-12-29T23:52:00Z'
supported_os:
- name: Windows
  scope: Microsoft Store item 9N3GRQTX1QPF and separate vendor EXE, MSI, and MSIX distributions; the detected Program Files path is for a conventional installer, not a measured Store package.
  source: https://www.en.screenpresso.com/support/deployment/
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: Screenpresso.exe
    role: Main Windows client executable documented in vendor installation and startup instructions.
    source: https://www.en.screenpresso.com/support/does-not-start-with-windows/
    source_party: first-party
  paths:
  - value: C:\Program Files\Learnpulse\Screenpresso\Screenpresso.exe
    role: Conventional all-users Windows installer image path; Store MSIX path must be collected independently.
    source: https://www.en.screenpresso.com/support/does-not-start-with-windows/
    source_party: first-party
  domains: []
  certificates: []
recent_research: []
chart_aliases:
- source_type: windows
  source_id: 9N3GRQTX1QPF
  name: Screenpresso
  identity_source: https://www.microsoft.com/de-de/p/screenpresso/9n3grqtx1qpf
  corroboration_source: https://www.en.screenpresso.com/support/deployment/
  scope_note: The vendor documents Screenpresso's Microsoft Store channel and separate EXE, MSI, and MSIX channels. The sourced Screenpresso.exe Program Files path is from its conventional all-users installer; the Store package family is Learnpulse.84085011C492_1kbmp61ey3egr, but its exact executable and installed path were not measured. Confirm package, channel, version, and signature before attributing a process hit to the Store build.
---

# Screenpresso

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Screenpresso). No Learnpulse Screenpresso application CPE was returned. A name-matching 2026 CVE concerns FFmpeg's Screenpresso-format decoder, not a verified vulnerability in this client.

## Application brief

[Screenpresso](https://www.en.screenpresso.com/features/) captures screen regions and scrolling pages, records HD video, annotates images, edits clips, and publishes captures to external services. Its workspace can store screenshots, video, documents, and sharing history. The publisher [documents distinct Windows deployment channels](https://www.en.screenpresso.com/support/deployment/): Microsoft Store, vendor MSIX bundle, MSI, EXE installer, and portable EXE. Package identity, sandbox behavior, user-data location, and update path vary by channel. The current [Microsoft catalog record](https://displaycatalog.mp.microsoft.com/v7.0/products/9N3GRQTX1QPF?market=US&languages=en-US) names package family `Learnpulse.84085011C492_1kbmp61ey3egr` and publisher Learnpulse.

## Operating system support

The reviewed product is **Windows** desktop software. The [publisher's download page](https://www.en.screenpresso.com/download/) explicitly says macOS, iOS, and Android are unsupported. A Chrome extension is an integration with the Windows desktop app, not evidence of a macOS or Linux client.

## Endpoint footprint

The publisher's [startup instructions](https://www.en.screenpresso.com/support/does-not-start-with-windows/) give `Screenpresso.exe` at `C:\Program Files\Learnpulse\Screenpresso\Screenpresso.exe` for all-users conventional installation and `C:\Users\<user>\AppData\Local\Learnpulse\Screenpresso\Screenpresso.exe` for per-user installation. The [deployment guide](https://www.en.screenpresso.com/support/deployment/) also describes portable execution from an arbitrary folder, `%AppData%\Learnpulse\Screenpresso` settings, and a Store package normally under `%ProgramFiles%\WindowsApps\<PackageFullName>`. The active detection intentionally guards the all-users executable path; other channels require a validated, channel-specific selector. A Store inventory hit is stronger Store-installation evidence than a conventional process path alone.

## Network telemetry

The [feature tour](https://www.en.screenpresso.com/features/) describes publishing images and videos to many third-party destinations. The [deployment guide](https://www.en.screenpresso.com/support/deployment/) says optional FFmpeg and ADB binaries can be downloaded when requested; Store and MSIX channels handle download storage differently. No destination hostname was verified as exclusive to this client, so no network-domain detector is active. Correlate external uploads with the guarded process, account, sharing configuration, and destination.

## Signing certificates

A [third-party record for the historical updater](https://www.freefixer.com/library/file/ScreenpressoUpd.exe-297362/) reports signer name **Learnpulse** for `ScreenpressoUpd.exe`, with a Thawte code-signing issuer. This is evidence for that older updater sample, not the current Screenpresso.exe or Store MSIX. The current leaf subject, serial, fingerprint, and expiry are unverified; collect local Authenticode and AppX signature evidence before signer-only queries are used.

## Company and iconography

The [publisher's company page](https://www.en.screenpresso.com/fr/a-propos/) says Learnpulse SAS was created in **2012**, gives its registered address in **Toulouse, France**, and names Jean-Christophe Baey and Benoist Jamin as co-founders. The Store record uses Learnpulse as publisher. Screenpresso's capture-oriented logo and name appear on its official site and Store card, but artwork is not a reliable binary identity check.

## Analyst notes

Treat screen capture, recording, edit, and sharing events separately. Captures can include credentials, confidential applications, and personal data, while destination selection depends on user configuration. The all-users process/path detector covers only one installation mode; absence of that hit does not rule out a per-user, portable, Store, or vendor MSIX installation.

## TPRM intake considerations

**Potential risk.** Screen and microphone capture can collect sensitive content. Sharing integrations and custom after-capture actions can export files or invoke programs; optional downloaded media components add a separate update surface.

**Questions and evidence to request.** Confirm approved distribution channel, signer, update cadence, capture storage and retention, encryption and access control, sharing integrations and third-party processors, microphone and browser-extension permissions, optional component provenance, incident notification, data deletion, and whether administrators can restrict upload destinations and custom actions.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-29 through 2026-12-29 UTC; checked 2026-12-29T23:52:00Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month security story was verified as specifically assessing the current Learnpulse Screenpresso client. FFmpeg decoder advisories must not be treated as app advisories without a component and version match.

## Sources

- [Screenpresso feature tour](https://www.en.screenpresso.com/features/) (First party; capture, editing, and sharing features; GET reviewed 2026-12-29 UTC)
- [Screenpresso deployment guide](https://www.en.screenpresso.com/support/deployment/) (First party; package channels, data paths, optional components; GET reviewed 2026-12-29 UTC)
- [Screenpresso Windows startup instructions](https://www.en.screenpresso.com/support/does-not-start-with-windows/) (First party; exact executable and all-users/per-user paths; GET reviewed 2026-12-29 UTC)
- [Screenpresso download page](https://www.en.screenpresso.com/download/) (First party; OS scope; GET reviewed 2026-12-29 UTC)
- [Learnpulse company page](https://www.en.screenpresso.com/fr/a-propos/) (First party; company origin, location, founders; GET reviewed 2026-12-29 UTC)
- [Microsoft catalog record](https://displaycatalog.mp.microsoft.com/v7.0/products/9N3GRQTX1QPF?market=US&languages=en-US) (Third-party platform; Store publisher and package family; GET reviewed 2026-12-29 UTC)
- [Historical Screenpresso updater signature](https://www.freefixer.com/library/file/ScreenpressoUpd.exe-297362/) (Third party; signer name and updater-only scope; GET reviewed 2026-12-29 UTC)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Screenpresso) (Third party; zero matching product CPEs; GET reviewed 2026-12-29 UTC)
- [NVD CVE keyword search](https://services.nvd.nist.gov/rest/json/cves/2.0?keywordSearch=Screenpresso) (Third party; one ambiguous name match excluded; GET reviewed 2026-12-29 UTC)
