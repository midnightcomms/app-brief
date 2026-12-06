---
title: Brave Browser
slug: brave-browser
category: browsers
summary: Chromium-based browser with privacy controls, extensions, profiles, and optional
  synchronization.
vendor: Brave Software
website: https://brave.com/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:13:06Z'
supported_os:
- name: Windows
  scope: Desktop browser; feature and version support follow the linked vendor requirements.
  source: https://brave.com/download/
- name: macOS
  scope: Desktop browser; feature and version support follow the linked vendor requirements.
  source: https://brave.com/download/
- name: Linux
  scope: Desktop browser; feature and version support follow the linked vendor requirements.
  source: https://brave.com/download/
- name: Android
  scope: Mobile browser; feature and version support follow the linked vendor requirements.
  source: https://brave.com/download/
- name: iOS
  scope: Mobile browser; feature and version support follow the linked vendor requirements.
  source: https://brave.com/download/
indicators:
  binaries:
  - value: brave.exe
    role: Windows application process
    source: https://github.com/ScoopInstaller/Extras/blob/master/bucket/brave.json
  paths: []
  domains: []
  certificates: []
recent_research: []
chart_aliases:
- source_type: linux
  source_id: com.brave.Browser
  name: Brave
  identity_source: https://flathub.org/apps/com.brave.Browser
  corroboration_source: https://github.com/flathub/com.brave.Browser/blob/5687b720d7794adc20d783c06a876a6f5ce6d877/com.brave.Browser.yaml
  scope_note: The Flathub Brave app ID and vendor release URL identify the Brave Browser
    profiled here.
platform_indicators:
  macOS:
    processes:
    - value: Brave Browser
      role: Stable-channel Brave browser executable in the vendor project's macOS instructions
      source: https://github.com/brave/web-discovery-project/blob/main/README.md
      source_party: first-party
    paths:
    - value: /Applications/Brave Browser.app/Contents/MacOS/Brave Browser
      role: Stable-channel macOS Brave executable; user-local and preview-channel paths differ
      source: https://github.com/brave/web-discovery-project/blob/main/README.md
      source_party: first-party
  Linux:
    processes:
    - value: brave
      role: Main Linux Flatpak executable or launcher for Brave
      source: https://github.com/brave/brave-browser/issues/42761
      source_party: third-party
    paths:
    - value: /app/brave/brave
      role: Linux Flatpak executable or launcher path for Brave
      source: https://github.com/brave/brave-browser/issues/42761
      source_party: third-party
---

# Brave Browser

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:brave:browser:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Brave+Browser). The reviewed NVD application family identifies Brave Browser; unrelated plugins, extensions, and sibling products are excluded.

## Application brief

[Brave Browser](https://brave.com/) is chromium-based browser with privacy controls, extensions, profiles, and optional synchronization. The client renders web content and can store credentials, cookies, and extension data on the endpoint. Features and OS support can vary by package and plan; see the support table below.

## Endpoint footprint

The community package manifest identifies `brave.exe` on Windows. [Review the source](https://github.com/ScoopInstaller/Extras/blob/master/bucket/brave.json) alongside the observed file hash and signer. A stable default Windows executable directory was not established from the reviewed sources; confirm the observed `FolderPath` before attribution. The generated searches are presence leads; a filename can be copied or renamed.

On macOS, the [Brave project instructions](https://github.com/brave/web-discovery-project/blob/main/README.md) identify `Brave Browser` at `/Applications/Brave Browser.app/Contents/MacOS/Brave Browser`. This is the stable browser in the system Applications directory; Beta, Nightly, and user-local installations may use different executable paths.

On Linux, Brave issue diagnostics show /app/brave/brave for the Flatpak. The community manifest extracts the vendor release into /app/brave and installs the brave launcher. The path is package-specific; corroborate com.brave.Browser and the release version. [Package manifest](https://github.com/flathub/com.brave.Browser/blob/5687b720d7794adc20d783c06a876a6f5ce6d877/com.brave.Browser.yaml) (Third party) and [process observation](https://github.com/brave/brave-browser/issues/42761) (Third party).

## Network telemetry

No stable, process-specific service destination was established in the reviewed sources for this profile. The catalog does not turn a homepage or broad vendor domain into an endpoint network indicator. For an investigation, correlate `DeviceNetworkEvents` with the observed process, tenant configuration, proxy logs, and the vendor's current network requirements.

## Signing certificates

No current certificate subject, serial, and fingerprint were verified for the Windows binary from the selected sources. The signing KQL joins observed process hashes to Defender's certificate table; validate the actual signature and trust chain before using it for policy.

## Company and iconography

The product is published under the **Brave Software** brand. The [official product site](https://brave.com/) is the reference for current company and product iconography. Confirm the contracting legal entity, subsidiaries, and any reseller relationship during intake; this catalog does not redistribute the logo.

## Analyst notes

Confirm the installation owner, package version, path, signer, user, and deployment date. Process-name presence alone does not establish unauthorized use or prove the connected account belongs to the organization.

## TPRM intake considerations

**Potential risk.** Unmanaged extensions and browser profiles can bypass organization web controls or disclose sessions. Assess the actual configuration and access scope before assigning a control rating.

**Questions and evidence to request.**

- Identify the purchased edition, deployment method, administrator or operator roles, devices in scope, and any third-party access. Obtain configuration evidence for SSO, MFA, least privilege, and audit logging where the product supports them.
- Map the data processed: Browser history, cookies, saved credentials, extension permissions, and sync data. Specify region, retention, deletion, cross-border transfers, and subprocessors; review the DPA if the service is externally hosted.
- Confirm update channel, patch cadence, application or plugin controls, vulnerability disclosure, incident notification, and recovery commitments applicable to this product.
- Test log export and endpoint removal. Define offboarding for accounts, tokens, local software, cached data, and externally stored content.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-05 through 2026-12-05 UTC and associated with the mapped CPE family; checked 2026-12-05T22:59:43Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

No reviewed security or malware research is linked to this profile as of its last updated UTC timestamp. Check current vendor advisories and independent reporting before relying on this list.
