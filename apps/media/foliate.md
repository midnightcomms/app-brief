---
title: Foliate
slug: foliate
category: media
summary: Linux e-book reader with local library, annotations, and optional online
  lookup.
vendor: John Factotum
website: https://github.com/johnfactotum/foliate
updated: '2026-12-07'
updated_utc: '2026-12-07T03:41:49Z'
supported_os:
- name: Linux
  scope: Reviewed Flathub Flatpak package and its declared launch command.
  source: https://flathub.org/apps/com.github.johnfactotum.Foliate
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: foliate
      role: Reviewed Flathub launch process
      source: https://github.com/flathub/com.github.johnfactotum.Foliate/blob/master/com.github.johnfactotum.Foliate.json
      source_party: third-party
    paths:
    - value: /app/bin/foliate
      role: Reviewed Flathub executable path
      source: https://github.com/flathub/com.github.johnfactotum.Foliate/blob/master/com.github.johnfactotum.Foliate.json
      source_party: third-party
    - value: ~/.var/app/com.github.johnfactotum.Foliate/
      role: Flatpak per-app data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Foliate
  scope_note: The exact Foliate desktop reader has no current NVD CPE in the reviewed
    product-name search; similarly named components are excluded.
cve_snapshot:
  checked_utc: '2026-12-07T03:41:49Z'
  window_start_utc: '2026-06-07'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
---

# Foliate

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Foliate). The exact Foliate desktop reader has no current NVD CPE in the reviewed product-name search; similarly named components are excluded.

## Application brief

Foliate is a GTK e-book reader for local EPUB and other supported book formats. The reviewed Flathub build uses the upstream 3.3.0 source tag and launches `foliate`. It supports library organization, reading progress, annotations, text to speech, and optional online dictionary, encyclopedia, and translation lookups. Opening a book is a local document activity; Foliate presence does not imply cloud storage or a corporate account. [Upstream project](https://github.com/johnfactotum/foliate) (First party); [Flathub package](https://flathub.org/apps/com.github.johnfactotum.Foliate) (Third party).

## Operating system support

- **Linux:** Reviewed Flathub Flatpak package and its declared launch command. [Package](https://flathub.org/apps/com.github.johnfactotum.Foliate) (Third party).

## Endpoint footprint

The reviewed [Flathub manifest](https://github.com/flathub/com.github.johnfactotum.Foliate/blob/master/com.github.johnfactotum.Foliate.json) declares `foliate` as its launch command. Its Linux Flatpak executable is `/app/bin/foliate`; other packages can use different paths. The upstream [FAQ](https://github.com/johnfactotum/foliate/blob/gtk4/docs/faq.md) documents Flatpak book metadata under `~/.var/app/com.github.johnfactotum.Foliate/data/com.github.johnfactotum.Foliate/` and custom themes under the matching `config/` tree. Those mutable user-data paths are context only and excluded from image-path detections.

## Network telemetry

The Flatpak manifest grants network access for optional online dictionary, encyclopedia, and translation lookups. The upstream FAQ documents Wikimedia based lookups, but no fixed complete destination list is established for all settings and translation services. Correlate network connections with the `foliate` process and user action; an isolated connection to Wikimedia is not product proof. Book files can contain links and rich content. The upstream FAQ says current Foliate blocks embedded JavaScript and external resources, while older versions could optionally enable JavaScript. [Upstream FAQ](https://github.com/johnfactotum/foliate/blob/gtk4/docs/faq.md) (First party).

## Signing certificates

No leaf code-signing certificate or verified signer subject was established for the reviewed Linux Flatpak. The Flathub publisher and project name describe package provenance, not a cryptographic signing identity. Verify the Flatpak remote, package ID, revision, and local image hash before relying on this presence lead.

## Company and iconography

Foliate is an open-source project maintained under John Factotum's upstream repository. A corporate publisher and country of origin were not established. A third-party software history places the initial Foliate release in 2019; that is a product date, not a company founding date. The book icon shown on the upstream repository and Flathub listing is brand context, not evidence of a code-signing certificate. [Upstream project](https://github.com/johnfactotum/foliate) (First party); [product history](https://en.wikipedia.org/wiki/Foliate_(software)) (Third party).

## Analyst notes

The chart identity is `com.github.johnfactotum.Foliate`. The process and `/app/bin` path identify the reviewed Flatpak build; a generic command or another package can differ. Correlate the image path with the Flatpak package ID and revision. The generated Defender and Sigma searches are presence hunts rather than maliciousness assertions. No fixed vendor service domain or signer was inferred from the product name.

## TPRM intake considerations

Review import of untrusted EPUB or other book files, third-party dictionaries and translation services, annotation and reading-history retention, text-to-speech integration, and any portal or filesystem permissions granted to the Flatpak. The upstream FAQ warns that older versions could enable JavaScript in EPUB content; validate the installed build and effective settings. Request the installation source and revision, update owner, license, security contact, data handling expectations, and offboarding procedure.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T03:41:49Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence, security, or malware research story from the reviewed six-month window was verified. This is a research disposition, not a safety verdict.

## Sources

- [Exact Flathub package](https://flathub.org/apps/com.github.johnfactotum.Foliate) (Third party)
- [Flathub build manifest](https://github.com/flathub/com.github.johnfactotum.Foliate/blob/master/com.github.johnfactotum.Foliate.json) (Third party)
- [Upstream product](https://github.com/johnfactotum/foliate) (First party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Foliate) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
