---
title: Image Viewer
slug: gnome-loupe
category: graphics
summary: GNOME Image Viewer for inspecting image metadata and making crop, rotate, or flip edits.
vendor: The GNOME Project
website: https://apps.gnome.org/Loupe/
updated: '2026-12-06'
updated_utc: '2026-12-06T20:00:05Z'
supported_os:
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/org.gnome.Loupe
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: loupe
      role: Reviewed Flathub launch process
      source: https://github.com/GNOME/loupe/blob/51.2/src/meson.build
      source_party: first-party
    paths:
    - value: /app/bin/loupe
      role: Reviewed Flathub launch executable image
      source: https://github.com/GNOME/loupe/blob/51.2/src/meson.build
      source_party: first-party
    - value: ~/.var/app/org.gnome.Loupe/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research:
- title: 'CVE-2026-18090: gdk-pixbuf ICNS out-of-bounds read'
  url: https://www.suse.com/security/cve/CVE-2026-18090.html
  published_utc: '2026-09-08'
  scope_note: SUSE marks its SLES/openSUSE 16 loupe packages affected by a gdk-pixbuf image-decoder
    flaw. The advisory does not establish impact on the exact org.gnome.Loupe Flathub build; this
    is dependency and distribution context, not a Loupe upstream code flaw.
---

# Image Viewer

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=GNOME+Loupe). No exact current NVD CPE was returned for the reviewed Image Viewer product search; similar names and dependencies are excluded.

## Application brief

Loupe is GNOME's Image Viewer, built with Rust and GTK/libadwaita. It opens image files, shows metadata, and performs basic edits; GNOME documentation says image decoding uses glycin and its supported formats depend on installed loaders. The reviewed org.gnome.Loupe Flatpak uses the native loupe executable, and upstream Meson copies the Rust output into the bindir, yielding /app/bin/loupe. The product is distinct from its predecessor Eye of GNOME (eog). [Official product](https://apps.gnome.org/Loupe/) (First party); [exact Flathub listing](https://flathub.org/apps/org.gnome.Loupe) (Third party).

## Operating system support

- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/org.gnome.Loupe) (third-party).

## Endpoint footprint

The reviewed [Flatpak manifest](https://github.com/flathub/org.gnome.Loupe/blob/master/org.gnome.Loupe.yml) declares `loupe` as its launch command. The Linux process inventory includes `loupe`, with executable path `/app/bin/loupe`. The Flatpak per-app data and configuration root is `~/.var/app/org.gnome.Loupe/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

The reviewed Flatpak has no --share=network permission and no fixed vendor telemetry destination is established. It does grant host filesystem and GVfs access, so images opened from a network-mounted location can still involve host storage services; such traffic should not automatically be attributed to the loupe process. Check effective Flatpak overrides before treating lack of a manifest network grant as an absolute egress guarantee.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **The GNOME Project** [on the package listing](https://flathub.org/apps/org.gnome.Loupe) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

GNOME began in 1997 with Mexican founders Miguel de Icaza and Federico Mena and is now a global open-source community backed by the US-registered GNOME Foundation. The Loupe application is maintained by Christopher Davis and Sophie Herold; the GNOME app page supplies its current icon and branding. Loupe became a GNOME Core image viewer in 2023, which is distinct from the founding date of its publisher. [History source](https://www.gnome.org/about/) (First Party). [Flathub package and icon](https://flathub.org/apps/org.gnome.Loupe) (Third party).

## Analyst notes

Exact chart identity is org.gnome.Loupe, rendered as Image Viewer. The manifest command loupe plus upstream src/meson.build establish /app/bin/loupe. No signer certificate was verified for the Flatpak. GNOME originated with Mexican founders in 1997 and is now an international project; its separate Foundation is a US nonprofit, which is not the origin country of the project. NVD exact product CPE and recent CVE text searches returned no Loupe-specific match on 2026-12-06. CVE-2026-18090 is a gdk-pixbuf dependency issue that SUSE lists for some distro loupe packages; impact on this exact Flathub build is unverified and is excluded from its product CVE count. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Review handling of untrusted image files and metadata, installed glycin loader versions and sandboxing, broad host-filesystem access in this Flatpak, edits or deletion of sensitive images, exposure of embedded EXIF location data, and the distribution channel used for security fixes. Check any distro-specific image-decoder advisory against the exact Flatpak runtime and bundled libraries before assigning impact.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-06 through 2026-12-06 UTC; checked 2026-12-06T20:00:05Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [CVE-2026-18090: gdk-pixbuf ICNS out-of-bounds read](https://www.suse.com/security/cve/CVE-2026-18090.html) (2026-09-08 UTC): SUSE marks its SLES/openSUSE 16 loupe packages affected by a gdk-pixbuf image-decoder flaw. The advisory does not establish impact on the exact org.gnome.Loupe Flathub build; this is dependency and distribution context, not a Loupe upstream code flaw.

## Sources

- [Image Viewer Flathub package and icon](https://flathub.org/apps/org.gnome.Loupe) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/org.gnome.Loupe/blob/master/org.gnome.Loupe.yml) (Third party)
- [Product-specific executable mapping](https://github.com/GNOME/loupe/blob/51.2/src/meson.build) (First Party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Platform availability](https://apps.gnome.org/Loupe/) (First party)
- [Publisher or project history](https://www.gnome.org/about/) (First Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=GNOME+Loupe) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
