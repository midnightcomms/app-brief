---
title: ArcGIS Earth
slug: arcgis-earth
category: engineering
summary: Windows 3D geospatial viewer for ArcGIS services, KML, local map packages, and enterprise maps.
vendor: Esri
website: https://www.esri.com/en-us/arcgis/products/arcgis-earth/overview
updated: '2026-12-30'
updated_utc: '2026-12-30T00:13:17Z'
supported_os:
- name: Windows
  scope: ArcGIS Earth desktop for Windows 10 and 11, including Microsoft Store ID 9NCLGCQT5PG2; documented Store minimum Windows 10 build 19041.
  source: https://doc.arcgis.com/en/arcgis-earth/get-started/system-requirement.htm
  source_party: first-party
indicators:
  binaries:
  - value: ArcGISEarth.exe
    role: Main Windows ArcGIS Earth executable observed in an MSI installation; product-family presence lead, not proof of the exact Store MSIX package
    source: https://www.advanceduninstaller.com/ArcGIS-Earth-162f45cc8cafd4e7a1a443e5559db25b-application.htm
    source_party: third-party
  paths:
  - value: C:\Program Files\ArcGIS\Earth
    role: Esri-documented default per-machine MSI installation root; distinct from the Store package and excluded from automatic path hunts
    source: https://doc.arcgis.com/en/arcgis-earth/get-started/get-started.htm
    source_party: first-party
    detect: false
  - value: C:\Program Files\ArcGIS\ArcGIS Earth
    role: Observed MSI version 2.4 installation root; distinct from the Store package and excluded from automatic path hunts
    source: https://www.advanceduninstaller.com/ArcGIS-Earth-162f45cc8cafd4e7a1a443e5559db25b-application.htm
    source_party: third-party
    detect: false
  domains: []
  certificates: []
recent_research: []
---

# ArcGIS Earth

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:esri:arcgis_earth:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ArcGIS%20Earth). NVD CVE-2021-29100 lists this exact Esri ArcGIS Earth product CPE and bounds that historical vulnerability to versions 1.11.0 and earlier. The CPE API could not be reached in this review. ArcGIS Server, Enterprise, and Pro are distinct products.

## Application brief

