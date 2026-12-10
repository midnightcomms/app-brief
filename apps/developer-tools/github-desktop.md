---
title: GitHub Desktop
slug: github-desktop
category: developer-tools
summary: Graphical Git client; the Linux Flatpak is a community-packaged fork.
vendor: GitHub, Inc.
website: https://github.com/apps/desktop
updated: '2026-12-10'
updated_utc: '2026-12-10T14:04:57Z'
supported_os:
- name: Windows
  scope: Official GitHub Desktop Windows release; distinct from the Linux community fork and Flathub package.
  source: https://docs.github.com/en/desktop/installing-and-authenticating-to-github-desktop/installing-github-desktop
  source_party: first-party
- name: macOS
  scope: Official GitHub Desktop macOS release; distinct from the Linux community fork and Flathub package.
  source: https://docs.github.com/en/desktop/installing-and-authenticating-to-github-desktop/installing-github-desktop
  source_party: first-party
- name: Linux
  scope: Exact Flathub io.github.shiftey.Desktop community package based on the shiftkey Linux fork; not official GitHub support.
  source: https://flathub.org/apps/io.github.shiftey.Desktop
  source_party: third-party
indicators:
  binaries:
  - value: GitHubDesktop.exe
    role: Official Windows application executable observed in GitHub's Desktop issue tracker
    source: https://github.com/desktop/desktop/issues/22558
    source_party: third-party
  paths:
  - value: C:\Users\*\AppData\Local\GitHubDesktop\app-*\GitHubDesktop.exe
    role: Versioned per-user installation pattern observed in official issue tracker; package and version should be corroborated
    source: https://github.com/desktop/desktop/issues/22558
    source_party: third-party
  domains: []
  certificates: []
platform_indicators:
  macOS:
    paths:
    - value: /Applications/GitHub Desktop.app/
      role: Official macOS application bundle location documented in GitHub's known-issues guide
      source: https://github.com/desktop/desktop/blob/development/docs/known-issues.md
      source_party: first-party
  Linux:
    processes:
    - value: github-desktop
      role: Actual Electron executable launched by exact community Flatpak wrapper
      source: https://github.com/flathub/io.github.shiftey.Desktop/blob/master/io.github.shiftey.Desktop.yaml
      source_party: third-party
    paths:
    - value: /app/github-desktop/github-desktop
      role: Exact Linux Flatpak executable target in wrapper script
      source: https://github.com/flathub/io.github.shiftey.Desktop/blob/master/io.github.shiftey.Desktop.yaml
      source_party: third-party
    - value: /app/bin/start-github-desktop
      role: Exact Linux Flatpak launch wrapper
      source: https://github.com/flathub/io.github.shiftey.Desktop/blob/master/io.github.shiftey.Desktop.yaml
      source_party: third-party
    - value: ~/.var/app/io.github.shiftey.Desktop/
      role: Standard per-user Flatpak data root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
windows_process_path_guard: true
recent_research:
- title: GitHub Desktop Ignore File can write outside a repository and enable command execution
  url: https://github.com/desktop/desktop/security/advisories/GHSA-f4gx-53p6-27gv
  published_utc: '2026-09-24'
  scope_note: Official GitHub Desktop advisory patched in 3.6.6; applicability to the older community Linux fork is not verified.
- title: Hackers flood GitHub with fake Windows apps to spread infostealers
  url: https://www.bleepingcomputer.com/news/security/hackers-flood-github-with-fake-windows-apps-in-clickfix-attacks/
  published_utc: '2026-12-07'
  scope_note: Fake repositories impersonated GitHub Desktop among other software; this is download-lure abuse, not evidence the authentic client was compromised.
---

# GitHub Desktop

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=GitHub+Desktop). Exact NVD CPE searches for GitHub Desktop, Shiftkey Desktop, and GitHub Desktop Linux returned zero results on 2026-12-10. The Linux Flatpak is a community packaging of a separate fork; generic Git and GitHub service vulnerabilities are not this package's CVEs.

## Application brief

