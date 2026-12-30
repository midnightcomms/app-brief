---
title: Desktop Plus
slug: desktop-plus
category: developer-tools
summary: Community-maintained GitHub Desktop fork with multi-provider accounts, commit search, graph view, and Linux packaging.
vendor: Pol Rivero
website: https://desktop-plus.org/
updated: '2026-12-29'
updated_utc: '2026-12-29T23:44:15Z'
supported_os:
- name: Windows
  scope: Publisher installer; its binary and signer are separate from the reviewed Linux Flatpak.
  source: https://desktop-plus.org/
  source_party: first-party
- name: macOS
  scope: Publisher desktop build; no current Mac bundle or executable was reviewed here.
  source: https://desktop-plus.org/
  source_party: first-party
- name: Linux
  scope: Exact verified Flathub desktop package org.desktop_plus.desktop-plus; other native packages and AppImage have different paths.
  source: https://flathub.org/apps/org.desktop_plus.desktop-plus
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: desktop-plus
      role: Electron app image executed by the exact Flatpak wrapper
      source: https://github.com/flathub/org.desktop_plus.desktop-plus/blob/master/org.desktop_plus.desktop-plus.yaml
      source_party: third-party
    paths:
    - value: /app/desktop-plus/desktop-plus
      role: Unpacked Electron application image called by the Flatpak wrapper
      source: https://github.com/flathub/org.desktop_plus.desktop-plus/blob/master/org.desktop_plus.desktop-plus.yaml
      source_party: third-party
    - value: /app/bin/start-desktop-plus
      role: Flatpak wrapper script installed by the manifest; context only, not the long-lived app image
      source: https://github.com/flathub/org.desktop_plus.desktop-plus/blob/master/org.desktop_plus.desktop-plus.yaml
      source_party: third-party
      detect: false
recent_research: []
---

# Desktop Plus

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Desktop%20Plus). No exact Desktop Plus fork CPE was established; GitHub Desktop and same-name extensions have separate scope.

## Application brief

[Desktop Plus](https://desktop-plus.org/) is a community-maintained fork of GitHub Desktop. It adds commit and history search, a graph view, multiple stashes, repository organization, and integration with GitHub, Bitbucket, GitLab, Codeberg, Forgejo, and Gitea, including self-hosted instances. It can clone and sync repositories, open pull requests, inspect changes, and authenticate to multiple providers. The reviewed chart identity is the [Flathub `org.desktop_plus.desktop-plus` package](https://flathub.org/apps/org.desktop_plus.desktop-plus). The [project README](https://github.com/desktop-plus/desktop-plus/blob/main/README.md) expressly says it is not an official GitHub product.

## Operating system support

The [publisher lists Windows, macOS, and Linux](https://desktop-plus.org/). The process and path indicators here are specific to the Linux Flatpak. Native packages and AppImage distributions can use different images and update behavior.

## Endpoint footprint

The exact [Flathub manifest](https://github.com/flathub/org.desktop_plus.desktop-plus/blob/master/org.desktop_plus.desktop-plus.yaml) declares `command: start-desktop-plus`, copies its unpacked Electron build to `/app/desktop-plus`, installs the wrapper at `/app/bin/start-desktop-plus`, and executes `/app/desktop-plus/desktop-plus` through `zypak-wrapper`. Use the app ID, process path, remote, and installed commit together; a generic process-name hit alone cannot distinguish other packaging channels or renamed copies.

The publisher also offers a macOS build, but a current Mac bundle path and executable image were not reviewed. The Linux Flatpak paths cannot establish macOS presence.

## Network telemetry

Repository operations can connect to user-selected cloud and self-hosted Git hosts. The manifest grants network access, SSH agent and GPG agent sockets, and broad filesystem access. No stable, product-exclusive destination was established. Attribute connections using the process, repository remote, authentication context, and expected developer workflow rather than a fixed domain list.

## Signing certificates

No current Linux Flatpak executable signer or leaf certificate was observed. The [project README](https://github.com/desktop-plus/desktop-plus/blob/main/README.md) credits SignPath Foundation for Windows code signing, but that statement does not establish a signer for this Linux image or every Windows release. Preserve package remote and commit for provenance review.

## Company and iconography

The [verified Flathub listing](https://flathub.org/apps/org.desktop_plus.desktop-plus) names **Pol Rivero** as developer and verifies the `desktop-plus.org` namespace. The reviewed sources do not establish an incorporated company, founding year, or country of origin for this fork. The [publisher's README](https://github.com/desktop-plus/desktop-plus/blob/main/README.md) says its application icon was adapted from Lucide's `git-branch-plus` graphic; it can look similar to other Git client icons.

## Analyst notes

The app can read and modify source repositories, trigger Git hooks inside the sandbox, and use developer credentials through agent sockets. The [Flatpak README](https://github.com/flathub/org.desktop_plus.desktop-plus) warns that hooks needing host-installed programs may fail inside the Flatpak. Review the installed package ID and actual repository remotes before assigning application presence or data flow.

## TPRM intake considerations

**Potential risk.** A multi-provider Git client can access proprietary source code, commit history, and authentication tokens. The reviewed Flatpak requests host filesystem access, network access, device access, and SSH and GPG agent sockets. Its community-maintained fork has a separate update and trust chain from GitHub Desktop.

**Questions and evidence to request.** Confirm approved repository hosts and self-hosted endpoints, credential and SSH-agent handling, token scopes, whether Git hooks or external editors are used, allowed workspace paths, package source and update owner, incident contact, release signing evidence, and procedures for revoking access and clearing local repository copies.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-29 through 2026-12-29 UTC; checked 2026-12-29T23:43:35Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No verified Desktop Plus-specific malware or vulnerability research story was established in the reviewed six-month window. Findings for GitHub Desktop or a similarly named VS Code extension should not be transferred automatically.

## Sources

- [Desktop Plus product site](https://desktop-plus.org/) (First party; capabilities, supported OS)
- [Desktop Plus project README](https://github.com/desktop-plus/desktop-plus/blob/main/README.md) (First party; distribution, independent status, Windows signer claim, icon credit)
- [Flathub listing](https://flathub.org/apps/org.desktop_plus.desktop-plus) (Third party; exact verified Linux chart identity and developer)
- [Flathub manifest](https://github.com/flathub/org.desktop_plus.desktop-plus/blob/master/org.desktop_plus.desktop-plus.yaml) (Third party; image path, wrapper, permissions)
- [Flathub package README](https://github.com/flathub/org.desktop_plus.desktop-plus) (Third party; package provenance and Git hook caveat)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Desktop%20Plus) (Third party; reviewed 2026-12-29 UTC)
