---
title: GNOME Weather
slug: gnome-weather
category: utilities
summary: GNOME desktop weather client for current conditions, hourly forecasts, and saved locations.
vendor: The GNOME Project
website: https://apps.gnome.org/Weather/
chart_aliases:
- source_type: linux
  source_id: org.gnome.Weather
  name: Weather
  identity_source: https://flathub.org/apps/org.gnome.Weather
  corroboration_source: https://flathub.org/apps/org.gnome.Weather
  scope_note: Flathub shortens GNOME Weather to Weather; the exact org.gnome.Weather ID and manifest distinguish the product.
updated: '2026-12-10'
updated_utc: '2026-12-10T13:40:53Z'
supported_os:
- name: Linux
  scope: Reviewed stable Flathub desktop Flatpak org.gnome.Weather; distribution packages and the development Flatpak can differ.
  source: https://flathub.org/apps/org.gnome.Weather
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: gnome-weather
      role: Flatpak launch command; a GNOME JavaScript runtime may own the long-running process
      source: https://github.com/flathub/org.gnome.Weather/blob/master/org.gnome.Weather.json
      source_party: third-party
      command_line_marker: /app/bin/gnome-weather
    paths:
    - value: /app/bin/gnome-weather
      role: Flatpak application launch command under the /app installation prefix
      source: https://github.com/flathub/org.gnome.Weather/blob/master/org.gnome.Weather.json
      source_party: third-party
    - value: ~/.var/app/org.gnome.Weather/
      role: Per-app Flatpak data root; context only and not a process image
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# GNOME Weather

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=gnome+weather). NVD exact GNOME Weather search returned zero CPEs on 2026-12-10; generic GNOME platform and libgweather dependencies are separate products.

## Application brief

GNOME Weather is a desktop client for current conditions, hourly forecasts, and forecasts up to seven days for selected cities. It can expose the most recently searched locations through GNOME Shell search. The reviewed product is the stable [Flathub `org.gnome.Weather` package](https://flathub.org/apps/org.gnome.Weather), which the [upstream GNOME project](https://apps.gnome.org/Weather/) links as its stable installation channel. The [manifest](https://github.com/flathub/org.gnome.Weather/blob/master/org.gnome.Weather.json) packages GNOME Weather 50.0 at the reviewed revision, with GNOME Platform 50 and the `gnome-weather` launch command.

## Operating system support

The reviewed endpoint identity is the Linux Flatpak, on x86-64 and aarch64 according to [Flathub](https://flathub.org/apps/org.gnome.Weather). GNOME also distributes Weather through Linux distributions and has a distinct `org.gnome.WeatherDevel` development Flatpak; those packages can use different paths and versions. The reviewed sources do not establish a native Windows or macOS client.

## Endpoint footprint

The [Flathub manifest](https://github.com/flathub/org.gnome.Weather/blob/master/org.gnome.Weather.json) assigns app ID `org.gnome.Weather` and launch command `gnome-weather`. GNOME's [build](https://github.com/GNOME/gnome-weather/blob/main/meson.build) sets the application ID, binary directory, and package data directory, while the [source build](https://github.com/GNOME/gnome-weather/blob/main/src/meson.build) configures a launcher for the GNOME JavaScript runtime. Within the Flatpak installation prefix, `/app/bin/gnome-weather` is a launch path. A running session may appear as `gjs` or another interpreter process; bare `gjs` is shared GNOME infrastructure and must not be considered Weather presence without the app ID or command line. The per-app user data root `~/.var/app/org.gnome.Weather/` follows [Flatpak conventions](https://docs.flatpak.org/en/latest/conventions.html) and is useful for corroboration.

## Network telemetry

The [GNOME product page](https://apps.gnome.org/Weather/) describes retrieval from multiple Internet weather services, and the [Flatpak manifest](https://github.com/flathub/org.gnome.Weather/blob/master/org.gnome.Weather.json) grants network access. It also includes the `libgweather` and `geocode-glib` components, so location selection and forecast refresh can generate network activity. No exclusive, stable Weather FQDN or IP was verified for this package. Attribute a network event with the Flatpak app ID, process ancestry or command line, active forecast request, and user context; a shared GNOME or weather-service destination alone is insufficient.

## Signing certificates

No Linux executable certificate subject, serial, or leaf fingerprint was verified for the reviewed Flatpak. The GNOME project and Flathub publisher attribution are package-identity evidence, not a code-signing assertion. Check the installed Flatpak remote, ref, revision, and file hashes before an allow decision.

## Company and iconography

The GNOME Project is a global open-source software collaboration founded in 1997 by Miguel de Icaza and Federico Mena, according to [GNOME's history](https://www.gnome.org/about/) (first party). De Icaza's [first-person history](https://rtime.felk.cvut.cz/osp/prednasky/gui/the-gnome-story/) locates its initial design work in Mexico; that historical origin is distinct from the GNOME Foundation's later legal jurisdiction. The [Apps for GNOME page](https://apps.gnome.org/Weather/) displays the product's sun-and-cloud icon and forecast interface, and [Flathub](https://flathub.org/apps/org.gnome.Weather) identifies The GNOME Project as publisher.

## Analyst notes

The `org.gnome.Weather` Flatpak ID and launch path are the most useful presence leads for this package. The launch script can hand execution to `gjs`, and a GNOME Shell weather result can reflect integration rather than an open application window. Distinguish the stable ref from `org.gnome.WeatherDevel` and distro-managed installations before applying version or package-origin conclusions.

## TPRM intake considerations

**Potential risk.** The app can use selected locations and optional device location services to obtain forecasts. Location values and network metadata may reach external weather providers. Its network permission and GNOME Shell integration may matter on devices with location or privacy restrictions, although the reviewed manifest does not establish access to broad host files.

**Questions and evidence to request.** Record approved use, location-service and geocoding policy, forecast-provider/data-flow inventory, Flatpak remote and revision, update cadence, sandbox overrides, logging and proxy treatment, support contact, and uninstall/offboarding procedure. Verify deployed privacy and network behavior against the actual package build.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T13:40:53Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No security or malware research published in the reviewed six-month window was verified as specifically assessing the `org.gnome.Weather` application. GNOME platform or dependency findings should be evaluated against the deployed runtime rather than assigned automatically to this product.

## Sources

- [GNOME Weather product, support, version, and icon](https://apps.gnome.org/Weather/) (First party)
- [Exact stable Flathub product and Linux platform](https://flathub.org/apps/org.gnome.Weather) (Third party)
- [Flathub manifest, app ID, command, permissions, and build](https://github.com/flathub/org.gnome.Weather/blob/master/org.gnome.Weather.json) (Third party)
- [Upstream GNOME Weather build and package directories](https://github.com/GNOME/gnome-weather/blob/main/meson.build) (First party)
- [Upstream JavaScript launcher configuration](https://github.com/GNOME/gnome-weather/blob/main/src/meson.build) (First party)
- [GNOME project history](https://www.gnome.org/about/) (First party)
- [Founder's first-person account of GNOME's Mexican origin](https://rtime.felk.cvut.cz/osp/prednasky/gui/the-gnome-story/) (First party)
- [Flatpak per-app data conventions](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [NVD exact product CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=gnome+weather) (Third party)