[GitHub Desktop](https://github.com/apps/desktop) is a graphical Git client for cloning repositories, reviewing changes, committing, branching, and collaborating on pull requests. GitHub [supports Windows and macOS officially](https://docs.github.com/en/desktop/installing-and-authenticating-to-github-desktop/installing-github-desktop). The exact Linux chart item is `io.github.shiftey.Desktop`, a [community Flatpak](https://flathub.org/apps/io.github.shiftey.Desktop) built from [shiftkey's Linux fork](https://github.com/shiftkey/desktop). Flathub explicitly states the package is not verified by, affiliated with, or supported by shiftkey. Neither GitHub nor Microsoft officially supports this Linux Flatpak.

## Operating system support

Official GitHub Desktop releases support Windows and macOS. The [Linux fork](https://github.com/shiftkey/desktop) and [Flathub package](https://flathub.org/apps/io.github.shiftey.Desktop) make a third desktop platform available through a separate maintainer and update pipeline. The Linux package listing reviewed on 2026-12-10 was `3.4.13-linux1`, while current official releases have a different version line. Treat package version, support owner, and release channel as separate OS facts; do not infer that an official desktop patch automatically reached the fork.

## Endpoint footprint

For Windows, the official-repository [issue evidence](https://github.com/desktop/desktop/issues/22558) shows `GitHubDesktop.exe` under a versioned `%LOCALAPPDATA%\GitHubDesktop\app-*` directory. [GitHub's known-issues guide](https://github.com/desktop/desktop/blob/development/docs/known-issues.md) refers to `/Applications/GitHub Desktop.app` on macOS. The [exact Linux manifest](https://github.com/flathub/io.github.shiftey.Desktop/blob/master/io.github.shiftey.Desktop.yaml) declares app ID `io.github.shiftey.Desktop`, installs `/app/bin/start-github-desktop`, and has that wrapper execute `/app/github-desktop/github-desktop`. The standard per-user Flatpak root is `~/.var/app/io.github.shiftey.Desktop/`. Require package/OS corroboration because `git`, `github-desktop`, and the brand name can appear in unrelated contexts.

## Network telemetry

GitHub Desktop authenticates to GitHub and transfers repositories over the transport selected by the user; non-GitHub remotes are possible. The Linux [manifest](https://github.com/flathub/io.github.shiftey.Desktop/blob/master/io.github.shiftey.Desktop.yaml) grants `--share=network`. A connection to `github.com` is shared by browsers, Git CLI, CI agents, and many integrations, so no hostname is treated as product-exclusive detection evidence. Correlate a local Desktop process/path with repository operations and the authenticated user before attributing traffic to the GUI.

## Signing certificates

A [third-party Windows package observation](https://addremoveprograms.com/application/githubdesktop/) identified **GitHub, Inc.** as the signer of a 2026 Windows installer; its short-lived certificate is not asserted as the current leaf or as the Linux fork's signer. No product-specific executable signer was verified for the exact Linux Flatpak or the current macOS bundle. Confirm certificate subject and package origin against the installed build. A GitHub repository or Flathub publisher label alone is not executable-signature evidence.

## Company and iconography

GitHub's [company quick facts](https://github-media-downloads.s3.amazonaws.com/GitHub.Quick.Facts.pdf) identify its founding in **February 2008** and headquarters in **San Francisco, United States**. The [Linux fork](https://github.com/shiftkey/desktop) is by the shiftkey community, and the exact [Flathub listing](https://flathub.org/apps/io.github.shiftey.Desktop) states its package is community-provided and unverified by that fork author. No separate incorporation date or country was established for the Linux packager. GitHub Desktop uses the recognizable purple desktop app icon; the Flatpak [manifest](https://github.com/flathub/io.github.shiftey.Desktop/blob/master/io.github.shiftey.Desktop.yaml) installs 32–512 pixel icon assets from the fork. Branding is not sufficient to authenticate a download.

## Analyst notes

Keep the official Windows/macOS binaries and `io.github.shiftey.Desktop` separate in inventory even though they serve the same Git GUI use case. The Linux Flatpak manifest grants broad host filesystem and credential-agent access, which matters when reviewing repository secrets. The 2026 official Desktop security advisory affects official versions prior to 3.6.6; whether the older fork contains the vulnerable code path needs build-specific assessment.

## TPRM intake considerations

**Potential risk.** GitHub Desktop can read and write source trees, use credentials, and push to remote repositories. The [Linux Flatpak permissions](https://github.com/flathub/io.github.shiftey.Desktop/blob/master/io.github.shiftey.Desktop.yaml) include host filesystem access, network, SSH/GPG agent sockets, secret-service access, and all devices. The community package adds a distinct supply-chain and support owner. A stale fork may lag fixes. Malicious repositories and spoofed downloads are relevant threats to developer endpoints.

**Questions and evidence to request.** Record approved repository hosts and data classes, account/SSO controls, token storage, SSH/GPG access, client version and update source per OS, Linux fork maintainer and binary provenance, advisory-to-fork impact assessment, developer workstation file permissions, response owner, and rollback/removal method. Verify any requested exception for the Linux community build separately from official Desktop approval.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T14:04:57Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [GitHub Desktop Ignore File can write outside a repository and enable command execution](https://github.com/desktop/desktop/security/advisories/GHSA-f4gx-53p6-27gv), published 2026-09-24. The advisory describes an ignore-file symlink issue in official GitHub Desktop, patched in 3.6.6. The exact Flathub fork is older, but affected-code equivalence was not verified.
- [Hackers flood GitHub with fake Windows apps to spread infostealers](https://www.bleepingcomputer.com/news/security/hackers-flood-github-with-fake-windows-apps-in-clickfix-attacks/), published 2026-12-07. GitHub Desktop was one of the impersonated app names in fake repositories. This is a distribution lure, not a compromise of GitHub's authentic client or the Flathub package.

## Sources

- [Official GitHub Desktop application](https://github.com/apps/desktop) (First party)
- [Official GitHub Desktop supported OS and installation](https://docs.github.com/en/desktop/installing-and-authenticating-to-github-desktop/installing-github-desktop) (First party)
- [Exact Linux Flatpak listing and community packaging disclaimer](https://flathub.org/apps/io.github.shiftey.Desktop) (Third party)
- [Exact Linux Flathub manifest, wrapper and permissions](https://github.com/flathub/io.github.shiftey.Desktop/blob/master/io.github.shiftey.Desktop.yaml) (Third party)
- [Shiftkey Linux fork](https://github.com/shiftkey/desktop) (Third party)
- [GitHub Desktop Windows executable and path observation](https://github.com/desktop/desktop/issues/22558) (Third party)
- [GitHub's macOS application bundle location](https://github.com/desktop/desktop/blob/development/docs/known-issues.md) (First party)
- [Windows installer signer observation](https://addremoveprograms.com/application/githubdesktop/) (Third party)
- [GitHub company quick facts](https://github-media-downloads.s3.amazonaws.com/GitHub.Quick.Facts.pdf) (First party)
- [Official Desktop security advisory](https://github.com/desktop/desktop/security/advisories/GHSA-f4gx-53p6-27gv) (First party)
- [BleepingComputer impersonation report](https://www.bleepingcomputer.com/news/security/hackers-flood-github-with-fake-windows-apps-in-clickfix-attacks/) (Third party)
- [NVD exact GitHub Desktop CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=GitHub+Desktop) (Third party)
