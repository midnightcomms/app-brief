---
title: OpenRGB
slug: openrgb
category: utilities
summary: Cross-platform RGB lighting controller with hardware access, plugins and an optional
  network SDK server.
vendor: Adam Honse / OpenRGB team
website: https://openrgb.org/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:29:48Z'
supported_os:
- name: Windows
  scope: Official desktop availability; executable evidence for this OS, if any, is stated separately.
  source: https://openrgb.org/releases.html
  source_party: first-party
- name: macOS
  scope: Official macOS app; upstream qmake target sets the case-sensitive native executable name.
  source: https://openrgb.org/releases.html
  source_party: first-party
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/org.openrgb.OpenRGB
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: "OpenRGB"
      role: "Official macOS app; upstream qmake target sets the case-sensitive native executable name."
      source: "https://github.com/CalcProgrammer1/OpenRGB/blob/master/OpenRGB.pro"
      source_party: "first-party"
      detect: true
    paths:
    - value: "/Applications/OpenRGB.app/Contents/MacOS/OpenRGB"
      role: "Third-party observed Applications installation; exact path is context only because placement varies"
      source: "https://github.com/vincent-tvincent/AgentKeyboard-abralia/blob/main/experiments/keychron-v3-8k-openrgb-python/README.md"
      source_party: "third-party"
      detect: false
  Linux:
    processes:
    - value: openrgb
      role: Reviewed Flathub launch process
      source: https://gitlab.com/CalcProgrammer1/OpenRGB/-/raw/release_1.1/OpenRGB.pro
      source_party: first-party
    paths:
    - value: /app/bin/openrgb
      role: Reviewed Flathub launch executable image
      source: https://gitlab.com/CalcProgrammer1/OpenRGB/-/raw/release_1.1/OpenRGB.pro
      source_party: first-party
      detect: true
    - value: ~/.var/app/org.openrgb.OpenRGB/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research:
- title: 'OpenRGB: Remote System Compromise via Custom Network Protocol'
  url: https://security.opensuse.org/2026/08/25/openrgb-remote-vulnerabilities.html
  published_utc: '2026-08-25'
  scope_note: SUSE Security Team’s product-specific analysis of three OpenRGB SDK server CVEs.
    Research tested 1.0 release candidates through rc3 and discusses a later hotfix; this Flatpak
    builds 1.1 and server exposure is conditional on starting that mode.
---

# OpenRGB

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=OpenRGB). No exact current NVD CPE was returned for the reviewed OpenRGB product search; similar names and dependencies are excluded.

## Application brief

