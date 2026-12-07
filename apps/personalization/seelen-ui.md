---
title: Seelen UI
slug: seelen-ui
category: personalization
summary: Windows desktop customization layer with a taskbar, launcher, dock, and programmable widgets.
vendor: Seelen Inc
website: https://seelen.io/apps/seelen-ui
chart_aliases:
- source_type: windows
  source_id: 9P67C2D4T9FB
  name: Seelen UI
  identity_source: https://www.microsoft.com/en-us/p/seelen-ui/9p67c2d4t9fb
  corroboration_source: https://seelen.io/de/apps/seelen-ui/releases/v1.0.0
  scope_note: First-party release links the exact Store ID. Official Appx manifest names seelen-ui.exe;
    an MSIX issue log shows it inside Seelen.SeelenUI_ WindowsApps. The direct EXE installer is separate.
updated: '2026-12-07'
updated_utc: '2026-12-07T04:00:48Z'
supported_os:
- name: Windows
  scope: Windows 10/11 desktop application, including Microsoft Store, signed MSIX, and separate EXE distribution
    channels.
  source: https://github.com/eythaann/Seelen-UI/blob/master/README.md
  source_party: first-party
indicators:
  binaries:
  - value: seelen-ui.exe
    role: Main Windows full-trust application declared in the official Appx manifest and observed in the
      Store/MSIX package.
    source: https://github.com/eythaann/Seelen-UI/blob/master/src/templates/AppxManifest.xml
    source_party: first-party
  - value: slu-service.exe
    role: Companion service reported in a winget MSIX user issue; exact Store-package path was not verified.
    source: https://github.com/eythaann/Seelen-UI/issues/1716
    source_party: third-party
    detect: false
  paths:
  - value: C:\Program Files\WindowsApps\Seelen.SeelenUI_
    role: Store/MSIX package prefix observed with seelen-ui.exe at version 2.3.10.
    source: https://github.com/eythaann/Seelen-UI/issues/1062
    source_party: third-party
  domains: []
  certificates: []
windows_process_path_guard: true
recent_research: []
---

# Seelen UI

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Seelen%20UI). No exact NVD CPE was established for the Seelen UI Windows Store/MSIX package; similarly named UI frameworks are excluded.

## Application brief

[Seelen UI](https://github.com/eythaann/Seelen-UI/blob/master/README.md) replaces and augments Windows desktop surfaces with a customizable taskbar, dock, app launcher, window manager, and widgets. It runs as a full-trust desktop application using WebView2. The project offers a Microsoft Store app, a winget MSIX channel, and a separate EXE installer. The [publisher's release page](https://seelen.io/de/apps/seelen-ui/releases/v1.0.0) links Store product **9P67C2D4T9FB**.

## Endpoint footprint

The [official Appx manifest](https://github.com/eythaann/Seelen-UI/blob/master/src/templates/AppxManifest.xml) declares `seelen-ui.exe` as the `Windows.FullTrustApplication` for `Windows.Desktop`. A [product issue log](https://github.com/eythaann/Seelen-UI/issues/1062) records `C:\Program Files\WindowsApps\Seelen.SeelenUI_2.3.10.0_x64__p6yyn03m1894e\seelen-ui.exe` in an MSIX install. The executable path is version-specific; the hunt combines filename with `Seelen.SeelenUI_`. The same issue shows a user-level WindowsApps alias, which should not be confused with the installed image. A [2026 winget issue](https://github.com/eythaann/Seelen-UI/issues/1716) reports `slu-service.exe` running beside `seelen-ui.exe`, but the service's Store-package path is unverified, so it is context only. [Vendor troubleshooting](https://seelen.io/es/blog/known-issues) documents roaming app data at `%APPDATA%\com.seelen.seelen-ui` and local logs at `%LOCALAPPDATA%\com.seelen.seelen-ui\logs`; these are not treated as executable paths.

## Operating system support

**Windows**: Windows 10 and 11. The [Appx manifest](https://github.com/eythaann/Seelen-UI/blob/master/src/templates/AppxManifest.xml) targets `Windows.Desktop`; no product-specific macOS or Linux edition was established.

## Network telemetry

The [2025 MSIX log](https://github.com/eythaann/Seelen-UI/issues/1062) shows a local IPC listener on `127.0.0.1` with changing ephemeral ports; it is **not** an external service destination. Themes, widgets, and updates can create outbound traffic, but no unique fixed hostname was verified for the Store package. Inspect process-correlated connections and widget configuration before attributing traffic.

## Signing certificates

The [vendor README](https://github.com/eythaann/Seelen-UI/blob/master/README.md) says distribution packages are signed and that winget ships the same signed MSIX as the Store. Its [Appx manifest](https://github.com/eythaann/Seelen-UI/blob/master/src/templates/AppxManifest.xml) contains package publisher identity `CN=7E60225C-94CB-4B2E-B17F-0159A11074CB`; that is not a validated leaf signer for an installed executable. No leaf certificate subject, serial, or fingerprint was verified.

## Company and iconography

The [publisher's project history](https://seelen.io/blog/the-seelen-ui-story) says **Seelen Inc was founded in 2024** by Eythan D. Moreira. Its [privacy policy](https://seelen.io/cy/privacy-policy) describes the company as based in the EC but does not establish a specific country of incorporation. The [official project page](https://github.com/eythaann/Seelen-UI) is the reference for the current icon and brand. The 2024 founding date applies to Seelen Inc, not to an older underlying window-manager project.

## Analyst notes

Treat `seelen-ui.exe` from the guarded Store/MSIX path as application presence, not maliciousness. The generic file name outside that path can come from the direct installer, which is a distinct deployment channel. A [March 2026 researcher disclosure](https://sherer.io/2026/03/02/1483/) describes CVE-2026-30705 in third-party widget IPC for version 2.4.11; it predates this card's six-month CVE window and must not be counted as a current-window finding. Verify current widget controls and installed version.

## TPRM intake considerations

**Potential risk.** A desktop shell modifier can observe window state, start applications, load themes/widgets, and run background components. Third-party widgets and permissions are central review areas. **Intake evidence.** Request supported builds, least-privilege design, widget repository and code-review policy, software supply-chain controls, signed-update verification, data collection/telemetry terms, vulnerability response SLA, and controls for disabling unapproved widgets. Test behavior under enterprise endpoint security and multiple displays.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T03:42:04Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence or malware report published in the reviewed six-month window was verified. The March 2026 widget vulnerability is historical context above, outside the reporting window.

## Sources

- [Microsoft Store product 9P67C2D4T9FB](https://apps.microsoft.com/detail/9p67c2d4t9fb) (Third Party; exact Store identity)
- [Publisher release linking Store ID](https://seelen.io/de/apps/seelen-ui/releases/v1.0.0) (First Party)
- [Official project README and distribution channels](https://github.com/eythaann/Seelen-UI/blob/master/README.md) (First Party)
- [Official Appx manifest](https://github.com/eythaann/Seelen-UI/blob/master/src/templates/AppxManifest.xml) (First Party)
- [Observed MSIX executable path](https://github.com/eythaann/Seelen-UI/issues/1062) (Third Party)
- [Publisher history](https://seelen.io/blog/the-seelen-ui-story) (First Party)
- [Vendor application-data paths](https://seelen.io/es/blog/known-issues) (First Party)
- [Historical widget security research](https://sherer.io/2026/03/02/1483/) (Third Party)
