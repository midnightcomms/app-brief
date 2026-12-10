---
title: Text Pieces
slug: text-pieces
category: utilities
summary: Linux desktop scratchpad for text transforms, hashes, encodings, JSON and XML formatting, and custom scripts.
vendor: Gleb Smirnov
website: https://gitlab.com/liferooter/textpieces
updated: '2026-12-10'
updated_utc: '2026-12-10T14:11:34Z'
supported_os:
- name: Linux
  scope: Reviewed io.gitlab.liferooter.TextPieces Flatpak built from upstream 4.3.2.
  source: https://github.com/flathub/io.gitlab.liferooter.TextPieces/blob/master/io.gitlab.liferooter.TextPieces.yaml
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: textpieces
      role: Exact Flatpak launch command and application process
      source: https://github.com/flathub/io.gitlab.liferooter.TextPieces/blob/master/io.gitlab.liferooter.TextPieces.yaml
      source_party: third-party
    paths:
    - value: /app/bin/textpieces
      role: Flatpak launcher for the Meson-built application
      source: https://github.com/flathub/io.gitlab.liferooter.TextPieces/blob/master/io.gitlab.liferooter.TextPieces.yaml
      source_party: third-party
    - value: ~/.var/app/io.gitlab.liferooter.TextPieces/
      role: Flatpak per-app data root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Text Pieces

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Text%20Pieces). No exact Gleb Smirnov Text Pieces product CPE found on 2026-12-10.

## Application brief

[Text Pieces](https://flathub.org/apps/io.gitlab.liferooter.TextPieces) is a developer scratchpad for hashing, encoding and decoding, line filtering, JSON/XML formatting, JSON/YAML conversion, and custom script-based text actions. The reviewed [Flathub manifest](https://github.com/flathub/io.gitlab.liferooter.TextPieces/blob/master/io.gitlab.liferooter.TextPieces.yaml) pins upstream version 4.3.2 and builds a Linux desktop Flatpak from Gleb Smirnov's project. User-entered text can include secrets, API responses, or code, so local storage and custom actions matter more than a generic process hit.

## Operating system support

The exact ranked identity is a **Linux** Flatpak `io.gitlab.liferooter.TextPieces`. The reviewed sources did not establish native Windows or macOS releases of this product. The process and path below apply to this Flatpak build; other packages need separate review.

## Endpoint footprint

The [manifest](https://github.com/flathub/io.gitlab.liferooter.TextPieces/blob/master/io.gitlab.liferooter.TextPieces.yaml) declares `textpieces` as the command and builds the upstream Meson project; `/app/bin/textpieces` is the expected Flatpak launch image. It grants access to `~/.local/share/textpieces` and desktop/Flatpak services. That user-data directory is displayed as context, not used as a process path selector. Verify Flatpak app ID and image location before attributing a `textpieces` event.

## Network telemetry

The reviewed manifest does **not** declare `--share=network`; routine text operations are local. A custom script action may still interact with files or tools permitted by the sandbox and user configuration. No product-exclusive remote hostname was verified, so the catalog does not generate a network detector for this app.

## Signing certificates

The Flathub listing names developer **Gleb Smirnov**, but it is not an executable certificate observation. No current signer subject, serial, or leaf fingerprint was verified for this Linux build. Confirm the Flatpak remote, installed commit, and publisher identity on a real endpoint.

## Company and iconography

The [project repository](https://gitlab.com/liferooter/textpieces) and [Flathub listing](https://flathub.org/apps/io.gitlab.liferooter.TextPieces) identify Gleb Smirnov as developer and display the app's text-tool icon. This is an individual open-source project; an incorporation year and country of origin were **not established**. Do not use a Git repository creation date as a company founding date.

## Analyst notes

`textpieces` is a fairly specific process basename, but the Flatpak ID and `/app/bin/textpieces` path should still be checked. Custom scripts can run under the user's privileges within the app's sandbox; the app's existence does not prove any particular script was run or any sensitive text was entered.

## TPRM intake considerations

**Potential risk.** Operators may paste credentials, customer data, logs, and source code into the scratchpad. Custom actions can transform or save that material and may execute user-authored commands within available permissions.

**Questions and evidence to request.** Confirm approved package source and revision, clipboard handling, saved scratchpad retention, permitted custom scripts, access to host data, code-review policy for scripts, update cadence, vulnerability reporting, deletion on offboarding, and whether sensitive text is allowed in the tool.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T13:57:25Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific security or malware research published in the six-month window was verified for Gleb Smirnov's Text Pieces.

## Sources

- [Text Pieces features, publisher, and icon](https://flathub.org/apps/io.gitlab.liferooter.TextPieces) (Third party; reviewed 2026-12-10 UTC)
- [Exact Flathub manifest and permissions](https://github.com/flathub/io.gitlab.liferooter.TextPieces/blob/master/io.gitlab.liferooter.TextPieces.yaml) (Third party; reviewed 2026-12-10 UTC)
- [Project repository](https://gitlab.com/liferooter/textpieces) (First party; reviewed 2026-12-10 UTC)
- [NVD exact-name CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Text%20Pieces) (Third party; reviewed 2026-12-10 UTC)
