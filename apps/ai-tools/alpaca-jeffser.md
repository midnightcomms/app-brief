---
title: Alpaca
slug: alpaca-jeffser
category: ai-tools
summary: Linux AI client for local Ollama models and optional OpenAI-compatible cloud providers.
vendor: Jeffry Samuel Eduarte Rojas (Jeffser)
website: https://jeffser.com/alpaca/
updated: '2026-12-06'
updated_utc: '2026-12-06T20:37:50Z'
supported_os:
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/com.jeffser.Alpaca
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: python3
      role: Reviewed Flathub launch process
      source: https://github.com/Jeffser/Alpaca/blob/87137b09e34957917aa9cac49ceef9387e337583/src/meson.build
      source_party: first-party
      command_line_marker: /app/bin/alpaca
      require_marker: true
    - source_party: first-party
      value: ollama
      detect: false
      source: https://github.com/Jeffser/Alpaca/blob/87137b09e34957917aa9cac49ceef9387e337583/src/constants.py
      role: Optional locally managed Ollama server; generic process shared with other AI clients.
    paths:
    - source_party: third-party
      value: /app/bin/alpaca
      detect: false
      source: https://github.com/flathub/com.jeffser.Alpaca/blob/master/com.jeffser.Alpaca.yml
      role: Product-specific executable Python script; the required command-line marker for interpreter
        detection.
    - source_party: first-party
      value: /app/bin/alpaca_search_provider
      detect: false
      source: https://github.com/Jeffser/Alpaca/blob/87137b09e34957917aa9cac49ceef9387e337583/src/meson.build
      role: Installed Python search-provider helper; context only because its interpreter image
        is generic.
    - value: ~/.var/app/com.jeffser.Alpaca/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Alpaca

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Jeffser+Alpaca). No exact current NVD CPE was returned for the reviewed Alpaca product search; similar names and dependencies are excluded. NVD exact Jeffser Alpaca and generic Alpaca CPE keyword queries returned no CPE family or product CVE. Exclude Alpaca Markets, the ALPACA TLS technique, Meta Alpaca models and Ollama dependency CVEs without product-scope confirmation.

## Application brief

Jeffser Alpaca is a GTK/libadwaita client for chatting with and managing local Ollama models, external Ollama instances and optional OpenAI-compatible cloud providers. The exact com.jeffser.Alpaca Flatpak builds upstream tag 9.2.5 at pinned commit 87137b09e34957917aa9cac49ceef9387e337583. Meson installs /app/bin/alpaca and /app/bin/alpaca_search_provider as executable Python shebang scripts. Their sustained native image is the Python interpreter, so the product-specific process clue is the /app/bin/alpaca script in the command line; generic python3 alone cannot establish installation. The Flatpak bundles Python libraries for document parsing, image/audio processing and AI APIs, while an optional managed Ollama binary lives in per-user data rather than the app binary directory. [Official product](https://jeffser.com/alpaca/) (First party); [exact Flathub listing](https://flathub.org/apps/com.jeffser.Alpaca) (Third party).

## Operating system support

- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/com.jeffser.Alpaca) (third-party).

## Endpoint footprint

