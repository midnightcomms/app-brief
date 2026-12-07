---
title: Chromium Web Browser
slug: chromium-web-browser
category: browsers
summary: Open-source web browser and application platform with extensions, profiles, and sandboxed
  renderers.
vendor: The Chromium Authors
website: https://www.chromium.org/
updated: '2026-12-07'
updated_utc: '2026-12-07T01:02:06Z'
supported_os:
- name: Windows
  scope: Official desktop availability; no executable path for this OS was reviewed here.
  source: https://www.chromium.org/getting-involved/download-chromium/
  source_party: first-party
- name: macOS
  scope: Official desktop build; the Mac process and Applications-path evidence is listed below.
  source: https://www.chromium.org/getting-involved/download-chromium/
  source_party: first-party
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/org.chromium.Chromium
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: chrome
      role: Reviewed Flathub launch process
      source: https://github.com/flathub/org.chromium.Chromium/blob/master/cobalt.ini
      source_party: third-party
    paths:
    - value: /app/chromium/chrome
      role: Reviewed Flathub launch executable image
      source: https://github.com/flathub/org.chromium.Chromium/blob/master/cobalt.ini
      source_party: third-party
    - value: ~/.var/app/org.chromium.Chromium/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
  macOS:
    processes:
    - value: Chromium
      role: Chromium project macOS desktop browser process
      source: https://www.chromium.org/developers/how-tos/run-chromium-with-flags/
      source_party: first-party
    paths:
    - value: /Applications/Chromium.app/Contents/MacOS/Chromium
      role: Mac application executable at the project-documented Applications location
      source: https://www.chromium.org/developers/how-tos/run-chromium-with-flags/
      source_party: first-party
recent_research:
- title: Google warns of new Chrome zero-day bug exploited in attacks
  url: https://www.bleepingcomputer.com/news/security/google-patches-seventh-chrome-zero-day-exploited-in-attacks-this-year/
  published_utc: '2026-09-09'
  scope_note: Chrome V8 code is shared with Chromium, but affected versions and the Flathub build
    require separate review.
---

# Chromium Web Browser

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:chromium:chromium:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Chromium). NVD has the product family a:chromium:chromium; match affected versions to the installed Flathub build. The NVD Chromium CPE family is not an exhaustive inventory of vulnerabilities in Chromium-derived browser-engine code.

## Application brief

Chromium renders web content in a multiprocess browser architecture and supports extensions, profile storage, native messaging, and managed policies. The reviewed Flatpak declares chromium as its launch command, but its shell wrapper runs Cobalt, whose package configuration sets /app/chromium/chrome as the real browser entry point. [Official product](https://www.chromium.org/) (First party); [exact Flathub listing](https://flathub.org/apps/org.chromium.Chromium) (Third party).

## Operating system support

- **Windows:** Official desktop availability; no executable path for this OS was reviewed here. [Source](https://www.chromium.org/getting-involved/download-chromium/) (first-party).
- **macOS:** Official desktop availability; no executable path for this OS was reviewed here. [Source](https://www.chromium.org/getting-involved/download-chromium/) (first-party).
- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/org.chromium.Chromium) (third-party).

## Endpoint footprint

The [Chromium project's macOS launch example](https://www.chromium.org/developers/how-tos/run-chromium-with-flags/) identifies `/Applications/Chromium.app/Contents/MacOS/Chromium`. This is first-party evidence for the macOS browser image at that installation location (reviewed 2026-12-06T21:22:09Z). Other build, user, or package locations can differ; check the bundle identifier and observed full path before attribution.

The reviewed [Flatpak manifest](https://github.com/flathub/org.chromium.Chromium/blob/master/org.chromium.Chromium.yaml) declares `chromium` as its launch command. The Linux process inventory includes `chrome`, with executable path `/app/chromium/chrome`. The Flatpak per-app data and configuration root is `~/.var/app/org.chromium.Chromium/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

Browser connections reflect user destinations, extensions, updates, and web applications. A network event from chrome does not identify a particular site as Chromium infrastructure. Correlate the /app/chromium/chrome image and Flatpak ID before attributing traffic to this package.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **The Chromium Authors** [on the package listing](https://flathub.org/apps/org.chromium.Chromium) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

Chromium is the open-source browser project announced by Google in 2008. The project has contributors beyond Google; the Flathub package lists The Chromium Authors. The Chromium logo and package icon should be matched to the exact installed package, not to Google Chrome branding. [History source](https://blog.chromium.org/2008/09/) (First party). [Flathub package and icon](https://flathub.org/apps/org.chromium.Chromium) (Third party).

## Analyst notes

The actual browser process is chrome at /app/chromium/chrome according to the package cobalt.ini. This generic name also appears in other Chromium-derived browsers; the exact path and Flatpak ID are required for product attribution. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Review browser update cadence, extensions and native-messaging hosts, managed policies, profile data, saved credentials, web-app execution, and isolation from untrusted sites. Check release versions against Chrome/Chromium engine advisories; an NVD CPE count is not a complete count of all inherited browser-engine flaws.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**Verified NVD product mentions: at least 3.** These CVEs were published from 2026-06-06 through 2026-12-06 UTC and mention this product explicitly; checked 2026-12-06T19:18:02Z. Product mentions were reviewed alongside the mapped CPE family, so this is a minimum observed list, not an exhaustive product CVE count. Check the affected edition, OS, and version for each row.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-87568](https://nvd.nist.gov/vuln/detail/CVE-2026-87568) | 2026-09-09 | Improper input validation in Chromium in Google Chrome prior to 153.0.8010.36 allowed a remote attacker who had compromised the renderer process to spoof UI elements via crafted network traffic. (Chromium security severity: Low) | 4.3 (v3.1, MEDIUM) |
| [CVE-2026-79223](https://nvd.nist.gov/vuln/detail/CVE-2026-79223) | 2026-08-25 | Integer overflow in Chromium in Google Chrome prior to 152.0.7977.65 allowed a remote attacker to read memory inside the sandbox via a crafted file. (Chromium security severity: Low) | 8.8 (v3.1, HIGH) |
| [CVE-2026-78947](https://nvd.nist.gov/vuln/detail/CVE-2026-78947) | 2026-08-25 | Incomplete cleanup in Chromium in Google Chrome prior to 152.0.7977.65 allowed a remote attacker leveraging social engineering to bypass web origin policy via a crafted Chrome extension. (Chromium security severity: Low) | 6.5 (v3.1, MEDIUM) |

## Threat intelligence and security research

- [Google warns of new Chrome zero-day bug exploited in attacks](https://www.bleepingcomputer.com/news/security/google-patches-seventh-chrome-zero-day-exploited-in-attacks-this-year/) (2026-09-09 UTC): Chrome V8 code is shared with Chromium, but affected versions and the Flathub build require separate review.

## Sources

- [Chromium Web Browser Flathub package and icon](https://flathub.org/apps/org.chromium.Chromium) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/org.chromium.Chromium/blob/master/org.chromium.Chromium.yaml) (Third party)
- [Product-specific executable mapping](https://github.com/flathub/org.chromium.Chromium/blob/master/cobalt.ini) (Third party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Official platform downloads](https://www.chromium.org/getting-involved/download-chromium/) (First party)
- [Publisher or project history](https://blog.chromium.org/2008/09/) (Third party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Chromium) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
