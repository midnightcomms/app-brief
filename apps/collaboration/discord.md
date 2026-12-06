---
title: Discord
slug: discord
category: collaboration
summary: Voice, video, and text communication client organized around servers and direct messages.
vendor: Discord
website: https://discord.com/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:13:06Z'
supported_os:
- name: Windows
  scope: Desktop client; feature and version support follow the linked vendor requirements.
  source: https://discord.com/download
- name: macOS
  scope: Desktop client; feature and version support follow the linked vendor requirements.
  source: https://discord.com/download
- name: Linux
  scope: Desktop client; feature and version support follow the linked vendor requirements.
  source: https://discord.com/download
- name: Android
  scope: Mobile app; feature and version support follow the linked vendor requirements.
  source: https://discord.com/download
- name: iOS
  scope: Mobile app; feature and version support follow the linked vendor requirements.
  source: https://discord.com/download
indicators:
  binaries:
  - value: Discord.exe
    role: Windows application process
    source: https://learn.microsoft.com/en-gb/answers/questions/5892712/how-to-kill-a-unkillable-process
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: Discord
      role: Discord macOS application executable identified in Unit 42 endpoint research
      source: https://unit42.paloaltonetworks.com/threat-assessment-north-korean-threat-groups-2024/
      source_party: third-party
    paths:
    - value: /Applications/Discord.app/Contents/MacOS/Discord
      role: Discord macOS executable path documented in Unit 42 endpoint research
      source: https://unit42.paloaltonetworks.com/threat-assessment-north-korean-threat-groups-2024/
      source_party: third-party
  Linux:
    processes:
    - value: Discord
      role: Flatpak-packaged Discord executable launched by the wrapper
      source: https://github.com/flathub/com.discordapp.Discord/blob/1b4bec9dbbb2460c5a695dcb4b943b3937dcff3a/discord.sh
      source_party: third-party
    paths:
    - value: /app/discord/Discord
      role: Executable path invoked by the Flathub wrapper
      source: https://github.com/flathub/com.discordapp.Discord/blob/1b4bec9dbbb2460c5a695dcb4b943b3937dcff3a/discord.sh
      source_party: third-party
recent_research: []
---

# Discord

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:discord:discord:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Discord). The reviewed NVD application family identifies Discord; unrelated plugins, extensions, and sibling products are excluded.

## Application brief

[Discord](https://discord.com/) is voice, video, and text communication client organized around servers and direct messages. The desktop client can share screens and files and connect users to external communities that are not managed by an enterprise tenant. Features and OS support can vary by package and plan; see the support table below.

## Endpoint footprint

The linked technical source identifies `Discord.exe` on Windows. [Review the source](https://learn.microsoft.com/en-gb/answers/questions/5892712/how-to-kill-a-unkillable-process) alongside the observed file hash and signer. A stable default Windows executable directory was not established from the reviewed sources; confirm the observed `FolderPath` before attribution. The generated searches are presence leads; a filename can be copied or renamed.

On macOS, [Unit 42 endpoint research](https://unit42.paloaltonetworks.com/threat-assessment-north-korean-threat-groups-2024/) identifies the legitimate `Discord` executable at `/Applications/Discord.app/Contents/MacOS/Discord` while documenting malware that replaced it at the same path. The [Homebrew cask](https://formulae.brew.sh/cask/discord) independently confirms the `Discord.app` installation target. A matching path alone cannot establish that the running file is genuine; check its hash and signature.

For the Linux Flatpak, the [Flathub package manifest](https://github.com/flathub/com.discordapp.Discord/blob/1b4bec9dbbb2460c5a695dcb4b943b3937dcff3a/com.discordapp.Discord.yaml) (Third party) identifies `com.discordapp.Discord` as the package and installs a launch wrapper. The [wrapper script](https://github.com/flathub/com.discordapp.Discord/blob/1b4bec9dbbb2460c5a695dcb4b943b3937dcff3a/discord.sh) (Third party) runs `/app/discord/Discord` through `zypak-wrapper`. The `Discord` process and path are scoped to this package build; verify the Flatpak identity and observed image path before attributing a hit to this client.

## Network telemetry

No stable, process-specific service destination was established in the reviewed sources for this profile. The catalog does not turn a homepage or broad vendor domain into an endpoint network indicator. For an investigation, correlate `DeviceNetworkEvents` with the observed process, tenant configuration, proxy logs, and the vendor's current network requirements.

## Signing certificates

No current certificate subject, serial, and fingerprint were verified for the Windows binary from the selected sources. The signing KQL joins observed process hashes to Defender's certificate table; validate the actual signature and trust chain before using it for policy.

## Company and iconography

The product is published under the **Discord** brand. The [official product site](https://discord.com/) is the reference for current company and product iconography. Confirm the contracting legal entity, subsidiaries, and any reseller relationship during intake; this catalog does not redistribute the logo.

## Analyst notes

Confirm the installation owner, package version, path, signer, user, and deployment date. Process-name presence alone does not establish unauthorized use or prove the connected account belongs to the organization.

## TPRM intake considerations

**Potential risk.** Unmanaged servers and direct messages can move work files or screenshots outside approved channels. Assess the actual configuration and access scope before assigning a control rating.

**Questions and evidence to request.**

- Identify the purchased edition, deployment method, administrator or operator roles, devices in scope, and any third-party access. Obtain configuration evidence for SSO, MFA, least privilege, and audit logging where the product supports them.
- Map the data processed: Chat messages, attachments, voice and video metadata, screen shares, and user identifiers. Specify region, retention, deletion, cross-border transfers, and subprocessors; review the DPA if the service is externally hosted.
- Confirm update channel, patch cadence, application or plugin controls, vulnerability disclosure, incident notification, and recovery commitments applicable to this product.
- Test log export and endpoint removal. Define offboarding for accounts, tokens, local software, cached data, and externally stored content.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-05 through 2026-12-05 UTC and associated with the mapped CPE family; checked 2026-12-05T22:59:43Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

No reviewed security or malware research is linked to this profile as of its last updated UTC timestamp. Check current vendor advisories and independent reporting before relying on this list.
