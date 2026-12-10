---
title: GNOME Calendar
slug: gnome-calendar
category: productivity
summary: GNOME desktop calendar for local events and synchronized Google, Nextcloud, and CalDAV calendars.
vendor: The GNOME Project
website: https://apps.gnome.org/Calendar/
updated: '2026-12-10'
updated_utc: '2026-12-10T14:11:34Z'
chart_aliases:
- source_type: linux
  source_id: org.gnome.Calendar
  name: Calendar
  identity_source: https://flathub.org/apps/org.gnome.Calendar
  corroboration_source: https://apps.gnome.org/Calendar/
  scope_note: The GNOME project page labels this product GNOME Calendar and links its exact Flathub listing, whose ranked display name is Calendar.
supported_os:
- name: Linux
  scope: Exact ranked org.gnome.Calendar Flatpak; distro builds can use /usr/bin instead of /app/bin.
  source: https://raw.githubusercontent.com/flathub/org.gnome.Calendar/master/org.gnome.Calendar.json
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: gnome-calendar
      role: Calendar GUI image and Flatpak command
      source: https://raw.githubusercontent.com/flathub/org.gnome.Calendar/master/org.gnome.Calendar.json
      source_party: third-party
    paths:
    - value: /app/bin/gnome-calendar
      role: Observed Flatpak executable path; pair with exact org.gnome.Calendar package ID
      source: https://discussion.fedoraproject.org/t/flatpaks-not-launching-libegl-warning-egl-failed-to-create-dri2-screen/100990
      source_party: third-party
recent_research: []
---

# GNOME Calendar

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=GNOME%20Calendar). Exact GNOME Calendar Flatpak CPE not verified; GNOME Shell and Evolution Data Server components excluded.

## Application brief

[GNOME Calendar](https://apps.gnome.org/Calendar/) lets a Linux desktop user create and edit local events, browse month and week views, and connect online calendars including Google, Nextcloud, and CalDAV/WebDAV. It uses Evolution Data Server for calendar storage and provider integration, so a Calendar UI hit does not identify which remote calendar account is configured. The [GNOME app page](https://apps.gnome.org/Calendar/) links the Flathub release, and the exact ranked package is `org.gnome.Calendar`. It is distinct from the similarly named GNOME Shell calendar-server process.

## Endpoint footprint

The [Flathub manifest](https://raw.githubusercontent.com/flathub/org.gnome.Calendar/master/org.gnome.Calendar.json) declares `command: gnome-calendar` and builds GNOME Calendar 51.0. A [Flatpak crash report](https://discussion.fedoraproject.org/t/flatpaks-not-launching-libegl-warning-egl-failed-to-create-dri2-screen/100990) independently records the running image at `/app/bin/gnome-calendar`. Pair that path with the `org.gnome.Calendar` installed package identity; distro builds can run `gnome-calendar` from `/usr/bin`. The manifest grants D-Bus access to Evolution Data Server and GNOME Online Accounts, which can spawn separate helper processes. Those helpers are context, not unique Calendar detections.

## Network telemetry

The manifest enables network access, but synchronization endpoints depend on the user's account provider and configured CalDAV server. Calendar may operate offline with local calendars. No fixed service domain reliably identifies this app. For an investigation, correlate `gnome-calendar`, Evolution Data Server or GOA context, calendar account configuration, and approved provider. A Google or Nextcloud DNS hit alone is not evidence of this client.

## Signing certificates

The reviewed Flatpak manifest pins GNOME source archives by SHA-256, but an executable leaf signing certificate was not established. Verify the installed Flatpak origin and commit; distro packages have separate package-signing chains. The GNOME Project's name in a listing is not a binary signer assertion.

## Company and iconography

The product is maintained by **The GNOME Project**; its [app page](https://apps.gnome.org/Calendar/) names individual maintainers and shows the first-party calendar icon. The GNOME project and foundation are distinct from a single commercial vendor. A defensible legal founding year and country for the publisher of this exact app were not established in this review. Use app ID, process, and package provenance instead of icon appearance for endpoint attribution.

## Analyst notes

A process hit shows the calendar interface, not which events, accounts, or meeting details were accessed. Verify configured calendar sources, connected-account policy, synchronization logs, and local data before drawing conclusions.

## TPRM intake considerations

**Potential risk.** Calendar entries can contain confidential meeting titles, attendee identities, locations, links, and notes. Sync may send this data to multiple third-party providers through Evolution Data Server and GNOME Online Accounts. The Flatpak has network and cross-component D-Bus access.

**Questions and evidence to request.** Identify approved calendar providers and regions, OAuth scopes, account ownership, local cache encryption, event and attendee data classification, retention, export and deletion behavior, shared calendars, logging, patch cadence for Calendar and Evolution Data Server, and offboarding of connected accounts. Confirm package origin and Flatpak permission overrides.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T13:57:00Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific malware or vulnerability research article in the reviewed six-month window was verified. Calendar-provider incidents should be scoped to the provider, not automatically to GNOME Calendar.

## Sources

- [GNOME Calendar app page](https://apps.gnome.org/Calendar/) (First party; functions, integration, iconography)
- [Exact Flathub manifest](https://raw.githubusercontent.com/flathub/org.gnome.Calendar/master/org.gnome.Calendar.json) (Third party; app ID, command, version, permissions)
- [Observed Flatpak executable path](https://discussion.fedoraproject.org/t/flatpaks-not-launching-libegl-warning-egl-failed-to-create-dri2-screen/100990) (Third party; `/app/bin/gnome-calendar`)
