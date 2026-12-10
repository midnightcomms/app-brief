---
title: Xournal++
slug: xournalpp
category: productivity
summary: Pen-oriented handwritten note and PDF annotation application with export, layers, templates, and optional LaTeX support.
vendor: Xournal++ contributors
website: https://xournalpp.github.io/
updated: '2026-12-10'
updated_utc: '2026-12-10T14:11:34Z'
supported_os:
- name: Windows
  scope: Upstream desktop build; Windows executable and signer not reviewed for this chart identity.
  source: https://github.com/xournalpp/xournalpp
  source_party: first-party
- name: macOS
  scope: Upstream desktop build; Mac bundle executable and signing identity not reviewed here.
  source: https://github.com/xournalpp/xournalpp
  source_party: first-party
- name: Linux
  scope: Exact ranked Flathub com.github.xournalpp.xournalpp build at upstream tag v1.3.8.
  source: https://raw.githubusercontent.com/flathub/com.github.xournalpp.xournalpp/master/com.github.xournalpp.xournalpp.yaml
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: xournalpp-wrapper
      role: Main Flatpak command and crash-handling launcher built by the exact upstream release.
      source: https://raw.githubusercontent.com/flathub/com.github.xournalpp.xournalpp/master/com.github.xournalpp.xournalpp.yaml
      source_party: third-party
    - value: xournalpp
      role: Main editor executable launched by the wrapper.
      source: https://raw.githubusercontent.com/xournalpp/xournalpp/v1.3.8/src/CMakeLists.txt
      source_party: first-party
    paths:
    - value: /app/bin/xournalpp-wrapper
      role: Flatpak entry point; upstream v1.3.8 installs target to the bin directory.
      source: https://raw.githubusercontent.com/xournalpp/xournalpp/v1.3.8/src/CMakeLists.txt
      source_party: first-party
    - value: /app/bin/xournalpp
      role: Main editor image installed to bin by the same upstream target.
      source: https://raw.githubusercontent.com/xournalpp/xournalpp/v1.3.8/src/CMakeLists.txt
      source_party: first-party
recent_research: []
---

# Xournal++

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Xournal%2B%2B). Exact CPE for Flathub com.github.xournalpp.xournalpp v1.3.8 was not verified; dependency CPEs excluded.

## Application brief

[Xournal++](https://github.com/xournalpp/xournalpp) is an open-source desktop tool for handwritten notes and annotation over PDF pages. It supports pen input, layers, page templates, audio recording, exports, and optional LaTeX integration. The [exact Flathub manifest](https://raw.githubusercontent.com/flathub/com.github.xournalpp.xournalpp/master/com.github.xournalpp.xournalpp.yaml) builds upstream v1.3.8 using CMake and declares the crash-handling `xournalpp-wrapper` as its launch command. This is a document editor, not a browser-based notes service.

## Operating system support

The [upstream project](https://github.com/xournalpp/xournalpp) lists Windows, macOS, and Linux. This completed chart match covers the Linux Flatpak package only. Other native packages may have different launch directories and signatures.

## Endpoint footprint

The [Flatpak manifest](https://raw.githubusercontent.com/flathub/com.github.xournalpp.xournalpp/master/com.github.xournalpp.xournalpp.yaml) uses `xournalpp-wrapper`. The [same upstream v1.3.8 build definition](https://raw.githubusercontent.com/xournalpp/xournalpp/v1.3.8/src/CMakeLists.txt) compiles both `xournalpp-wrapper` and `xournalpp` and installs each executable to `bin`, giving `/app/bin/xournalpp-wrapper` and `/app/bin/xournalpp` inside the Flatpak. Correlate either process with the package ID and its internal path. The manifest also grants host file-system, audio, and GVfs access and persists `.xournalpp`, which can be relevant when documents are copied from local or network shares. A generic `xournalpp` name alone does not identify the Flathub build.


For **macOS**, an upstream desktop build exists, but no current app-bundle executable or signing identity was reviewed; this card generates no Mac-specific path hunt.

## Network telemetry

The reviewed [manifest](https://raw.githubusercontent.com/flathub/com.github.xournalpp.xournalpp/master/com.github.xournalpp.xournalpp.yaml) does not grant general Flatpak network sharing. It does grant GVfs run-directory and D-Bus access for network shares, so network file activity can still occur through desktop services. No fixed application destination or beacon was established. Review actual document provenance, GVfs mounts, export locations, and child processes instead of generating a speculative domain rule.

## Signing certificates

The Flathub package builds upstream source; its [manifest](https://raw.githubusercontent.com/flathub/com.github.xournalpp.xournalpp/master/com.github.xournalpp.xournalpp.yaml) is not a leaf signing-certificate record. No verified Windows Authenticode signer or macOS Developer ID was found for this exact version and channel. Collect signing metadata from deployed files before using signer-based searches.

## Company and iconography

Xournal++ is maintained by [open-source project contributors](https://github.com/xournalpp/xournalpp), rather than a clearly established incorporated vendor. A [repository profile](https://starmanac.com/repos/xournalpp/xournalpp) dates the GitHub project to **2013** (third party); this is a repository start date, not a corporate founding. Country of origin was not established. The [upstream build](https://raw.githubusercontent.com/xournalpp/xournalpp/master/CMakeLists.txt) installs the `com.github.xournalpp.xournalpp.svg` pen-and-note icon and document MIME icons; these identify the desktop UI visually but are not installation proof.

## Analyst notes

A process hit suggests a note editor was launched, not which PDF was opened, what was written, or whether a file was exported. Review file-open events, `.xopp` and PDF paths, autosaves, exports, GVfs share access, and user context. Since the wrapper exists to handle crashes, both wrapper and editor can appear during one user session.

## TPRM intake considerations

**Potential risk.** Employees can import sensitive PDFs, annotate them, and export copies. Host file-system and GVfs permissions expand the files reachable by the Flatpak; optional LaTeX or plugins add document-processing dependencies.

**Questions and evidence to request.** Confirm approved document classifications, local versus network storage, data retention and backups, export destinations, permitted add-ons, update source, package verification, vulnerability handling, software license, incident contact, and offboarding of saved notes. Distinguish Xournal++ code from bundled runtime and library vulnerabilities.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T14:07:00Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific security or malware report dated in the six-month review window was verified. Dependency update notices are excluded from this product-specific section.

## Sources

- [Xournal++ upstream project](https://github.com/xournalpp/xournalpp) (First party; features and operating systems)
- [Exact Flathub manifest](https://raw.githubusercontent.com/flathub/com.github.xournalpp.xournalpp/master/com.github.xournalpp.xournalpp.yaml) (Third party; package ID, version, launch command, sandbox permissions)
- [Upstream v1.3.8 executable install definition](https://raw.githubusercontent.com/xournalpp/xournalpp/v1.3.8/src/CMakeLists.txt) (First party; both processes and bin paths)
- [Project repository profile](https://starmanac.com/repos/xournalpp/xournalpp) (Third party; repository creation date)