OpenRGB is a C++/Qt controller for RGB LEDs in compatible motherboards, memory, peripherals and other devices. It detects controllers through USB/HID, SMBus and device-specific interfaces, applies colors/effects and profiles, and can load binary plugins. One product executable implements GUI, SDK client and optional SDK server modes. The reviewed org.openrgb.OpenRGB Flatpak builds upstream release_1.1 with qmake. Its project file lowers the Linux target name to openrgb and installs the target in the prefix bin directory, yielding /app/bin/openrgb for the Flatpak. [Official product](https://openrgb.org/) (First party); [exact Flathub listing](https://flathub.org/apps/org.openrgb.OpenRGB) (Third party).

## Operating system support

- **Windows:** Official desktop availability; executable evidence for this OS, if any, is stated separately. [Source](https://openrgb.org/releases.html) (first-party).
- **macOS:** Official macOS app; upstream qmake target sets the case-sensitive native executable name. [Source](https://openrgb.org/releases.html) (first-party).
- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/org.openrgb.OpenRGB) (third-party).

## Endpoint footprint

**macOS inventory.** Upstream [qmake configuration](https://github.com/CalcProgrammer1/OpenRGB/blob/master/OpenRGB.pro) sets `OpenRGB` as the target for macOS, while its [CI configuration](https://github.com/CalcProgrammer1/OpenRGB/blob/master/.gitlab-ci.yml) produces `OpenRGB.app`. A [third-party integration note](https://github.com/vincent-tvincent/AgentKeyboard-abralia/blob/main/experiments/keychron-v3-8k-openrgb-python/README.md) records `/Applications/OpenRGB.app/Contents/MacOS/OpenRGB`; that install location is context only and should be confirmed locally.

The reviewed [Flatpak manifest](https://github.com/flathub/org.openrgb.OpenRGB/blob/master/org.openrgb.OpenRGB.yaml) declares `openrgb` as its launch command. The Linux process inventory includes `openrgb`, with executable path `/app/bin/openrgb`. The Flatpak per-app data and configuration root is `~/.var/app/org.openrgb.OpenRGB/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

The Flatpak grants network access. OpenRGB can act as an SDK client or, when server mode is enabled, expose its custom unauthenticated TCP protocol on port 6742; SUSE researchers found vulnerable older server builds bound wildcard 0.0.0.0 in server mode. The Flatpak is a GUI package and its manifest alone does not prove that any SDK server is running or that a distro systemd service is installed. Optional integrations, plugins and network-controlled devices may add local-network traffic. Check for a live listener, exact command line and package revision before treating TCP 6742 as an OpenRGB exposure.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **Adam Honse, OpenRGB Team** [on the package listing](https://flathub.org/apps/org.openrgb.OpenRGB) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

OpenRGB is an open-source project led by Adam Honse and its contributors. Its GitLab project was created January 2019; no separate corporation, headquarters or country of origin was established. The official site and releases present OpenRGB branding and platform downloads, while source packaging includes a 128px application icon and a macOS icon. A website or Flathub publisher label is not a certificate signer for a specific binary. [History source](https://gitlab.com/CalcProgrammer1/OpenRGB) (First Party). [Flathub package and icon](https://flathub.org/apps/org.openrgb.OpenRGB) (Third party).

## Analyst notes

Exact chart identity is org.openrgb.OpenRGB. The Flathub manifest builds release_1.1, sets command openrgb, and upstream qmake lowers the Linux target name and installs it under prefix/bin, establishing /app/bin/openrgb. The macOS executable name is sourced from upstream qmake; the observed Applications path is context only. Windows native executable paths remain unreviewed. The GitLab project creation date is 2019-01-29, establishing project start, not a legal entity founding. Adam Honse is the named lead; no country or incorporated company was verified. The upstream project installs qt/org.openrgb.OpenRGB.png and uses OpenRGB.icns on macOS. No Flatpak-specific signing subject was established. NVD exact OpenRGB CPE search returned zero, while NVD product-name search found three product-specific CVEs published 2026-08-26. Their research tested older versions up to 1.0rc3, with a later hotfix; the reviewed 1.1 Flatpak must not be described as proven vulnerable. The high-impact report’s root-run systemd example is a distribution service, not evidence of a root-run Flatpak. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Review the necessity of direct hardware control, USB/HID and SMBus access, device-driver conflicts, system instability and plugin provenance. This Flatpak grants all devices, network and read-only host filesystem access, and declares an automatically downloadable plugin extension. If the SDK server is enabled, restrict binding and clients: SUSE’s August 2026 review found unauthenticated profile-write and memory-handling flaws in older server builds, especially severe where a distro service ran as root. The researched Flathub source is release 1.1, later than the 1.0rc3 hotfix, so vulnerability status must be assessed against this exact binary and its effective server configuration rather than inferred from a shared process name.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**Verified NVD product mentions: at least 3.** These CVEs were published from 2026-06-06 through 2026-12-06 UTC and mention this product explicitly; checked 2026-12-06T20:28:18Z. No current product CPE is mapped, so this is a minimum observed list, not an exhaustive product CVE count. Check the affected edition, OS, and version for each row.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-59683](https://nvd.nist.gov/vuln/detail/CVE-2026-59683) | 2026-08-26 | OpenRGB SDK profile writes combined with attacker-controlled controller strings can enable account or system compromise according to server privileges. | 9.3 (v4.0, CRITICAL) |
| [CVE-2026-59682](https://nvd.nist.gov/vuln/detail/CVE-2026-59682) | 2026-08-26 | An OpenRGB SDK client can use profile operations to overwrite or delete arbitrary files accessible to a running server. | 8.8 (v4.0, HIGH) |
| [CVE-2026-18794](https://nvd.nist.gov/vuln/detail/CVE-2026-18794) | 2026-08-26 | Malformed OpenRGB SDK network messages can exhaust memory or trigger out-of-bounds reads and writes in the server or client. | 8.8 (v4.0, HIGH) |

## Threat intelligence and security research

- [OpenRGB: Remote System Compromise via Custom Network Protocol](https://security.opensuse.org/2026/08/25/openrgb-remote-vulnerabilities.html) (2026-08-25 UTC): SUSE Security Team’s product-specific analysis of three OpenRGB SDK server CVEs. Research tested 1.0 release candidates through rc3 and discusses a later hotfix; this Flatpak builds 1.1 and server exposure is conditional on starting that mode.

## Sources

- [Upstream macOS executable target](https://github.com/CalcProgrammer1/OpenRGB/blob/master/OpenRGB.pro) (First party)
- [Upstream macOS app artifact](https://github.com/CalcProgrammer1/OpenRGB/blob/master/.gitlab-ci.yml) (First party)
- [Observed macOS app path](https://github.com/vincent-tvincent/AgentKeyboard-abralia/blob/main/experiments/keychron-v3-8k-openrgb-python/README.md) (Third party)
- [OpenRGB Flathub package and icon](https://flathub.org/apps/org.openrgb.OpenRGB) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/org.openrgb.OpenRGB/blob/master/org.openrgb.OpenRGB.yaml) (Third party)
- [Product-specific executable mapping](https://gitlab.com/CalcProgrammer1/OpenRGB/-/raw/release_1.1/OpenRGB.pro) (First Party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Platform availability](https://openrgb.org/releases.html) (First party)
- [Publisher or project history](https://gitlab.com/CalcProgrammer1/OpenRGB) (First Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=OpenRGB) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
