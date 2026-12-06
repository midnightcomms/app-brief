---
title: Tor Browser Launcher
slug: tor-browser-launcher
category: privacy-tools
summary: Linux utility that downloads, verifies, updates, and launches Tor Browser.
vendor: The Tor Project, Inc.
website: https://gitlab.torproject.org/tpo/applications/torbrowser-launcher
updated: '2026-12-06'
updated_utc: '2026-12-06T19:54:41Z'
supported_os:
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/org.torproject.torbrowser-launcher
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: torbrowser-launcher
      role: Reviewed Flathub launch process
      source: https://github.com/flathub/org.torproject.torbrowser-launcher/blob/master/org.torproject.torbrowser-launcher.yaml
      source_party: third-party
      command_line_marker: /app/bin/torbrowser-launcher
    paths:
    - value: /app/bin/torbrowser-launcher
      role: Reviewed Flathub launch executable image
      source: https://github.com/flathub/org.torproject.torbrowser-launcher/blob/master/org.torproject.torbrowser-launcher.yaml
      source_party: third-party
    - value: ~/.var/app/org.torproject.torbrowser-launcher/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Tor Browser Launcher

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:tor_browser_launcher_project:tor_browser_launcher:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Tor+Browser+Launcher). NVD has the product family a:tor_browser_launcher_project:tor_browser_launcher; match affected versions to the installed Flathub build. Use a:tor_browser_launcher_project:tor_browser_launcher only. Tor Browser and Tor itself are different products.

## Application brief

Tor Browser Launcher is a Python application that retrieves the Tor Browser bundle, verifies its signature, and starts it. It is a launcher and update path, not the Tor Browser executable or the Tor network client itself. The exact Flathub package installs the torbrowser-launcher Python entry point under /app/bin via setup.py. A process event may show the Python interpreter with the launcher path in its command line. A downloaded Tor Browser has distinct processes, paths, network behavior, and CPE identity. [Official product](https://gitlab.torproject.org/tpo/applications/torbrowser-launcher) (First party); [exact Flathub listing](https://flathub.org/apps/org.torproject.torbrowser-launcher) (Third party).

## Operating system support

- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/org.torproject.torbrowser-launcher) (third-party).

## Endpoint footprint

The reviewed [Flatpak manifest](https://github.com/flathub/org.torproject.torbrowser-launcher/blob/master/org.torproject.torbrowser-launcher.yaml) declares `torbrowser-launcher` as its launch command. The Linux process inventory includes `torbrowser-launcher`, with executable path `/app/bin/torbrowser-launcher`. The Flatpak per-app data and configuration root is `~/.var/app/org.torproject.torbrowser-launcher/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

The launcher needs outbound access to check available Tor Browser versions and download its signed bundle; configured mirrors and proxies can alter destination hosts. Its network event does not establish that the downloaded browser connected to Tor relays. Correlate launcher process or command line, Flatpak ID, bundle download, signature verification, and subsequent browser start. Do not treat Tor Browser relay traffic as the launcher’s own telemetry.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **Tor Project** [on the package listing](https://flathub.org/apps/org.torproject.torbrowser-launcher) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

The Tor Project, Inc. is a United States nonprofit founded in 2006. It publishes the Tor Browser Launcher project alongside separate Tor products. The Flathub listing identifies this Linux desktop launcher and supplies its icon; the icon is metadata, not an executable signature. [History source](https://www.torproject.org/about/cy-pres/) (First Party). [Flathub package and icon](https://flathub.org/apps/org.torproject.torbrowser-launcher) (Third party).

## Analyst notes

The Tor Project organization was founded in 2006; that is not the launcher creation year. This reviewed chart identity is a Linux desktop Flatpak. The launcher is a Python entry point, so command-line evidence can be more reliable than FileName. Do not apply Tor Browser CVEs or Tor Browser security stories to this distinct launcher without product-specific evidence. No verified publisher code-signing certificate was established for this Flatpak. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Determine whether anonymity software and private browsing are permitted, who controls proxy or mirror settings, how the downloaded bundle and signing key are verified, whether automatic updates are enabled, and how incident responders distinguish the launcher from the browser. Review the package network permission, local downloaded-browser data, and expected impacts on network visibility.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-06 through 2026-12-06 UTC and associated with the mapped CPE family; checked 2026-12-06T19:54:41Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

No product-specific threat-intelligence, security, or malware research story from the reviewed six-month window was verified. This is a research disposition, not a safety verdict.

## Sources

- [Tor Browser Launcher Flathub package and icon](https://flathub.org/apps/org.torproject.torbrowser-launcher) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/org.torproject.torbrowser-launcher/blob/master/org.torproject.torbrowser-launcher.yaml) (Third party)
- [Product-specific executable mapping](https://github.com/flathub/org.torproject.torbrowser-launcher/blob/master/org.torproject.torbrowser-launcher.yaml) (Third Party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Platform availability](https://flathub.org/apps/org.torproject.torbrowser-launcher) (Third party)
- [Publisher or project history](https://www.torproject.org/about/cy-pres/) (First Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Tor+Browser+Launcher) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
