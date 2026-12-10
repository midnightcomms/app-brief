---
title: Jan Desktop
slug: jan-desktop
category: ai-tools
summary: Local-model AI desktop client with an optional local API server and configurable remote providers.
vendor: Jan project
website: https://jan.ai/
chart_aliases:
- source_type: linux
  source_id: ai.jan.Jan
  name: Jan
  identity_source: https://flathub.org/apps/ai.jan.Jan
  corroboration_source: https://github.com/flathub/ai.jan.Jan/blob/master/ai.jan.Jan.yml
  scope_note: Flathub calls this app Jan; the reviewed package installs the Jan Desktop executable as /app/bin/Jan.
updated: '2026-12-10'
updated_utc: '2026-12-10T14:11:34Z'
supported_os:
- name: Windows
  scope: Upstream desktop release; current installer image location and signer were not established.
  source: https://github.com/janhq/jan/releases/tag/v0.8.8
  source_party: first-party
- name: macOS
  scope: Upstream Jan 0.8.5+ on Apple Silicon; path is the vendor-documented application bundle.
  source: https://github.com/janhq/jan/releases/tag/v0.8.5
  source_party: first-party
- name: Linux
  scope: Reviewed ai.jan.Jan Flathub package; the upstream DEB has a different executable path.
  source: https://github.com/flathub/ai.jan.Jan/blob/master/ai.jan.Jan.yml
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: Jan-Desktop
      role: Current upstream macOS desktop executable, distinct from the separately distributed jan CLI
      source: https://github.com/janhq/jan/releases/tag/v0.8.5
      source_party: first-party
    paths:
    - value: /Applications/Jan.app/Contents/MacOS/Jan-Desktop
      role: Vendor-documented app bundle executable at the usual Applications install location
      source: https://github.com/janhq/jan/releases/tag/v0.8.5
      source_party: first-party
  Linux:
    processes:
    - value: Jan
      role: Exact ai.jan.Jan Flatpak launch image; differs from upstream DEB Jan-Desktop
      source: https://github.com/flathub/ai.jan.Jan/blob/master/ai.jan.Jan.yml
      source_party: third-party
    - value: jan-llama-worker
      role: Bundled local-model worker in the reviewed Flatpak build
      source: https://github.com/flathub/ai.jan.Jan/blob/master/ai.jan.Jan.yml
      source_party: third-party
    paths:
    - value: /app/bin/Jan
      role: Flathub launch image installed from the upstream Jan-Desktop build
      source: https://github.com/flathub/ai.jan.Jan/blob/master/ai.jan.Jan.yml
      source_party: third-party
    - value: /app/lib/Jan/resources/bin/jan-llama-worker
      role: Flathub local inference worker image
      source: https://github.com/flathub/ai.jan.Jan/blob/master/ai.jan.Jan.yml
      source_party: third-party
recent_research:
- title: Jan v0.8.5 release notes — local server trusted-host checks and desktop executable rename
  url: https://github.com/janhq/jan/releases/tag/v0.8.5
  published_utc: '2026-10-08'
  scope_note: First-party release note documents a security hardening change to the optional local API server, not a report of exploitation.
---

# Jan Desktop

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Jan%20AI). NVD Jan AI keyword hits identify Sierra Wireless hardware and firmware, not this desktop client; checked 2026-12-10.

## Application brief

