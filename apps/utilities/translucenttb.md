---
title: TranslucentTB
slug: translucenttb
category: utilities
summary: Windows taskbar appearance utility that applies transparent, blurred, tinted, or
  acrylic taskbar states.
vendor: Charles Milette
website: https://translucenttb.github.io/
updated: '2026-12-07'
updated_utc: '2026-12-07T01:03:00Z'
supported_os:
- name: Windows
  scope: Windows 10 and 11 desktop utility; Store/MSIX and portable variants have different
    installation paths.
  source: https://github.com/TranslucentTB/TranslucentTB
  source_party: first-party
indicators:
  binaries:
  - value: TranslucentTB.exe
    role: Main taskbar customization process; Store and portable builds share the name.
    source: https://github.com/TranslucentTB/TranslucentTB
    source_party: first-party
  paths:
  - value: C:\Program Files\WindowsApps\28017CharlesMilette.TranslucentTB_
    role: Version-independent Store/MSIX package root prefix; corroborate the full package
      family and path.
    source: https://github.com/TranslucentTB/TranslucentTB/issues/671
    source_party: third-party
  domains: []
  certificates: []
recent_research: []
chart_aliases:
- source_type: windows
  source_id: 9PF4KZ2VN4W9
  name: TranslucentTB - Taskbar Customization Tool
  identity_source: https://www.microsoft.com/en-us/p/translucenttb-taskbar-customization-tool/9pf4kz2vn4w9
  corroboration_source: https://apps.microsoft.com/detail/9PF4KZ2VN4W9
  scope_note: The source chart title and this brief name refer to the same exact store product
    ID; package-scoped endpoint evidence is documented below.
---

# TranslucentTB

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=TranslucentTB). No exact NVD product CPE was established in the reviewed search; similarly named products and unofficial download sites are excluded.

## Application brief

[TranslucentTB](https://github.com/TranslucentTB/TranslucentTB) changes how the Windows taskbar is drawn. It can apply clear, blur, acrylic, or opaque states and switch appearance when Start, Task View, or windows change state. The project distributes a [Microsoft Store application and a portable ZIP](https://github.com/TranslucentTB/TranslucentTB); the Store listing has the product ID `9PF4KZ2VN4W9`. It is a desktop customization utility rather than a remote management agent.

## Endpoint footprint

The main process is `TranslucentTB.exe`. A [Store installation report](https://github.com/TranslucentTB/TranslucentTB/issues/671) observed it under `C:\Program Files\WindowsApps\28017CharlesMilette.TranslucentTB_2021.5.0.0_x64__v826wp6bftszj\`; the path indicator uses the version-independent package prefix. The [project's configuration guide](https://github.com/TranslucentTB/TranslucentTB.github.io/blob/master/config.md) places Store/MSIX `settings.json` under `%LocalAppData%\Packages\28017CharlesMilette.TranslucentTB_v826wp6bftszj\RoamingState`, while portable settings sit next to the executable. This data directory is contextual inventory, not a process-image detection path. Confirm package family, executable hash, installation channel, and signer before assigning ownership to a hit.

## Network telemetry

No stable application service destination was established for this local taskbar utility. A release or support page opened by a user is browser activity, not proof that `TranslucentTB.exe` itself contacted a vendor service. Review process-linked network events only when investigating unexpected traffic.

## Signing certificates

The [project's App Installer manifest](https://github.com/TranslucentTB/TranslucentTB.github.io/blob/master/TranslucentTB.appinstaller) lists MSIX package publisher `CN=04797BBC-C7BB-462F-9B66-331C81E27C0E`; this is package identity, not a fixed current executable certificate thumbprint. The [project's 2024.1 release notes](https://github.com/TranslucentTB/TranslucentTB/releases/tag/2024.1) say Azure Code Signing uses short-lived certificates, so thumbprints rotate. A [third-party 2026.2 signature inspection](https://translucenttb.dev/download/) observed `Charles Milette` on the portable executable; verify the installed Store build's actual file and chain. No current serial and SHA-256 certificate fingerprint is asserted here.

## Company and iconography

The Store publisher is [Charles Milette](https://github.com/TranslucentTB/TranslucentTB), while the source repository credits a broader open-source contributor team. The project has releases dating to [2017](https://github.com/TranslucentTB/TranslucentTB/releases). Its official identity is the TranslucentTB name and taskbar-transparency imagery on the [project site](https://translucenttb.github.io/); do not treat lookalike download pages as authoritative.

## Analyst notes

The process name alone is copyable. Pair it with the Store package family or an approved portable deployment, file hash, signature, and user context. It may launch at logon and interact with Explorer taskbar components as intended; those behaviors need package-specific context before alerting.

## TPRM intake considerations

**Potential risk.** The app changes desktop shell behavior and can run at user logon. Review desktop stability, update provenance, and whether portable installs bypass software inventory controls; it does not itself warrant remote-access classification.

**Questions and evidence to request.** Confirm the exact distribution channel, release cadence, publisher identity, signed package and executable chain, approved versions, and rollback path. Assess whether enterprise policy permits taskbar customization on managed endpoints and whether configuration or logs contain sensitive data. Determine who supports the application, how updates reach endpoints, and how settings and binaries are removed at offboarding.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific security or malware research from the reviewed six-month window was established. This is a research coverage statement, not a claim of zero risk.

## Sources

- [Official project and source code](https://github.com/TranslucentTB/TranslucentTB)
- [Project App Installer manifest](https://github.com/TranslucentTB/TranslucentTB.github.io/blob/master/TranslucentTB.appinstaller)
- [Store package path observation](https://github.com/TranslucentTB/TranslucentTB/issues/671)