[ArcGIS Earth](https://www.esri.com/en-us/arcgis/products/arcgis-earth/overview) is Esri's free, interactive 3D globe for visualizing and exploring geospatial content. The Windows desktop client opens KML/KMZ, scene layers, map and tile packages, 3D Tiles, and OGC web services. It can combine local files with Esri basemaps and ArcGIS Living Atlas content, and it can sign in to ArcGIS Online or an organization's ArcGIS Enterprise portal. Analysts can inspect terrain and imagery, add and style layers, annotate and measure features, and share views. It is a GIS client with local project/file access and optional enterprise-data connections, not a remote-management agent.

## Operating system support

- **Windows:** Esri's [current requirements](https://doc.arcgis.com/en/arcgis-earth/get-started/system-requirement.htm) support Windows 11 23H2 or later and Windows 10 21H2 or later on x64. Esri separately lists a Microsoft Store minimum of Windows 10 build **19041**. The reviewed chart identity is Store ID **9NCLGCQT5PG2**, linked from Esri's [desktop release post](https://community.esri.com/nl/discussion/1570407/whats-new-in-arcgis-earth-december-2024). Esri's mobile apps are separate iOS/Android packages; no released native Mac or Linux desktop client was verified for this card.

## Endpoint footprint

The independent [ArcGIS Earth 2.4 install inventory](https://www.advanceduninstaller.com/ArcGIS-Earth-162f45cc8cafd4e7a1a443e5559db25b-application.htm) identifies `ArcGISEarth.exe` as the primary Windows executable under `C:\Program Files\ArcGIS\ArcGIS Earth`. Esri's [MSI installation documentation](https://doc.arcgis.com/en/arcgis-earth/get-started/get-started.htm) lists `C:\Program Files\ArcGIS\Earth` as a default per-machine root and a per-user alternative. These are **MSI distribution paths**, not observed Microsoft Store paths, and are shown as context only. Esri [documents the Store distribution](https://www.esri.com/arcgis-blog/products/arcgis-earth/3d-gis/whats-coming-in-arcgis-earth-july-2021) as the same ArcGIS Earth desktop product for feature and file-association purposes, but its current Store package executable and `WindowsApps` family were not independently sampled. The generated process hunt is therefore a product-family lead; confirm package identity and actual image path before assigning a hit to the ranked Store item.

## Network telemetry

Esri's [product documentation](https://doc.arcgis.com/en/arcgis-earth/get-started/get-started.htm) describes connections to ArcGIS Online, ArcGIS Enterprise, Esri REST API services, basemaps, Living Atlas, and user-selected OGC WMS/WMTS services. An Enterprise portal may be hosted on an organization-specific domain, and an OGC source can be arbitrary. No fixed hostname uniquely establishing ArcGIS Earth runtime presence was verified. Traffic to a shared ArcGIS service or a map server must be corroborated with the process, package, user, and project context.

## Signing certificates

Esri is the product publisher named in [its company materials](https://www.esri.com/en-us/about/media-relations/fact-sheet) and linked Store materials. The MSI inventory attributes the executable to Environmental Systems Research Institute, Inc., but no installed Store or MSI file's leaf signing certificate subject, Team ID, issuer, serial, expiry, or fingerprint was verified. Do not treat a publisher label as a certificate observation. Inspect the deployed executable signature before writing an allowlist or signer-specific hunt.

## Company and iconography

[Esri's fact sheet](https://www.esri.com/en-us/about/media-relations/fact-sheet) says Jack and Laura Dangermond founded the company in **1969** in **Redlands, California, United States**; ArcGIS Earth is a later product, announced in the [2015–2016 release period](https://www.esri.com/about/newsroom/arcnews/arcgis-earth-now-released). Esri reports a global enterprise, government, education, and nonprofit customer base. The current [product page](https://www.esri.com/en-us/arcgis/products/arcgis-earth/overview) uses Esri's globe/geospatial visual identity and 3D Earth imagery; icon appearance can change and is not a reliable install indicator.

## Analyst notes

`ArcGISEarth.exe` is a Windows product-family presence lead. Separate MSI and Store installations may use different folders and update channels; the chart listing should be attributed only after the package identity is checked. A KML or service connection may pull externally hosted geospatial content, while offline tile and package workflows may produce little network traffic. The historical [CVE-2021-29100](https://nvd.nist.gov/vuln/detail/CVE-2021-29100) applies to ArcGIS Earth 1.11.0 and earlier, not every current install. Confirm installed version before vulnerability triage.

## TPRM intake considerations

**Potential risk.** The client can open geospatial files, connect to public and private map services, sign in to enterprise portals, cache map data, and share KML or map views. Imported or user-selected content can introduce data-handling and external-connection risk. The organization's chosen portal, basemap, update channel, and offline cache policy determine much of the practical exposure.

**Questions and evidence to request.** Identify the business owner, Store versus MSI distribution, version and update owner, allowed ArcGIS Online/Enterprise portals, approved OGC endpoints, single sign-on design, credential and token storage, location-sensitive data handled, local cache retention, export/sharing policy, file provenance controls, support and incident contacts, and installed-file signature. Determine whether historical vulnerable versions remain deployed and whether the Automation API is enabled or used.

## CVEs published in the past six months

**NVD count for mapped CPE: not established.** The review window was 2026-06-30 through 2026-12-30 UTC; checked 2026-12-30T00:12:30Z. The NVD CVE API was unreachable during this review, so a complete six-month count for this mapped CPE could not be verified; the known 2021 ArcGIS Earth CVE predates the window. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific security or malware research story for ArcGIS Earth was verified in the six-month review window. ArcGIS Server, ArcGIS Enterprise, ArcGIS Pro, and third-party map services are separate vulnerability scopes.

## Sources

- [Esri ArcGIS Earth product capabilities and imagery](https://www.esri.com/en-us/arcgis/products/arcgis-earth/overview) (First party)
- [Esri desktop release post linking exact Microsoft Store ID](https://community.esri.com/nl/discussion/1570407/whats-new-in-arcgis-earth-december-2024) (First party)
- [Microsoft Store item 9NCLGCQT5PG2](https://apps.microsoft.com/detail/9nclgcqt5pg2) (Third party)
- [Esri system requirements](https://doc.arcgis.com/en/arcgis-earth/get-started/system-requirement.htm) (First party)
- [Esri installation, data connections, and MSI folders](https://doc.arcgis.com/en/arcgis-earth/get-started/get-started.htm) (First party)
- [Esri Store and executable distribution comparison](https://www.esri.com/arcgis-blog/products/arcgis-earth/3d-gis/whats-coming-in-arcgis-earth-july-2021) (First party)
- [Independent ArcGIS Earth 2.4 MSI process and path inventory](https://www.advanceduninstaller.com/ArcGIS-Earth-162f45cc8cafd4e7a1a443e5559db25b-application.htm) (Third party)
- [Esri company founding and headquarters fact sheet](https://www.esri.com/en-us/about/media-relations/fact-sheet) (First party)
- [NVD ArcGIS Earth CPE and historical CVE](https://nvd.nist.gov/vuln/detail/CVE-2021-29100) (Third party)
- [NVD CPE search endpoint; unavailable at review](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ArcGIS%20Earth) (Third party; no API result asserted)