[Jan Desktop](https://docs.jan.ai/desktop) is an open-source AI client that runs downloaded foundation models locally, keeps conversations and model files in a configurable data folder, and can connect to optional remote or custom providers. It includes a local OpenAI-compatible API server. Its [stable 0.8.5 release](https://github.com/janhq/jan/releases/tag/v0.8.5) bundles a separate `jan-llama-worker` process and renamed the upstream desktop executable to `Jan-Desktop`; the `jan` command-line agent is distributed separately. The [reviewed Flathub build](https://github.com/flathub/ai.jan.Jan/blob/master/ai.jan.Jan.yml) compiles upstream version 0.8.8 and installs that executable as `/app/bin/Jan`, so process names must be scoped to package type.

## Operating system support

The [vendor distributes](https://github.com/janhq/jan/releases/tag/v0.8.8) Jan for **Windows, macOS, and Linux**. Current macOS local inference requires Apple Silicon; recent Intel Mac builds may open for remote providers but are not a supported local-model configuration. The Linux process and paths on this card are specifically for Flatpak ID `ai.jan.Jan`; the upstream DEB uses `/usr/bin/Jan-Desktop`. A current Windows desktop image path and signing subject were not independently verified, so they are not detection selectors here.

## Endpoint footprint

The [Flathub manifest](https://github.com/flathub/ai.jan.Jan/blob/master/ai.jan.Jan.yml) declares `Jan` as the command, installs `/app/bin/Jan`, and stages `/app/lib/Jan/resources/bin/jan-llama-worker`. Its permissions include network, GPU, display, and audio access. The [vendor data-folder documentation](https://docs.jan.ai/desktop/data-folder) places conversations, model files, logs, and agent workspaces under the Jan data root by default; administrators can move it. Treat user-data paths as context, not process image locations.
On **macOS**, the upstream release note identifies `Jan.app/Contents/MacOS/Jan-Desktop` as the current bundle executable; confirm the bundle at `/Applications/Jan.app` and its signature on the installed host.

## Network telemetry

The [local API server](https://docs.jan.ai/desktop/troubleshooting) normally listens on `127.0.0.1:1337`. Version 0.8.5 added Trusted Hosts checks when a user binds it to `0.0.0.0`; this remains a material configuration decision for managed endpoints. Model downloads and configured remote providers can produce outbound traffic, but no destination domain uniquely establishes Jan installation. Correlate process image and Flatpak ID with server bind address, provider settings, and model-download events.

## Signing certificates

The upstream project and Flathub package identity are publisher context, not an observed current leaf certificate. No Windows Authenticode signer, macOS Team ID, or Flatpak artifact signature was independently verified for the reviewed build. Inspect the installed artifact and package origin before using signing data as a detection condition.

## Company and iconography

Jan is published through the [Jan project](https://github.com/janhq/jan) and [jan.ai](https://jan.ai/); its Jan wordmark and app icon appear on those first-party pages. The reviewed sources did not establish a single incorporated company, founding year, or country that can safely be assigned to the desktop product. Jan's open-source project, its CLI agent, and its web/server offerings have distinct deployment footprints.

## Analyst notes

Do not equate `jan.exe` from the retired bundled CLI with the current desktop app. Linux `/app/bin/Jan` is strong only with Flatpak ID `ai.jan.Jan`; `Jan` alone is a generic human name. The worker is a supporting process and may be absent when local inference has not started. A loopback listener is useful validation context but is not exclusive to Jan.

## TPRM intake considerations

**Potential risk.** Conversations and model files may contain sensitive business data. Optional remote providers can transmit prompts outside the endpoint, and a local API server exposed beyond loopback can make models and conversations reachable to other clients. The nightly Cowork preview can use file and shell tools; it is separate from the stable release and requires its own policy review.

**Questions and evidence to request.** Identify the approved build and package source, model provenance and license, provider allowlist, prompt retention, data-folder encryption and backup, local API bind and Trusted Hosts configuration, update policy, MCP/agent tool permissions, log redaction, GPU-driver dependencies, incident reporting, and offboarding deletion of models and chat history.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T14:03:29Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [Jan v0.8.5 release notes — local server trusted-host checks and desktop executable rename](https://github.com/janhq/jan/releases/tag/v0.8.5) (First party, published 8 October 2026). This is product security and migration guidance, not a report of malicious use.

## Sources

- [Jan Desktop overview and supported platforms](https://docs.jan.ai/desktop) (First party; reviewed 2026-12-10 UTC)
- [Jan 0.8.8 release assets](https://github.com/janhq/jan/releases/tag/v0.8.8) (First party; reviewed 2026-12-10 UTC)
- [Jan 0.8.5 executable and local-server changes](https://github.com/janhq/jan/releases/tag/v0.8.5) (First party; reviewed 2026-12-10 UTC)
- [Jan Flatpak manifest and exact launch images](https://github.com/flathub/ai.jan.Jan/blob/master/ai.jan.Jan.yml) (Third party; reviewed 2026-12-10 UTC)
- [Jan data-folder layout](https://docs.jan.ai/desktop/data-folder) (First party; reviewed 2026-12-10 UTC)
- [Jan Linux Flatpak data location](https://docs.jan.ai/desktop/install/linux) (First party; reviewed 2026-12-10 UTC)
- [NVD exact-product search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Jan%20AI) (Third party; reviewed 2026-12-10 UTC)
