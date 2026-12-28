---
title: GNOME Extensions
slug: gnome-extensions
category: utilities
summary: GNOME desktop utility to manage installed shell extensions, settings and update state.
vendor: The GNOME Project
website: https://welcome.gnome.org/en/app/Extensions/
chart_aliases:
- source_type: linux
  source_id: org.gnome.Extensions
  name: Extensions
  identity_source: https://flathub.org/apps/org.gnome.Extensions
  corroboration_source: https://raw.githubusercontent.com/flathub/org.gnome.Extensions/master/org.gnome.Extensions.json
  scope_note: Exact stable Flathub org.gnome.Extensions Linux desktop Flatpak; distribution packages and GNOME Extensions
    browser service are separate identities.
updated: '2026-12-28'
updated_utc: '2026-12-28T16:47:27Z'
supported_os:
- name: Linux
  scope: Exact org.gnome.Extensions Flathub desktop Flatpak for a GNOME session; distro packages use other paths.
  source: https://flathub.org/apps/org.gnome.Extensions
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: gnome-extensions-app
      role: Flathub manifest command for the exact app ID; distinguish native distribution package by Flatpak ref
        and image path
      source: https://raw.githubusercontent.com/flathub/org.gnome.Extensions/master/org.gnome.Extensions.json
      source_party: third-party
    paths:
    - value: /app/bin/gnome-extensions-app
      role: Expected Flatpak application image under the /app prefix, derived from exact manifest command and Flatpak
        install convention
      source: https://raw.githubusercontent.com/flathub/org.gnome.Extensions/master/org.gnome.Extensions.json
      source_party: third-party
    - value: ~/.var/app/org.gnome.Extensions/
      role: Flatpak per-user app data for the exact ID, context only
      detect: false
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
recent_research: []
---

# GNOME Extensions

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=GNOME+Extensions). NVD search did not establish an exact CPE for the reviewed GNOME Extensions product. Similar names and other editions are excluded.

## Application brief

