---
title: Logseq
slug: logseq
category: productivity
summary: Local-first outliner and linked-note desktop application with Markdown or Org-mode graphs, plugins, and optional synchronization.
vendor: Logseq, Inc.
website: https://logseq.com/
updated: '2026-12-10'
updated_utc: '2026-12-10T14:11:34Z'
supported_os:
- name: Windows
  scope: Publisher desktop product; executable and directory not established for the Windows distribution in this review.
  source: https://github.com/logseq/logseq
  source_party: first-party
- name: macOS
  scope: Publisher desktop product; Mac bundle executable and signing identity not established in this review.
  source: https://github.com/logseq/logseq
  source_party: first-party
- name: Linux
  scope: Exact ranked com.logseq.Logseq Flatpak; the manifest pins the 0.10.15 source archive.
  source: https://raw.githubusercontent.com/flathub/com.logseq.Logseq/master/com.logseq.Logseq.yml
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: Logseq
      role: Main Electron image launched by the Flatpak wrapper; correlate with exact Flatpak ID.
      source: https://raw.githubusercontent.com/flathub/com.logseq.Logseq/master/com.logseq.Logseq.yml
      source_party: third-party
    - value: run.sh
      role: Flatpak entry script; may be short lived and is context only.
      detect: false
      source: https://raw.githubusercontent.com/flathub/com.logseq.Logseq/master/com.logseq.Logseq.yml
      source_party: third-party
    paths:
    - value: /app/logseq/Logseq
      role: Exact application image invoked by the Flatpak run script.
      source: https://raw.githubusercontent.com/flathub/com.logseq.Logseq/master/com.logseq.Logseq.yml
      source_party: third-party
    - value: /app/bin/run.sh
      role: Installed Flatpak entry script, context only after launcher handoff.
      detect: false
      source: https://raw.githubusercontent.com/flathub/com.logseq.Logseq/master/com.logseq.Logseq.yml
      source_party: third-party
recent_research:
- title: '[security] RCE via package.json write'
  url: https://github.com/logseq/logseq/issues/13594
  published_utc: '2026-10-05'
  scope_note: Third-party researcher issue, open at review; a conditional local API and file-write report, not a confirmed CVE or blanket exploitation claim.
---

# Logseq

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Logseq). Exact CPE for Flathub com.logseq.Logseq was not verified; do not transfer a generic or different-channel identifier.

## Application brief

[Logseq](https://github.com/logseq/logseq) is a graph-based notes and outlining desktop application. Users create linked blocks in local Markdown or Org-mode files, query and organize their graph, and can enable plugins and synchronization. The [exact Linux Flatpak build](https://raw.githubusercontent.com/flathub/com.logseq.Logseq/master/com.logseq.Logseq.yml) compiles upstream release 0.10.15 into an Electron package and installs it beneath `/app/logseq`; this is distinct from a browser session or another release channel. The manifest enables plugins and production file sync at build time.

## Operating system support

The [publisher's project](https://github.com/logseq/logseq) provides desktop builds for Windows, macOS, and Linux. Endpoint indicators below are verified only for the ranked Linux Flatpak. The [October researcher issue](https://github.com/logseq/logseq/issues/13594) discusses all three desktop platforms, but does not establish their packaged binary paths.

## Endpoint footprint

The [manifest](https://raw.githubusercontent.com/flathub/com.logseq.Logseq/master/com.logseq.Logseq.yml) sets `run.sh` as the Flatpak command. Its generated script invokes `zypak-wrapper.sh /app/logseq/Logseq`, and build steps install that Electron image at `/app/logseq/Logseq` plus the launcher at `/app/bin/run.sh`. Search for `Logseq` together with the Flatpak ID or image path. `/app` is an internal sandbox path and the same process name can occur in other channels. The Flatpak grants home-directory access, GPU, audio, network, and SSH-agent access for remote graphs; these permissions define possible access, not evidence of actual use.


The publisher also offers **macOS** Logseq Desktop, but this review did not establish its current app-bundle executable or signing identity. Validate Mac builds separately.

## Network telemetry

Graph synchronization, remote Git graphs, plugin downloads, and update behavior depend on user settings. The [manifest's network and SSH-agent permissions](https://raw.githubusercontent.com/flathub/com.logseq.Logseq/master/com.logseq.Logseq.yml) support these workflows, but no fixed destination or transport was established for this package. Correlate the `Logseq` process with per-user configured destinations, graph file access, and plugin activity. Do not treat a DNS hit for `logseq.com` as installation proof.

## Signing certificates

The Flathub build compiles a pinned upstream archive; the reviewed [manifest](https://raw.githubusercontent.com/flathub/com.logseq.Logseq/master/com.logseq.Logseq.yml) establishes source provenance but no Windows Authenticode signer, Mac Developer ID, or publisher-signed leaf certificate for this Flatpak image. Confirm signing for the specific deployment channel before using signer predicates.

## Company and iconography

[CB Insights](https://www.cbinsights.com/company/logseq) describes **Logseq, Inc.** as founded in **2020** and based in New York, **United States** (third party). The [Flatpak manifest](https://raw.githubusercontent.com/flathub/com.logseq.Logseq/master/com.logseq.Logseq.yml) installs `com.logseq.Logseq.svg` as the app icon; the mark helps catalog recognition but does not verify a running process.

## Analyst notes

An endpoint hit means the application may be present; it does not establish which graph was opened or whether notes synchronized. Review the Flatpak commit, installed version, graph locations, enabled plugins, sync settings, local API state, and user authorization. The [October 2026 report](https://github.com/logseq/logseq/issues/13594) claims a conditional local API file-write route when the API server is running with default empty token configuration; treat it as an open researcher report and validate against the deployed version and configuration.

## TPRM intake considerations

**Potential risk.** Notes can contain business secrets or personal data. Local graphs, plugin code, sync services, Git access, and broad home-directory permissions create different data flows. The exact packaged 0.10.15 version falls within [CERT Polska's affected range](https://cert.pl/en/posts/2026/06/CVE-2026-9279/) for four June 2026 desktop issues.

**Questions and evidence to request.** Document graph and sync hosting, encryption, data residency, plugin governance, API-server defaults, token handling, update and patch cadence, software provenance, vulnerability response, backup and retention, access revocation, and incident contact. Inventory exact installed versions rather than assuming every Logseq distribution has the same exposure.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T14:07:00Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [[security] RCE via package.json write](https://github.com/logseq/logseq/issues/13594) (Third-party researcher, 2026-10-05; open, conditional report involving the desktop local API and file writes).

## Sources

- [Logseq upstream project](https://github.com/logseq/logseq) (First party; product and desktop platforms)
- [Exact Flathub manifest](https://raw.githubusercontent.com/flathub/com.logseq.Logseq/master/com.logseq.Logseq.yml) (Third party; package ID, version, process, path, permissions, icon)
- [Logseq company profile](https://www.cbinsights.com/company/logseq) (Third party; founding and origin)
- [CERT Polska Logseq advisory](https://cert.pl/en/posts/2026/06/CVE-2026-9279/) (Third party; dated vulnerability scope)
- [October security researcher issue](https://github.com/logseq/logseq/issues/13594) (Third party; unconfirmed issue scope and date)
