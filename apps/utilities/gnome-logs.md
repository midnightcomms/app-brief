---
title: Logs
slug: gnome-logs
category: utilities
summary: GNOME Linux desktop viewer for searching and inspecting systemd journal events.
vendor: The GNOME Project
website: https://apps.gnome.org/Logs/
chart_aliases:
- source_type: linux
  source_id: org.gnome.Logs
  name: Logs
  identity_source: https://flathub.org/apps/org.gnome.Logs
  corroboration_source: https://apps.gnome.org/Logs/
  scope_note: This card covers the org.gnome.Logs desktop Flatpak and its read-only journal permission.
updated: '2026-12-25'
updated_utc: '2026-12-25T16:43:13Z'
supported_os:
- name: Linux
  scope: Exact org.gnome.Logs Flathub Flatpak; distribution builds may have a different image path and permissions.
  source: https://flathub.org/apps/org.gnome.Logs
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: gnome-logs
      role: Exact launch command declared by the org.gnome.Logs Flathub manifest
      source: https://github.com/flathub/org.gnome.Logs/blob/master/org.gnome.Logs.json
      source_party: third-party
    paths:
    - value: /app/bin/gnome-logs
      role: Expected Flatpak launch image from manifest command and standard application prefix
      source: https://github.com/flathub/org.gnome.Logs/blob/master/org.gnome.Logs.json
      source_party: third-party
    - value: /var/log/journal/
      role: Host systemd journal location granted read-only by the Flatpak; shared OS path, not a product-presence indicator
      source: https://github.com/flathub/org.gnome.Logs/blob/master/org.gnome.Logs.json
      source_party: third-party
      detect: false
    - value: ~/.var/app/org.gnome.Logs/
      role: Flatpak per-user data root, not a process image path
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Logs

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=GNOME+Logs). The reviewed NVD keyword search for GNOME Logs returned no exact current application CPE. Similar names, distribution wrappers, and dependencies are excluded.

## Application brief

[Logs](https://apps.gnome.org/Logs/) is GNOME's graphical reader for the systemd journal. It groups journal events by categories such as hardware and applications, supports text search, and lets users inspect event details. The [exact Flathub `org.gnome.Logs` package](https://flathub.org/apps/org.gnome.Logs) is a desktop client; it is distinct from `systemd-journald`, which writes the journal. The application gives a user a convenient view of local operational and security-related events and should be inventoried with its package identity rather than a generic “logs” process name.

## Operating system support

This card covers **Linux**. The [GNOME page](https://apps.gnome.org/Logs/) links the Flathub release, whose manifest declares the Linux desktop command. A distribution package can install the same upstream application under `/usr/bin/gnome-logs` and may use different access controls; the Flatpak path in this card is scoped to `org.gnome.Logs`. No native Windows or macOS release of this exact GNOME product was verified.

## Endpoint footprint

The [exact-package manifest](https://github.com/flathub/org.gnome.Logs/blob/master/org.gnome.Logs.json) declares ID `org.gnome.Logs`, command `gnome-logs`, GNOME runtime 50, and a Meson build of version 50.0. Its sandbox grants read-only access to `/var/log/journal`, which is a host journal directory and must not be used alone for app presence. Flatpak [sets the app build prefix to `/app`](https://docs.flatpak.org/en/latest/conventions.html), making `/app/bin/gnome-logs` the expected launch image. Confirm the Flatpak ref, remote, and installed revision when evaluating a process event.

## Network telemetry

The reviewed manifest does not grant `--share=network`; documented journal browsing is local. No product-exclusive network endpoint was established. The journal may contain URLs and addresses from unrelated processes, so those strings must not be attributed to Logs as connections.

## Signing certificates

No installed executable signing-certificate subject, serial, or fingerprint was verified for this Flatpak. GNOME publisher identity and Flathub app ID are package context rather than a leaf certificate. Validate the installed Flatpak remote and commit.

## Company and iconography

The [GNOME page](https://apps.gnome.org/Logs/) and [Flathub listing](https://flathub.org/apps/org.gnome.Logs) identify **The GNOME Project** as the publisher. The catalog's GNOME history describes a community project, not a standalone Logs company. The product icon and screenshot depict a log-viewing utility; neither is sufficient endpoint evidence.

## Analyst notes

Pair the `gnome-logs` process and `/app/bin/gnome-logs` image path with the exact Flatpak ref. Access to `/var/log/journal` is shared across many system components. A journal entry displayed in the app is evidence about the event's source process, not proof that Logs generated that event.

## TPRM intake considerations

**Potential risk.** Journal records can include user names, host names, command lines, application failures, and other sensitive operational details. The manifest's read-only journal access limits modification through this permission, but the ability to view or export log content still raises local disclosure and handling questions. The app also depends on the GNOME runtime and bundled or host journal libraries.

**Questions and evidence to request.** Establish who may view system logs, whether journal data is subject to retention or privacy controls, approved package remote and revision, sandbox permissions, update and dependency owners, export or support-sharing workflow, audit of privileged access, and removal/rollback procedures.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-25 through 2026-12-25 UTC; checked 2026-12-25T16:29:28Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No security or malware article in the six months before this review was verified as specifically analyzing the `org.gnome.Logs` front end. Threat reports about log clearing, journald, or systemd do not by themselves implicate this viewer.

## Sources

- [GNOME Logs product and icon](https://apps.gnome.org/Logs/) (First party; functionality and product identity; reviewed 2026-12-25 UTC)
- [Exact Flathub desktop package](https://flathub.org/apps/org.gnome.Logs) (Third party; Linux package, publisher, release channel; reviewed 2026-12-25 UTC)
- [Current Flathub manifest](https://github.com/flathub/org.gnome.Logs/blob/master/org.gnome.Logs.json) (Third party; exact ID, command, version, permissions; reviewed 2026-12-25 UTC)
- [Flatpak application prefix and per-app conventions](https://docs.flatpak.org/en/latest/conventions.html) (Third party; package path convention; reviewed 2026-12-25 UTC)
