---
title: Railway
slug: railway
category: travel
summary: Open-source GTK journey planner for rail and other public transport networks, distributed as a Linux Flatpak.
vendor: Julian Schmidhuber / Schmiddi on Mobile
website: https://mobile.schmidhuberj.de/railway
chart_aliases:
- source_type: linux
  source_id: de.schmidhuberj.DieBahn
  name: Railway
  identity_source: https://flathub.org/apps/de.schmidhuberj.DieBahn
  corroboration_source: https://github.com/flathub/de.schmidhuberj.DieBahn/blob/master/de.schmidhuberj.DieBahn.json
  scope_note: Exact Flathub desktop ref de.schmidhuberj.DieBahn; the diebahn executable and /app/bin image follow its manifest and upstream 2.10.1 Meson install rule. Do not confuse it with a browser-based railway service.
updated: '2026-12-28'
updated_utc: '2026-12-28T16:47:27Z'
supported_os:
- name: Linux
  scope: Exact Flathub GTK desktop Flatpak, available for x86-64 and ARM64; adaptive interface also works on Linux mobile form factors.
  source: https://flathub.org/apps/de.schmidhuberj.DieBahn
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: diebahn
      role: Exact Flatpak launch command and upstream Rust executable name; pair with installed de.schmidhuberj.DieBahn ref
      source: https://github.com/flathub/de.schmidhuberj.DieBahn/blob/master/de.schmidhuberj.DieBahn.json
      source_party: third-party
    paths:
    - value: /app/bin/diebahn
      role: Executable path under the Flatpak /app prefix from the upstream 2.10.1 Meson bindir install rule
      source: https://gitlab.com/schmiddi-on-mobile/railway/-/raw/master/src/meson.build
      source_party: first-party
    - value: ~/.var/app/de.schmidhuberj.DieBahn/
      role: Flatpak per-user data root; generic platform convention, context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Railway

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=de.schmidhuberj.DieBahn). NVD search did not establish an exact CPE for the reviewed Railway product. Similar names and other editions are excluded.

## Application brief

[Railway's Flathub listing](https://flathub.org/apps/de.schmidhuberj.DieBahn) describes an adaptive travel planner that searches public transport connections, displays platforms and delays, and bookmarks trips and routes. It aggregates providers across networks and borders, mainly in Europe. The [upstream repository](https://gitlab.com/schmiddi-on-mobile/railway) is a Rust and GTK project, and its [Flathub manifest](https://github.com/flathub/de.schmidhuberj.DieBahn/blob/master/de.schmidhuberj.DieBahn.json) builds the same `diebahn` application. Its functionality depends on live transport-provider data and may differ by region and provider.

## Operating system support

The ranked identity is a **Linux** Flatpak for x86-64 and ARM64. Flathub describes its interface as adaptive for desktop and mobile Linux form factors. No Windows or macOS release of this exact product was established. The Flatpak ref, process, and image path below scope the Linux desktop card.

## Endpoint footprint

The [exact Flathub manifest](https://github.com/flathub/de.schmidhuberj.DieBahn/blob/master/de.schmidhuberj.DieBahn.json) declares app ID `de.schmidhuberj.DieBahn`, command `diebahn`, GNOME runtime 50, and upstream release 2.10.1. The upstream [root Meson file](https://gitlab.com/schmiddi-on-mobile/railway/-/raw/master/meson.build) sets the project name to `diebahn` and `bindir` under the installation prefix; its [source install rule](https://gitlab.com/schmiddi-on-mobile/railway/-/raw/master/src/meson.build) copies the built Rust executable with that name into `bindir`. Under the Flatpak `/app` prefix, the image is `/app/bin/diebahn`. Correlate it with the installed Flatpak ref because `diebahn` alone is not a globally unique process name. `~/.var/app/de.schmidhuberj.DieBahn/` is the conventional per-user data root, not an executable selector.

## Network telemetry

The [manifest](https://github.com/flathub/de.schmidhuberj.DieBahn/blob/master/de.schmidhuberj.DieBahn.json) grants `--share=network`, consistent with retrieving routes and delays from transport providers. Provider hosts vary by journey and integration; no product-exclusive domain was verified as necessary for presence. Correlate network requests with the exact Flatpak ref, image path, destination, and user action. A train operator's domain can also be contacted by a browser or another planner.

## Signing certificates

No product-specific executable-signing certificate or signer subject was verified for this Linux Flatpak. The Flathub app ID and source manifest establish the distribution identity, while the installed Flatpak remote and ref establish local provenance. These are separate from an executable leaf certificate.

## Company and iconography

The [Flathub listing](https://flathub.org/apps/de.schmidhuberj.DieBahn) credits **Julian Schmidhuber**, and the [upstream project](https://gitlab.com/schmiddi-on-mobile/railway) was created on **17 March 2022**. That is a project date, not an incorporation date. No incorporated publisher, founding year, or country of origin for a company was established. The listing displays Railway's travel-themed icon and screenshots; visual similarity cannot replace package-ref verification.

## Analyst notes

Presence establishes a journey-planning client, not which routes or locations a user searched. Confirm Flatpak installation scope, ref, version, process image, and user session. A standalone `diebahn` process or provider URL is only a lead until those identities align.

## TPRM intake considerations

**Potential risk.** Journey searches, bookmarks, timing, and origin/destination pairs may reveal travel patterns. Third-party transport providers can receive request data; the network permission and provider integration expand the data-flow surface. Updates depend on the Flathub build and upstream release cadence.

**Questions and evidence to request.** Ask which itinerary data is retained locally or sent to each provider, whether precise location is used, and how bookmarks are protected and deleted. Request a privacy policy, provider and subprocessor inventory, update and vulnerability process, incident contact, support commitment, and the approved Flatpak remote and version. Review whether travel data is appropriate on managed endpoints.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T16:41:39Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month threat or malware report was established as specifically affecting this exact Railway Flatpak. Transport-provider incidents and similarly named products are outside this application identity.

## Sources

- [Exact Railway Flathub app](https://flathub.org/apps/de.schmidhuberj.DieBahn) (Third party; app ID, author, Linux architecture, purpose and icon; reviewed 2026-12-28T16:41:33Z)
- [Exact Flathub build manifest](https://github.com/flathub/de.schmidhuberj.DieBahn/blob/master/de.schmidhuberj.DieBahn.json) (Third party package source; command, upstream release and network permission; reviewed 2026-12-28T16:41:33Z)
- [Upstream Railway project](https://gitlab.com/schmiddi-on-mobile/railway) (First party; project and 2022 creation date; reviewed 2026-12-28T16:41:33Z)
- [Upstream Meson project identity and bindir](https://gitlab.com/schmiddi-on-mobile/railway/-/raw/master/meson.build) (First party; product name and installation prefix; reviewed 2026-12-28T16:41:33Z)
- [Upstream Rust executable install rule](https://gitlab.com/schmiddi-on-mobile/railway/-/raw/master/src/meson.build) (First party; executable `diebahn` installed into bindir; reviewed 2026-12-28T16:41:33Z)
- [Flatpak per-user data convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party platform guidance; context only; reviewed 2026-12-28T16:41:33Z)
