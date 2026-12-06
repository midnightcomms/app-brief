---
title: Resources
slug: resources-system-monitor
category: system-monitoring
summary: GNOME system monitor for hardware utilization, running processes, and application control.
vendor: Jan (nokyan)
website: https://apps.gnome.org/Resources/
updated: '2026-12-06'
updated_utc: '2026-12-06T20:00:05Z'
supported_os:
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/net.nokyan.Resources
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: resources
      role: Reviewed Flathub launch process
      source: https://github.com/flathub/net.nokyan.Resources/blob/master/net.nokyan.Resources.json
      source_party: third-party
    - source_party: third-party
      value: dmidecode
      role: Generic hardware-inspection helper installed by package; context only
      source: https://github.com/flathub/net.nokyan.Resources/blob/master/net.nokyan.Resources.json
      detect: false
    paths:
    - value: /app/bin/resources
      role: Reviewed Flathub launch executable image
      source: https://github.com/flathub/net.nokyan.Resources/blob/master/net.nokyan.Resources.json
      source_party: third-party
    - source_party: third-party
      value: /app/bin/dmidecode
      role: Package-installed generic helper path; context only
      source: https://github.com/flathub/net.nokyan.Resources/blob/master/net.nokyan.Resources.json
      detect: false
    - value: ~/.var/app/net.nokyan.Resources/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Resources

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=nokyan+Resources). No exact current NVD CPE was returned for the reviewed Resources product search; similar names and dependencies are excluded.

## Application brief

Resources displays CPU, memory, GPU/NPU, network-interface, storage, and battery metrics and can enumerate and terminate applications or processes. The reviewed net.nokyan.Resources Flatpak builds a native resources image and separately installs dmidecode for hardware detail. Its broad read-only host and Flatpak-installation access should be assessed in context; observing network throughput does not mean this process owns the traffic. [Official product](https://apps.gnome.org/Resources/) (First party); [exact Flathub listing](https://flathub.org/apps/net.nokyan.Resources) (Third party).

## Operating system support

- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/net.nokyan.Resources) (third-party).

## Endpoint footprint

The reviewed [Flatpak manifest](https://github.com/flathub/net.nokyan.Resources/blob/master/net.nokyan.Resources.json) declares `resources` as its launch command. The Linux process inventory includes `resources`, with executable path `/app/bin/resources`. The Flatpak per-app data and configuration root is `~/.var/app/net.nokyan.Resources/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

The reviewed package grants network access but has no fixed product service or telemetry destination established in the source manifest. Its network graphs show interface activity produced by the system as a whole. Attribute outbound connections to the resources process only if endpoint process/network correlation supports that claim.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **nokyan** [on the package listing](https://flathub.org/apps/net.nokyan.Resources) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

The original Resources project public repository dates to August 2022. GNOME lists maintainer Jan (nokyan) in Saarland, Germany; this is maintainer location, not incorporation. The original repository was archived in May 2026 during the GNOME Incubator transition. Flathub and GNOME display the product icon, which is not signing evidence. [History source](https://api.github.com/repos/nokyan/resources) (Third Party). [Flathub package and icon](https://flathub.org/apps/net.nokyan.Resources) (Third party).

## Analyst notes

The reviewed manifest command is resources, mapped to /app/bin/resources for this Flatpak. It installs /app/bin/dmidecode as a helper, but dmidecode is generic and should not be used alone as a product-specific process detector. The net.nokyan.Resources chart identity must not be silently merged with a later org.gnome.Resources package. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Review exposure of process names, command lines, and hardware inventory to users, the ability to terminate processes, broad read-only host mounts, dmidecode execution, and update ownership. The original nokyan source repository was archived in May 2026 as GNOME incubation proceeded; verify the installed Flatpak revision and any later package-ID transition rather than assuming the GNOME successor is the same build.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-06 through 2026-12-06 UTC; checked 2026-12-06T20:00:05Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence, security, or malware research story from the reviewed six-month window was verified. This is a research disposition, not a safety verdict.

## Sources

- [Resources Flathub package and icon](https://flathub.org/apps/net.nokyan.Resources) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/net.nokyan.Resources/blob/master/net.nokyan.Resources.json) (Third party)
- [Product-specific executable mapping](https://github.com/flathub/net.nokyan.Resources/blob/master/net.nokyan.Resources.json) (Third Party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Platform availability](https://apps.gnome.org/Resources/) (First party)
- [Publisher or project history](https://api.github.com/repos/nokyan/resources) (Third Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=nokyan+Resources) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
