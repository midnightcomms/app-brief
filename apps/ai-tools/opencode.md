---
title: OpenCode
slug: opencode
category: ai-tools
summary: Open source AI coding agent
vendor: Anomaly Innovations Inc.
website: https://opencode.ai
chart_aliases:
- source_type: linux
  source_id: ai.opencode.opencode
  name: OpenCode
  identity_source: https://flathub.org/apps/ai.opencode.opencode
  corroboration_source: https://github.com/flathub/ai.opencode.opencode/blob/master/ai.opencode.opencode.yml
  scope_note: Exact ranked Flathub ai.opencode.opencode Linux desktop package; other channels need separate
    endpoint review.
updated: '2026-12-28'
updated_utc: '2026-12-28T14:13:08Z'
supported_os:
- name: Linux
  scope: Exact ai.opencode.opencode Flathub desktop Flatpak; other distribution builds may use different
    executable paths.
  source: https://flathub.org/apps/ai.opencode.opencode
  source_party: third-party
- name: Windows
  scope: Upstream desktop release; binary and signer not reviewed for this Linux Flatpak selector.
  source: https://opencode.ai/
  source_party: first-party
- name: macOS
  scope: Upstream desktop release; binary and signer not reviewed for this Linux Flatpak selector.
  source: https://opencode.ai/
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: opencode
      role: Exact package launch command; verify the Flatpak ref with process telemetry
      source: https://github.com/flathub/ai.opencode.opencode/blob/master/ai.opencode.opencode.yml
      source_party: third-party
    paths:
    - value: /app/bin/opencode
      role: Exact installed executable path for this Flatpak
      source: https://github.com/flathub/ai.opencode.opencode/blob/master/ai.opencode.opencode.yml
      source_party: third-party
recent_research:
- title: Discovering and exploiting a remote code execution vulnerability in OpenCode (GHSA-632h-h47v-g4x4)
  url: https://securitylabs.datadoghq.com/articles/opencode-upgrade-remote-code-execution/
  published_utc: '2026-09-24'
  scope_note: Datadog describes product-specific OpenCode web-interface upgrade RCE affecting older versions;
    not evidence the current Flatpak release is vulnerable.
- title: ClickFix campaign targets crypto users with AI coding agent
  url: https://www.microsoft.com/en-us/security/blog/2026/12/08/clickfix-campaign-targets-crypto-users-with-ai-coding-agent/
  published_utc: '2026-12-08'
  scope_note: Microsoft documents criminal abuse of legitimate OpenCode on Windows through an attacker-run
    installer; this is not evidence that the ranked Linux Flatpak was compromised.
---

# OpenCode

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:anoma:opencode:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=OpenCode). NVD names Anoma/Anomaly OpenCode across versions; the CPE does not identify the community-built Flatpak or prove the desktop bundle contains the affected CLI component.

## Application brief

