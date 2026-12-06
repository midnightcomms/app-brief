---
title: Bottles
slug: bottles
category: compatibility
summary: Linux desktop manager for isolated Wine environments that run Windows applications and games.
vendor: The Bottles Contributors
website: https://usebottles.com/
updated: '2026-12-06'
updated_utc: '2026-12-06T14:53:02Z'
supported_os:
- name: Linux
  scope: Native Linux Flatpak application; hosted Windows programs run through Wine inside managed bottles, not on a Windows host.
  source: https://flathub.org/apps/com.usebottles.bottles
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: bottles
      role: Main Flatpak application command
      source: https://github.com/flathub/com.usebottles.bottles/blob/cb31992ff590537bb4ae8dee87988f0391d9c688/com.usebottles.bottles.yml
      source_party: third-party
    - value: bottles-cli
      role: Optional command-line interface, launched on demand
      source: https://docs.usebottles.com/advanced/cli
      source_party: first-party
    paths:
    - value: /app/bin/bottles
      role: Main executable path observed in a Bottles Flatpak traceback
      source: https://github.com/ublue-os/bazzite-dx/issues/221
      source_party: third-party
    - value: /app/bin/bottles-cli
      role: CLI executable path observed in a Bottles project issue
      source: https://github.com/bottlesdevs/Bottles/issues/3623
      source_party: third-party
recent_research: []
---

# Bottles

## CPE and vulnerability identity

NVD CPE: **No current product CPE mapped**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=usebottles). NVD returns usebottles:bottles versions 50 through 51.6, but no maintained CPE mapping for the current 67.x Flathub release was verified; Wine and hosted programs are separate products.

## Application brief

[Bottles](https://flathub.org/apps/com.usebottles.bottles) is a Linux interface for managing Wine environments and running Windows applications and games. Each bottle can have its own runner, dependencies, registry, executable shortcuts, and compatibility settings. The product's [CLI](https://docs.usebottles.com/advanced/cli) can list environments, edit configuration, and launch programs. This makes application presence more complex than a single Linux process: `bottles` identifies the manager, while a child Wine process may represent any Windows program selected by a user.

## Endpoint footprint

The [pinned Flathub manifest](https://github.com/flathub/com.usebottles.bottles/blob/cb31992ff590537bb4ae8dee87988f0391d9c688/com.usebottles.bottles.yml) (Third party) sets app ID `com.usebottles.bottles` and `bottles` as the launch command. A [Bazzite issue traceback](https://github.com/ublue-os/bazzite-dx/issues/221) (Third party) observes `/app/bin/bottles`; a [Bottles issue traceback](https://github.com/bottlesdevs/Bottles/issues/3623) (Third party, user-submitted) observes `/app/bin/bottles-cli`. The [official CLI guide](https://docs.usebottles.com/advanced/cli) documents `flatpak run --command=bottles-cli com.usebottles.bottles`. These paths are within the Flatpak sandbox; the host deployment path and per-user bottle data vary. Corroborate process hits with the Flatpak app ID and installed revision.

## Operating system support

Bottles itself is a [Linux desktop application](https://flathub.org/apps/com.usebottles.bottles). It can run compatible Windows software through Wine, but that does not make Bottles a Windows application. The reviewed profile therefore publishes Linux process and path searches only. A Windows executable running under a bottle needs its own identity, hash, provenance, and risk review.

## Network telemetry

The [Flatpak manifest](https://github.com/flathub/com.usebottles.bottles/blob/cb31992ff590537bb4ae8dee87988f0391d9c688/com.usebottles.bottles.yml) grants network access. Bottles can download runners and dependencies; Windows programs inside a bottle can make their own connections. No stable product-specific runtime domain was verified, so no hostname is promoted to a detector. Attribute observed network events by process tree, bottle name, installed runner, and destination rather than assuming every Wine connection belongs to Bottles itself.

## Signing certificates

No Windows or macOS executable is attributed to this Linux-only profile. A product-specific code-signing certificate subject, serial, and fingerprint for the Flatpak executables were not established. Verify the Flathub remote, package identity, build provenance, and installed revision independently; lack of a certificate inventory does not imply the package is untrusted.

## Company and iconography

The [project's history](https://usebottles.com/posts/2023-10-05-bottles-next-a-new-chapter/) (First party) dates the first release to 2017. [Flathub](https://flathub.org/apps/com.usebottles.bottles) (Third party) lists **The Bottles Contributors** as developer. This is an open-source project, not a verified incorporated vendor; its country of origin was not established from project-scoped public evidence. Flathub displays the Bottles logo and links the official project website; confirm current iconography there without redistributing an unreviewed asset.

## Analyst notes

Presence of Bottles shows capability to run Windows software on Linux, not which application was run. Examine bottle metadata, launched child processes, file hashes, signed Windows binaries where applicable, and user intent. A `bottles-cli` invocation may be administrative or automated. The Flatpak permissions include network access and broad device access; inspect the installed manifest and local overrides before assigning effective access.

## TPRM intake considerations

**Potential risk.** Users can execute arbitrary Windows binaries, import installers, change runners, and download dependencies within Wine environments. This creates supply-chain and patching work across the Bottles manager, runner, and each hosted application. The Flatpak sandbox reduces some exposure but is not a guarantee that hosted code cannot access business data or the network.

**Questions and evidence to request.**

- Identify the business owner, approved Windows applications, installer sources, bottle owners, and whether use on managed Linux endpoints is permitted.
- Record the Flathub remote and revision, Flatpak overrides, filesystem and device grants, runner source, update cadence, and rollback procedure.
- Inventory every hosted executable and its license, signer, hash, vulnerabilities, network destinations, and local data access; define who can import or alter a bottle.
- Request the project's current maintainer and vulnerability reporting contacts, support expectations, incident process, backup and removal plan, and evidence for deletion of bottles and cached installers at offboarding.

## CVEs published in the past six months

**NVD count: not established.** No current product CPE was mapped for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific security or malware research story published within the reviewed six-month window was verified for this profile. This is a search disposition, not a safety verdict. Vulnerabilities in Wine or Windows programs inside a bottle are separate research targets.

## Sources

- [Bottles project site](https://usebottles.com/) (First party)
- [Bottles CLI guide](https://docs.usebottles.com/advanced/cli) (First party)
- [Bottles project history](https://usebottles.com/posts/2023-10-05-bottles-next-a-new-chapter/) (First party)
- [Flathub listing and iconography](https://flathub.org/apps/com.usebottles.bottles) (Third party)
- [Pinned Flathub manifest](https://github.com/flathub/com.usebottles.bottles/blob/cb31992ff590537bb4ae8dee87988f0391d9c688/com.usebottles.bottles.yml) (Third party)
- [Bazzite main executable path report](https://github.com/ublue-os/bazzite-dx/issues/221) (Third party)
- [Bottles CLI executable path report](https://github.com/bottlesdevs/Bottles/issues/3623) (Third party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=usebottles) (Third party)
