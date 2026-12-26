---
title: Kate
slug: kate
category: developer-tools
summary: KDE programmer text editor with projects, language tooling, terminal, and plugins.
vendor: KDE community / KDE e.V.
website: https://kate-editor.org/
chart_aliases:
- source_type: linux
  source_id: org.kde.kate
  name: Kate
  identity_source: https://flathub.org/apps/org.kde.kate
  corroboration_source: https://github.com/flathub/org.kde.kate/blob/master/org.kde.kate.json
  scope_note: Exact stable Flathub org.kde.kate package. Distribution and other release channels need separate endpoint
    review.
updated: '2026-12-26'
updated_utc: '2026-12-26T21:28:09Z'
supported_os:
- name: Linux
  scope: Exact org.kde.kate Flathub desktop Flatpak; other packaging can use different executable paths.
  source: https://flathub.org/apps/org.kde.kate
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: kate-bin
      role: Exact Flatpak application process image or launch command
      source: https://github.com/flathub/org.kde.kate/blob/master/org.kde.kate.json
      source_party: third-party
    paths:
    - value: /app/bin/kate-bin
      role: Exact manifest moves the native Kate executable to /app/bin/kate-bin
      source: https://github.com/flathub/org.kde.kate/blob/master/org.kde.kate.json
      source_party: third-party
    - value: /app/bin/kate
      role: Flatpak launcher wrapper; context only
      source: https://github.com/flathub/org.kde.kate/blob/master/org.kde.kate.json
      source_party: third-party
      detect: false
    - value: ~/.var/app/org.kde.kate/
      role: Flatpak per-user application data root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Kate

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:kde:kate:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Kate). NVD dictionary names the Kate product family. Compare affected versions and the exact linux package before attributing a vulnerability; the CPE is not a package receipt.

## Application brief

[The Flathub listing](https://flathub.org/apps/org.kde.kate) and [exact package manifest](https://github.com/flathub/org.kde.kate/blob/master/org.kde.kate.json) establish the Linux desktop product identity. Kate is a KDE text and code editor. It supports projects, syntax highlighting, language-server integration, terminals, Git workflows, and plugins. The chart package is the KDE-verified Linux Flatpak `org.kde.kate`. KTextEditor and KSyntaxHighlighting are related components, not interchangeable installed-app identities.

## Operating system support

This card covers the **Linux** desktop Flatpak `org.kde.kate`. The [package listing](https://flathub.org/apps/org.kde.kate) and [manifest](https://github.com/flathub/org.kde.kate/blob/master/org.kde.kate.json) establish that OS and channel. Other Linux distribution builds may differ. Native Windows and macOS endpoint indicators were not verified for this exact package and are not claimed here.

## Endpoint footprint

The exact manifest declares command `kate` but moves the built executable to `/app/bin/kate-bin` and installs an `/app/bin/kate` wrapper that executes it. Upstream CMake builds the Kate executable. The native process image for this Flatpak is `kate-bin`; the wrapper path is context only. Confirm the installed package ref to avoid confusing distro Kate or another `kate` named binary. The Flatpak [application conventions](https://docs.flatpak.org/en/latest/conventions.html) place per-user application data under `~/.var/app/org.kde.kate/`; that folder is context rather than an executable indicator.

## Network telemetry

Editing local files can be offline. Git remotes, language servers, remote-file plugins, and downloads can generate project-specific network traffic. No stable exclusive Kate service destination was established; correlate destination, plugin, project, and process.

## Signing certificates

No product-specific Linux executable signer subject or leaf-certificate fingerprint was verified. The [Flathub manifest](https://github.com/flathub/org.kde.kate/blob/master/org.kde.kate.json) establishes package/source identity, not a code-signing leaf. Confirm the configured Flatpak remote, installed ref, and commit on the endpoint.

## Company and iconography

KDE community develops Kate and KDE e.V. provides community support. KDE e.V. is a Germany-based nonprofit formed in 1997 according to the KDE timeline. The Kate quill/text icon and screenshots appear on the KDE and Flathub pages.

## Analyst notes

Use the exact Flatpak ID `org.kde.kate` with the process/path evidence. A hit is a presence lead rather than proof of authorized use. The process may be absent when the app is installed but not running. Verify the Flatpak ref, installation scope, remote, commit, and package version on the host.

## TPRM intake considerations

**Potential risk.** Kate may execute language servers, terminal commands, build scripts, and plugins while opening project files. Workspace content and credentials used by Git or remote-file plugins can be sensitive.

**Questions and evidence to request.** Inventory installed plugins and language servers, terminal permissions, project trust policy, Git credential handling, approved remote repositories, sandbox access, update owner, and source-code retention.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-26 through 2026-12-26 UTC and associated with the mapped CPE family; checked 2026-12-26T21:28:01Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

No security or malware article in the six months before this review was verified as specifically analyzing this exact application. This is a research coverage statement, not a safety guarantee.

## Sources

- [Product page](https://kate-editor.org/) (First party; function, branding; reviewed 2026-12-26 UTC)
- [Exact Flathub desktop listing](https://flathub.org/apps/org.kde.kate) (Third party; package identity and publisher listing; reviewed 2026-12-26 UTC)
- [Current exact Flatpak manifest](https://github.com/flathub/org.kde.kate/blob/master/org.kde.kate.json) (Third party; ID, launch command, permissions; reviewed 2026-12-26 UTC)
- [Upstream source or executable build rule](https://github.com/KDE/kate/blob/master/apps/kate/CMakeLists.txt) (First party; source implementation or install rule; reviewed 2026-12-26 UTC)
- [Flatpak application conventions](https://docs.flatpak.org/en/latest/conventions.html) (Third party; `/app` prefix and per-app data; reviewed 2026-12-26 UTC)
- [KDE community timeline](https://timeline.kde.org/) (First party; KDE e.V. history; reviewed 2026-12-26 UTC)
- [Executable installation evidence](https://github.com/flathub/org.kde.kate/blob/master/org.kde.kate.json) (Third party; product-scoped target and path derivation; reviewed 2026-12-26 UTC)