The reviewed [Flatpak manifest](https://github.com/flathub/com.jeffser.Alpaca/blob/master/com.jeffser.Alpaca.yml) declares `alpaca` as its launch command. The Linux process inventory includes `python3`; the pinned build sets its shebang from the Python installation, but the exact interpreter path in the reviewed Flatpak is not established. The Flatpak per-app data and configuration root is `~/.var/app/com.jeffser.Alpaca/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

Additional sourced paths (context only; excluded from detections):

- **Linux context path:** `~/.var/app/com.jeffser.Alpaca/data/alpaca.db` — Unencrypted SQLite store for chats, attachments, preferences and credentials under Flatpak XDG_DATA_HOME. [Source](https://github.com/Jeffser/Alpaca/blob/87137b09e34957917aa9cac49ceef9387e337583/src/sql_manager.py) (First party).
- **Linux context path:** `~/.var/app/com.jeffser.Alpaca/data/ollama_installation/bin/ollama` — Optional self-managed Ollama executable; not always present and not the Alpaca UI image. [Source](https://github.com/Jeffser/Alpaca/blob/87137b09e34957917aa9cac49ceef9387e337583/src/constants.py) (First party).

## Network telemetry

With a local managed Ollama instance, chat traffic can use loopback; an external Ollama instance can be user-configured on another host. Optional cloud AI instances, model pulls, web browsing, YouTube transcript retrieval and user-provided endpoints can connect to many domains, so no single destination establishes Alpaca presence. The Flatpak grants network and all-device access. Correlate connections with python3 plus the /app/bin/alpaca command-line marker, exact Flatpak ID, selected model instance and feature action. Separate Ollama server telemetry from the Alpaca UI and treat prompts, attachment names, API headers and model outputs as sensitive.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **Jeffry Samuel Eduarte Rojas** [on the package listing](https://flathub.org/apps/com.jeffser.Alpaca) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

Alpaca is an independent GPL-3.0 open-source project by Jeffry Samuel Eduarte Rojas, known as Jeffser, with no verified corporate publisher. The GitHub repository dates to May 2024; its project-origin country remains unestablished. The recognizable alpaca/llama artwork identifies this AI client in Flathub but is not certificate evidence. Its cloud AI integrations belong to separate providers and do not imply affiliation with them. [History source](https://api.github.com/repos/Jeffser/Alpaca) (First Party). [Flathub package and icon](https://flathub.org/apps/com.jeffser.Alpaca) (Third party).

## Analyst notes

The first-party GitHub repository was created on 2024-05-11 UTC. Jeffry Samuel describes himself as the primary author and a computer-science student; no company or project-origin country was established. The official security policy says Flatpak is the supported package channel and that local SQLite data is unencrypted. In the pinned source, sql_manager.py names alpaca.db under XDG_DATA_HOME, mapped to ~/.var/app/com.jeffser.Alpaca/data/ on the host. constants.py locates an optional managed Ollama executable under data/ollama_installation/bin/ollama. NVD exact Jeffser Alpaca and generic Alpaca CPE queries returned no product entry; exclude the unrelated ALPACA TLS attack, Alpaca Markets and Meta Alpaca model. No Linux Flatpak signing subject was verified. The generated Defender KQL, Sigma, and LogScale process templates require both the interpreter image and the product-specific command-line marker; the runtime and wrapper paths remain context only.

## TPRM intake considerations

**Potential risk.** Review whether local or external AI instances are allowed, which cloud providers receive prompts and attachments, who supplies API keys, model/download provenance, and the effects of built-in browser, code/terminal, camera, microphone and document-processing features. The vendor security policy states chat data, attachments, API keys and bearer tokens reside in an unencrypted local SQLite database; require endpoint encryption and controlled backups, or exclude regulated content. The Flatpak grants device, microphone/audio and network access. Require model-output review before running commands or sharing files, and validate that the installed build is the officially supported Flatpak channel. Third-party model/provider terms and data-handling policies are separate from Jeffser Alpaca.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-06 through 2026-12-06 UTC; checked 2026-12-06T20:37:50Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence, security, or malware research story from the reviewed six-month window was verified. This is a research disposition, not a safety verdict.

## Sources

- [Alpaca Flathub package and icon](https://flathub.org/apps/com.jeffser.Alpaca) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/com.jeffser.Alpaca/blob/master/com.jeffser.Alpaca.yml) (Third party)
- [Product-specific executable mapping](https://github.com/Jeffser/Alpaca/blob/87137b09e34957917aa9cac49ceef9387e337583/src/meson.build) (First Party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Platform availability](https://github.com/Jeffser/Alpaca/blob/main/SECURITY.md) (First party)
- [Publisher or project history](https://api.github.com/repos/Jeffser/Alpaca) (First Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Jeffser+Alpaca) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
