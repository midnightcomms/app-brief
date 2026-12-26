---
title: Contacts
slug: gnome-contacts
category: productivity
summary: GNOME desktop address book for local and connected contact sources.
vendor: The GNOME Project
website: https://apps.gnome.org/Contacts/
chart_aliases:
- source_type: linux
  source_id: org.gnome.Contacts
  name: Contacts
  identity_source: https://flathub.org/apps/org.gnome.Contacts
  corroboration_source: https://github.com/GNOME/gnome-contacts/blob/main/src/meson.build
  scope_note: Exact stable Flathub org.gnome.Contacts package. Distribution and other release channels need separate
    endpoint review.
updated: '2026-12-26'
updated_utc: '2026-12-26T21:28:09Z'
supported_os:
- name: Linux
  scope: Exact org.gnome.Contacts Flathub desktop Flatpak; other packaging can use different executable paths.
  source: https://flathub.org/apps/org.gnome.Contacts
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: gnome-contacts
      role: Exact Flatpak application process image or launch command
      source: https://github.com/flathub/org.gnome.Contacts/blob/master/org.gnome.Contacts.yml
      source_party: third-party
    paths:
    - value: /app/bin/gnome-contacts
      role: Upstream Meson builds and installs gnome-contacts to bindir
      source: https://github.com/GNOME/gnome-contacts/blob/main/src/meson.build
      source_party: first-party
    - value: ~/.var/app/org.gnome.Contacts/
      role: Flatpak per-user application data root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Contacts

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Contacts). The reviewed NVD search returned no exact current CPE for Contacts scoped to this linux package. Similar names, other editions, hardware, and bundled dependencies are excluded.

## Application brief

[The Flathub listing](https://flathub.org/apps/org.gnome.Contacts) and [exact package manifest](https://github.com/flathub/org.gnome.Contacts/blob/master/org.gnome.Contacts.yml) establish the Linux desktop product identity. GNOME Contacts displays, searches, merges, and edits people records from desktop and connected address-book sources. Its product page identifies it as a personal contacts manager. The exact chart identity is the `org.gnome.Contacts` Linux Flatpak, not a browser contacts page or the Evolution Data Server backend.

## Operating system support

This card covers the **Linux** desktop Flatpak `org.gnome.Contacts`. The [package listing](https://flathub.org/apps/org.gnome.Contacts) and [manifest](https://github.com/flathub/org.gnome.Contacts/blob/master/org.gnome.Contacts.yml) establish that OS and channel. Other Linux distribution builds may differ. Native Windows and macOS endpoint indicators were not verified for this exact package and are not claimed here.

## Endpoint footprint

The exact manifest declares `org.gnome.Contacts` and launch command `gnome-contacts`. Upstream Meson builds and installs the `gnome-contacts` executable, yielding `/app/bin/gnome-contacts` for this Flatpak. A separate search-provider executable is part of desktop integration but is not a standalone presence indicator. Validate the Flatpak ref and image path because distribution packages generally use `/usr/bin`. The Flatpak [application conventions](https://docs.flatpak.org/en/latest/conventions.html) place per-user application data under `~/.var/app/org.gnome.Contacts/`; that folder is context rather than an executable indicator.

## Network telemetry

Contact synchronization depends on the user’s configured address-book accounts and may be performed by a shared GNOME Online Accounts or Evolution Data Server process. No universal Contacts destination was verified. Avoid using a CalDAV or CardDAV server hit alone as proof that the Contacts GUI is present.

## Signing certificates

No product-specific Linux executable signer subject or leaf-certificate fingerprint was verified. The [Flathub manifest](https://github.com/flathub/org.gnome.Contacts/blob/master/org.gnome.Contacts.yml) establishes package/source identity, not a code-signing leaf. Confirm the configured Flatpak remote, installed ref, and commit on the endpoint.

## Company and iconography

The GNOME Project publishes Contacts and supplies its person/address-book icon on the GNOME and Flathub pages. GNOME is a community project rather than a separate Contacts company; a product-specific founding year and country were not verified.

## Analyst notes

Use the exact Flatpak ID `org.gnome.Contacts` with the process/path evidence. A hit is a presence lead rather than proof of authorized use. The process may be absent when the app is installed but not running. Verify the Flatpak ref, installation scope, remote, commit, and package version on the host.

## TPRM intake considerations

**Potential risk.** Address books can contain employee, customer, and personal data. Sync connectors and desktop search can expand access to those records.

**Questions and evidence to request.** Identify source address books, data ownership and lawful basis, sync destinations, account permissions, local retention, search indexing, contact export controls, update ownership, and offboarding deletion.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-26 through 2026-12-26 UTC; checked 2026-12-26T21:28:01Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No security or malware article in the six months before this review was verified as specifically analyzing this exact application. This is a research coverage statement, not a safety guarantee.

## Sources

- [Product page](https://apps.gnome.org/Contacts/) (First party; function, branding; reviewed 2026-12-26 UTC)
- [Exact Flathub desktop listing](https://flathub.org/apps/org.gnome.Contacts) (Third party; package identity and publisher listing; reviewed 2026-12-26 UTC)
- [Current exact Flatpak manifest](https://github.com/flathub/org.gnome.Contacts/blob/master/org.gnome.Contacts.yml) (Third party; ID, launch command, permissions; reviewed 2026-12-26 UTC)
- [Upstream source or executable build rule](https://github.com/GNOME/gnome-contacts/blob/main/src/meson.build) (First party; source implementation or install rule; reviewed 2026-12-26 UTC)
- [Flatpak application conventions](https://docs.flatpak.org/en/latest/conventions.html) (Third party; `/app` prefix and per-app data; reviewed 2026-12-26 UTC)
- [Executable installation evidence](https://github.com/GNOME/gnome-contacts/blob/main/src/meson.build) (First party; product-scoped target and path derivation; reviewed 2026-12-26 UTC)