The [exact Flathub listing](https://flathub.org/apps/ai.opencode.opencode) and [package manifest](https://github.com/flathub/ai.opencode.opencode/blob/master/ai.opencode.opencode.yml) establish the ranked Linux desktop identity. The Electron desktop app runs an AI coding agent that can inspect and change working trees, invoke tools, and contact a chosen model provider. The ranked Flatpak grants network, home and removable-media access and can address the Flatpak service on the session bus. This is a materially privileged coding tool, not merely a chat window.

## Operating system support

This card covers Linux through the exact Flathub desktop package ai.opencode.opencode. The [publisher platform page](https://opencode.ai/) also documents Windows and macOS desktop releases. Their endpoint executable names, install paths, and signing identities remain unreviewed here.

## Endpoint footprint

The current Flatpak manifest moves the upstream Debian package application tree into /app/main, copies its usr/bin/opencode launcher to /app/bin/opencode, and changes the desktop Exec to that installed path. The process selector names that launcher; inspect process command lines and the Flatpak ref because the Electron child image may differ. Confirm the Flatpak ref, installation scope, remote, commit, and process lineage. A process hit is a presence lead, not proof of authorization.

For macOS, the upstream product offers a separate build, but this review did not verify its package-specific process image, installation path, or current signing subject. The Linux selectors on this page do not identify a Mac installation.

## Network telemetry

Model-provider and repository endpoints depend on the configured provider and project. The manifest grants network access; no single destination proves this Flatpak is installed. Review configured providers, local server exposure, and process lineage.

## Signing certificates

No product-specific Linux executable signer subject or leaf certificate fingerprint was verified. The Flathub manifest establishes package/source identity, not a leaf code-signing certificate. Review the installed Flatpak remote, ref, commit, and distribution trust controls.

## Company and iconography

The [Flathub listing](https://flathub.org/apps/ai.opencode.opencode) attributes this package to Anomaly Innovations Inc. The [listed application icon](https://dl.flathub.org/media/ai/opencode/opencode/f73ed34c5fa64f15b32356fd5aa986cd/icons/128x128/ai.opencode.opencode.png) is a visual identity cue, not an endpoint detector. Publisher attribution on a store listing does not by itself prove that the exact Flatpak ID is vendor controlled. The [Google Play developer panel](https://play.google.com/store/apps/details?id=ai.opencode.mobilecode) identifies Anomaly Innovations, Inc. and provides a Dover, Delaware, United States contact address for its OpenCode companion app. This supports a US developer contact, not a founding date or proof that the Flathub package is publisher-controlled. The listing explicitly labels this Flatpak a community-provided, unverified package.

## Analyst notes

Use the exact Flatpak ID ai.opencode.opencode with the scoped process and path. Generic product names, network activity, or a chart rank alone do not establish installation or authorization. Distinguish this Flatpak from upstream native or alternative repository packages.

## TPRM intake considerations

**Potential risk.** Repository and home-directory access, tool execution, and model-provider data transfer require approval. Datadog documented a 2026 OpenCode web-interface upgrade vulnerability; verify the installed version and server configuration.

**Questions and evidence to request.** Which models and provider endpoints are allowed? Which repositories and secrets can the agent read? Is its local web interface enabled? Who owns package updates and host-spawn permissions? Request publisher identity, package-update ownership, security-reporting process, data retention, and support terms where relevant.

## CVEs published in the past six months

**Verified NVD product mentions: at least 1.** These CVEs were published from 2026-06-28 through 2026-12-28 UTC and mention this product explicitly; checked 2026-12-28T14:02:43Z. Product mentions were reviewed alongside the mapped CPE family, so this is a minimum observed list, not an exhaustive product CVE count. Check the affected edition, OS, and version for each row.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-88624](https://nvd.nist.gov/vuln/detail/CVE-2026-88624) | 2026-09-22 | Missing path validation in the Worktree.remove component of openCode v1.18.26 allows attackers to execute arbitrary recursive directory deletion via a crafted payload. | 9.1 (v3.1, CRITICAL) |

## Threat intelligence and security research

- [Discovering and exploiting a remote code execution vulnerability in OpenCode (GHSA-632h-h47v-g4x4)](https://securitylabs.datadoghq.com/articles/opencode-upgrade-remote-code-execution/) (2026-09-24; third party). Datadog describes product-specific OpenCode web-interface upgrade RCE affecting older versions; not evidence the current Flatpak release is vulnerable.
- [ClickFix campaign targets crypto users with AI coding agent](https://www.microsoft.com/en-us/security/blog/2026/12/08/clickfix-campaign-targets-crypto-users-with-ai-coding-agent/) (2026-12-08; third party). Microsoft documents criminal abuse of legitimate OpenCode on Windows through an attacker-run installer; this is not evidence that the ranked Linux Flatpak was compromised.

## Sources

- [Product or publisher homepage](https://opencode.ai) (First party according to the Flathub product link; purpose and branding; reviewed 2026-12-28 UTC)
- [Exact Flathub desktop listing](https://flathub.org/apps/ai.opencode.opencode) (Third party; package identity, listing publisher and icon; reviewed 2026-12-28 UTC)
- [Exact Flatpak manifest](https://github.com/flathub/ai.opencode.opencode/blob/master/ai.opencode.opencode.yml) (Third party; package ID, launch command, permissions, and build provenance; reviewed 2026-12-28 UTC)
- [Datadog Security Labs OpenCode analysis](https://securitylabs.datadoghq.com/articles/opencode-upgrade-remote-code-execution/) (Third party; product-specific security finding; reviewed 2026-12-28 UTC)
- [Publisher platform support](https://opencode.ai/) (First party; Windows and macOS desktop availability; reviewed 2026-12-28 UTC)
- [OpenCode Google Play developer listing](https://play.google.com/store/apps/details?id=ai.opencode.mobilecode) (Third party platform with developer-supplied contact; US contact address and publisher identity; reviewed 2026-12-28 UTC)
- [Product security research: ClickFix campaign targets crypto users with AI coding agent](https://www.microsoft.com/en-us/security/blog/2026/12/08/clickfix-campaign-targets-crypto-users-with-ai-coding-agent/) (Third party; scoped security finding; reviewed 2026-12-28 UTC)
