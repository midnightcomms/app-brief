---
title: Zed
slug: zed
category: developer-tools
summary: GPU-accelerated code editor with language tooling, Git integration, collaboration, terminals, and optional AI features.
vendor: Zed Industries, Inc.
website: https://zed.dev/
updated: '2026-12-10'
updated_utc: '2026-12-10T14:11:34Z'
supported_os:
- name: Windows
  scope: Publisher desktop release; Windows installer process and signer are not reviewed here.
  source: https://zed.dev/download
  source_party: first-party
- name: macOS
  scope: Publisher desktop release; Mac bundle process and signer are not reviewed here.
  source: https://zed.dev/download
  source_party: first-party
- name: Linux
  scope: Exact ranked Flathub dev.zed.Zed package, currently built from upstream Linux release 1.31.0 in the reviewed manifest.
  source: https://raw.githubusercontent.com/flathub/dev.zed.Zed/master/dev.zed.Zed.yaml
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: zed
      role: Main editor binary configured as the Flatpak wrapper target; match exact package ID or path.
      source: https://raw.githubusercontent.com/flathub/dev.zed.Zed/master/dev.zed.Zed.yaml
      source_party: third-party
    - value: zed-wrapper
      role: Flatpak entry wrapper; secondary context and not sufficient by name alone.
      detect: false
      source: https://raw.githubusercontent.com/flathub/dev.zed.Zed/master/dev.zed.Zed.yaml
      source_party: third-party
    paths:
    - value: /app/bin/zed
      role: Main editor target specified in the Flatpak wrapper build configuration.
      source: https://raw.githubusercontent.com/flathub/dev.zed.Zed/master/dev.zed.Zed.yaml
      source_party: third-party
    - value: /app/bin/zed-wrapper
      role: Flatpak wrapper entry point, context only.
      detect: false
      source: https://raw.githubusercontent.com/flathub/dev.zed.Zed/master/dev.zed.Zed.yaml
      source_party: third-party
recent_research: []
---

# Zed

## CPE and vulnerability identity

NVD CPE: **No current product CPE mapped**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Zed%20Industries%20Zed). Historical version-specific Zed CPEs exist, but exact current Flathub release 1.31.0 CPE was not verified.

## Application brief

[Zed](https://zed.dev/) is a desktop code editor built for responsive editing, language-server diagnostics, Git workflows, integrated terminals, collaboration, and optional AI assistance. The [ranked package](https://flathub.org/apps/dev.zed.Zed) is the **`dev.zed.Zed` Linux Flatpak**, not a website visit. Its [manifest](https://raw.githubusercontent.com/flathub/dev.zed.Zed/master/dev.zed.Zed.yaml) imports upstream `zed-linux` release tarballs for x86-64 and ARM64, installs their binaries in `/app/bin`, and wraps the editor for Flatpak integration. Treat extension, terminal, repository, and AI activity as separate workflows rather than inherent proof from the process name.

## Operating system support

The [publisher download page](https://zed.dev/download) offers Windows, macOS, and Linux desktop editions. The endpoint evidence in this brief is confined to the Flathub Linux build. Other distribution channels can use different package paths and signing identities.

## Endpoint footprint

The [manifest](https://raw.githubusercontent.com/flathub/dev.zed.Zed/master/dev.zed.Zed.yaml) declares `zed-wrapper` as the Flatpak command, changes the desktop `Exec` key to `zed-wrapper %U`, and configures that wrapper with `editor_binary=/app/bin/zed`. It installs the upstream `bin/*` into `/app/bin`; the current manifest pins release **1.31.0**. Correlate `zed` with `/app/bin/zed` and `dev.zed.Zed` rather than searching for `zed` alone. The wrapper is supportive context. The Flatpak grants home-directory, network, GPU, SSH-agent, GPG-agent, secrets-service, and host-spawn access, which matters for repository and terminal operations.


The publisher also distributes **macOS** Zed, but its current bundle executable and signer were not reviewed here. The Linux Flatpak path is package-specific.

## Network telemetry

Network destinations depend on configured repositories, Git remotes, extensions, collaboration sessions, and AI providers. The [manifest](https://raw.githubusercontent.com/flathub/dev.zed.Zed/master/dev.zed.Zed.yaml) grants network access and bundles a host-spawn integration; it does not establish a single unique domain or required beacon. Correlate process and Flatpak ID with Git or AI configuration and outbound destinations. Avoid treating traffic to `zed.dev` by itself as installation evidence.

## Signing certificates

The Linux manifest pins upstream release archives with SHA-256. Those checksums and the Flatpak repository establish package provenance, not a publisher-signed executable certificate. A Windows Authenticode signer or Mac Developer ID was not confirmed for the specific builds reviewed. Signer detections should wait for collected package signatures.

## Company and iconography

[Redpoint Ventures' company profile](https://careers.redpoint.com/companies/zed-industries-2) lists **Zed Industries** as founded in **2021** with United States locations (third party). The [Flatpak manifest](https://raw.githubusercontent.com/flathub/dev.zed.Zed/master/dev.zed.Zed.yaml) installs Zed's 512-pixel editor icon under the `dev.zed.Zed` identity; logo similarity is visual context, not endpoint proof.

## Analyst notes

A Zed process can open local code, run terminal commands, use extensions, and communicate with Git or AI services, but presence alone proves none of those actions. Review command lines, Flatpak commit, active workspace, extensions, terminal child processes, repository remotes, AI configuration, and user authorization. Keep the `host-spawn` helper distinct from the editor process to avoid broad false positives.

## TPRM intake considerations

**Potential risk.** Source repositories may contain credentials, customer data, or proprietary code. Extensions and AI features can add vendors and data flows. The Flatpak's home, SSH/GPG agent, secret-service, network, and host command access expands the possible impact of a compromised editor or extension.

**Questions and evidence to request.** Confirm repository and extension policy, approved AI providers and retention, telemetry settings, account and collaboration controls, secret handling, local terminal permissions, software update verification, signing, vulnerability response, auditability, data residency, incident contacts, and offboarding. Record the exact editor build and Flatpak commit.

## CVEs published in the past six months

**NVD count: not established.** No current product CPE was mapped for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T14:07:00Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific security or malware story dated within the six-month review window was verified for the exact packaged release. Earlier Zed advisories remain relevant to version history but are outside this section's date scope.

## Sources

- [Zed publisher site](https://zed.dev/) and [downloads](https://zed.dev/download) (First party; product and platforms)
- [Flathub Zed manifest](https://raw.githubusercontent.com/flathub/dev.zed.Zed/master/dev.zed.Zed.yaml) (Third party; exact ID, version, executable, path, icon, permissions)
- [Redpoint company profile](https://careers.redpoint.com/companies/zed-industries-2) (Third party; founding year and origin)
- [NVD historical CPE entry](https://nvd.nist.gov/products/cpe/detail/1976948?keyword=cpe%3A2.3%3Aa%3Azed&namingFormat=2.3&orderBy=CPEURI&status=FINAL%2CDEPRECATED) (Third party; version-specific identity)