[GNOME's app guide](https://welcome.gnome.org/en/app/Extensions/) describes a local tool for inspecting, enabling, disabling, configuring and removing GNOME Shell extensions. The [Flathub desktop listing](https://flathub.org/apps/org.gnome.Extensions) identifies the exact ranked package. The current [Flathub manifest](https://raw.githubusercontent.com/flathub/org.gnome.Extensions/master/org.gnome.Extensions.json) sets `app-id: org.gnome.Extensions`, launches `gnome-extensions-app`, and grants D-Bus communication with the GNOME session and Shell extension service. That privilege fits its purpose but warrants review of installed extensions and their own code provenance.

## Operating system support

This brief covers **Linux** GNOME desktops running the exact Flathub Flatpak. Distribution package builds may share a process name but use `/usr/bin` and different deployment state; they do not satisfy the Flathub chart identity. There is no macOS or Windows build identified by the sources.

## Endpoint footprint

The [exact manifest](https://raw.githubusercontent.com/flathub/org.gnome.Extensions/master/org.gnome.Extensions.json) names launch command `gnome-extensions-app`. The [GNOME Meson rule](https://gitlab.gnome.org/GNOME/gnome-shell/-/raw/50.0/subprojects/extensions-app/js/meson.build) installs the exact `gnome-extensions-app` launcher to `bindir`; its [project rule](https://gitlab.gnome.org/GNOME/gnome-shell/-/raw/50.0/subprojects/extensions-app/meson.build) sets that under `prefix`, and Flatpak [build documentation](https://docs.flatpak.org/en/latest/flatpak-builder-command-reference.html) uses `/app`, yielding `/app/bin/gnome-extensions-app`. Flatpak [per-app conventions](https://docs.flatpak.org/en/latest/conventions.html) place user data under `~/.var/app/org.gnome.Extensions/`; that directory is context rather than a unique process indicator. A host may show an interpreter such as `gjs` rather than a process basename matching the launcher. Confirm Flatpak ref, remote, commit and command line when interpreting process telemetry.

## Network telemetry

The manifest does not request broad network sharing; extension discovery or updates can involve other GNOME Shell components and user-installed extensions. No product-specific destination is established as a local presence detector. Investigate extension package origin and network activity by the actual process responsible.

## Signing certificates

No code-signing leaf subject or certificate fingerprint exists in the reviewed Linux Flatpak evidence. The manifest and configured Flathub remote establish package/source identity, not a Windows or Apple-style executable signer. Verify installed Flatpak ref, repository, commit and runtime dependencies on the host.

## Company and iconography

[GNOME](https://www.gnome.org/about/) says the project began in **1997** with Miguel de Icaza and Federico Mena. The [GNOME Foundation announcement](https://lists.gnome.org/archives/foundation-announcement/2000-August/msg00132.html) dates the foundation's creation to **2000**, and its [handbook](https://handbook.gnome.org/foundation.html) identifies a US-registered nonprofit governed under California nonprofit law. This is a community project supported by a legal nonprofit, not a conventional application vendor. GNOME's footprint icon and the Extensions app icon represent the desktop family; exact Flatpak ID is the identity anchor.

## Analyst notes

The GUI's presence does not establish which extensions were enabled or whether one executed unsafe code. Review extension UUIDs, version, source, permissions and GNOME Shell logs. Native distro packages and development Flatpaks should be distinguished from stable Flathub `org.gnome.Extensions`.

## TPRM intake considerations

**Potential risk.** Installing extensions changes privileged desktop-shell behavior and may expose screen or session data. A trustworthy manager cannot make an unreviewed extension safe.

**Questions and evidence to request.** Establish who approves extensions, allowed sources and update mechanisms, how extension code is reviewed, and how enterprise policy can disable unwanted additions. Record Flatpak remote trust, release cadence, vulnerability handling, user data, incident-response ownership and rollback procedure. The GNOME Foundation governance model differs from a commercial SaaS vendor intake.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-28 through 2026-12-28 UTC; checked 2026-12-28T16:34:21Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month malware story was established for this exact Flatpak package. Reports about malicious GNOME extensions should be assessed by extension UUID and package source, not attributed automatically to the manager.

## Sources

- [Exact Flathub desktop listing](https://flathub.org/apps/org.gnome.Extensions) (Third party platform; ranked app ID and scope; reviewed 2026-12-28T16:32:27Z)
- [Exact Flathub manifest](https://raw.githubusercontent.com/flathub/org.gnome.Extensions/master/org.gnome.Extensions.json) (Third party package recipe; app ID, command and permissions; reviewed 2026-12-28T16:32:27Z)
- [GNOME Extensions guide](https://welcome.gnome.org/en/app/Extensions/) (First party; purpose and branding; reviewed 2026-12-28T16:32:27Z)
- [GNOME executable install rule](https://gitlab.gnome.org/GNOME/gnome-shell/-/raw/50.0/subprojects/extensions-app/js/meson.build) (First party; exact launcher target and bindir install; reviewed 2026-12-28 UTC)
- [GNOME Meson project rule](https://gitlab.gnome.org/GNOME/gnome-shell/-/raw/50.0/subprojects/extensions-app/meson.build) (First party; prgname and prefix/bindir; reviewed 2026-12-28 UTC)
- [Flatpak build conventions](https://docs.flatpak.org/en/latest/flatpak-builder-command-reference.html) (Third party framework documentation; `/app` install prefix; reviewed 2026-12-28T16:32:27Z)
- [Flatpak data conventions](https://docs.flatpak.org/en/latest/conventions.html) (Third party framework documentation; per-app data; reviewed 2026-12-28T16:32:27Z)
- [GNOME project history](https://www.gnome.org/about/) (First party; 1997 project origin; reviewed 2026-12-28T16:32:27Z)
- [GNOME Foundation announcement](https://lists.gnome.org/archives/foundation-announcement/2000-August/msg00132.html) (First party; 2000 foundation creation; reviewed 2026-12-28T16:32:27Z)
- [GNOME Foundation handbook](https://handbook.gnome.org/foundation.html) (First party; US nonprofit status; reviewed 2026-12-28T16:32:27Z)
