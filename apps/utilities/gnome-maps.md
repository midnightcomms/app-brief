---
title: Maps
slug: gnome-maps
category: utilities
summary: GNOME desktop map viewer and route planner using OpenStreetMap data and optional location services.
vendor: GNOME Project
website: https://apps.gnome.org/Maps/
updated: '2026-12-10'
updated_utc: '2026-12-10T14:11:34Z'
supported_os:
- name: Linux
  scope: Reviewed org.gnome.Maps Flathub desktop package; other distribution builds can have different paths.
  source: https://flathub.org/apps/org.gnome.Maps
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: gnome-maps
      role: Exact Flatpak launch command from the org.gnome.Maps manifest
      source: https://github.com/flathub/org.gnome.Maps/blob/master/org.gnome.Maps.json
      source_party: third-party
    paths:
    - value: /app/bin/gnome-maps
      role: Flatpak application launcher corresponding to the reviewed command
      source: https://github.com/flathub/org.gnome.Maps/blob/master/org.gnome.Maps.json
      source_party: third-party
    - value: ~/.var/app/org.gnome.Maps/
      role: Flatpak per-app data root, contextual rather than a process path
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Maps

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:gnome:gnome-maps:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=GNOME%20Maps). Historical NVD CVE uses this CPE family, although current exact-name dictionary search returned no enumerated entries; verify version mapping.

## Application brief

[GNOME Maps](https://apps.gnome.org/Maps/) searches places, presents OpenStreetMap-based map views, calculates pedestrian and public-transport routes, and can use the device's location service. The reviewed [Flathub package `org.gnome.Maps`](https://flathub.org/apps/org.gnome.Maps) builds the GNOME project application, not a mobile map listing or a generic OpenStreetMap browser page. The app's usefulness and privacy exposure depend on map, search, routing, and location service settings.

## Operating system support

This card covers the **Linux desktop** Flatpak and its process path. GNOME's [app page](https://apps.gnome.org/Maps/) links the Linux Flathub distribution. No native Windows or macOS GNOME Maps product was established for this exact app identity.

## Endpoint footprint

The [Flathub manifest](https://github.com/flathub/org.gnome.Maps/blob/master/org.gnome.Maps.json) declares `org.gnome.Maps`, launch command `gnome-maps`, GNOME Platform runtime, network access, and a `gnome-maps` source module. The Flatpak command resolves within its `/app/bin/` tree; correlate `gnome-maps` with `/app/bin/gnome-maps` and package ID. The per-app [Flatpak data root](https://docs.flatpak.org/en/latest/conventions.html) may hold cache and settings but is not a reliable process image path.

## Network telemetry

GNOME [documents OpenStreetMap data](https://apps.gnome.org/Maps/) and online place/route functions. A [GNOME project README](https://salsa.debian.org/gnome-team/gnome-maps/-/blob/debian/latest/README.md) discusses GraphHopper/Photon geocoding and routing and Transitous transit routing, but providers can change by version. The package grants network access; no static hostname was promoted because a shared map endpoint would not prove app installation. Pair destination and URI with process, Flatpak ID, location state, and user action.

## Signing certificates

The GNOME Project attribution is publisher context, not a measured binary certificate. No leaf signer subject, serial, or fingerprint was verified for this Flatpak build. Check the Flatpak remote and installed commit independently when assessing supply-chain trust.

## Company and iconography

The **GNOME Project** began in **1997 in Mexico** according to [GNOME's history](https://www.gnome.org/about/) and its [birthday account](https://wiki.gnome.org/Engagement/AnnualReport/AnnualReport2012/Birthday); the GNOME Foundation is a separate United States nonprofit. The [app page](https://apps.gnome.org/Maps/) shows the map-pin and folded-map icon and names its maintainer. This community project history is not a GNOME Maps company-incorporation date.

## Analyst notes

The `gnome-maps` basename is stronger when joined with `/app/bin/gnome-maps` and `org.gnome.Maps`. Generic `maps` process names, `OpenStreetMap` web traffic, and location-service calls can belong to other apps. Location use depends on the user's consent and desktop service configuration.

## TPRM intake considerations

**Potential risk.** Search text, routes, IP address, and optional device coordinates can reach map and routing providers. Cached place history or location data can reveal sensitive movement patterns.

**Questions and evidence to request.** Identify package source and revision, map/geocoder/routing providers, location permission policy, outbound destinations, data retention and logging, network and proxy configuration, update channel, vulnerability response, and whether the app is permitted on high-sensitivity endpoints.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-10 through 2026-12-10 UTC and associated with the mapped CPE family; checked 2026-12-10T13:57:00Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

No verified six-month security or malware story specifically discussing GNOME Maps was linked. The older [CVE-2023-43091](https://nvd.nist.gov/vuln/detail/CVE-2023-43091) falls outside this window and requires installed-version scoping.

## Sources

- [GNOME Maps product page](https://apps.gnome.org/Maps/) (First party; reviewed 2026-12-10 UTC)
- [Exact Flathub manifest](https://github.com/flathub/org.gnome.Maps/blob/master/org.gnome.Maps.json) (Third party; reviewed 2026-12-10 UTC)
- [GNOME Maps routing README](https://salsa.debian.org/gnome-team/gnome-maps/-/blob/debian/latest/README.md) (Third party mirror; reviewed 2026-12-10 UTC)
- [Historical NVD product CPE in CVE record](https://nvd.nist.gov/vuln/detail/CVE-2023-43091) (Third party; reviewed 2026-12-10 UTC)
