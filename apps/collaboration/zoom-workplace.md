---
title: Zoom Workplace
slug: zoom-workplace
category: collaboration
summary: Video meetings, team chat, phone, and collaboration through a desktop client.
vendor: Zoom
website: https://www.zoom.com/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:15:38Z'
supported_os:
- name: Windows
  scope: Desktop client; feature and version support follow the linked vendor requirements.
  source: https://support.zoom.com/hc/en/article?id=zm_kb&sysparm_article=KB0060748
- name: macOS
  scope: Desktop client; feature and version support follow the linked vendor requirements.
  source: https://support.zoom.com/hc/en/article?id=zm_kb&sysparm_article=KB0060748
- name: Linux
  scope: Desktop client; feature and version support follow the linked vendor requirements.
  source: https://support.zoom.com/hc/en/article?id=zm_kb&sysparm_article=KB0060748
- name: Android
  scope: Mobile app; feature and version support follow the linked vendor requirements.
  source: https://support.zoom.com/hc/en/article?id=zm_kb&sysparm_article=KB0060748
- name: iOS
  scope: Mobile app; feature and version support follow the linked vendor requirements.
  source: https://support.zoom.com/hc/en/article?id=zm_kb&sysparm_article=KB0060748
- name: iPadOS
  scope: Mobile app; feature and version support follow the linked vendor requirements.
  source: https://support.zoom.com/hc/en/article?id=zm_kb&sysparm_article=KB0060748
indicators:
  binaries:
  - value: Zoom.exe
    role: Windows application process
    source: https://github.com/ScoopInstaller/Extras/blob/master/bucket/zoom.json
  paths: []
  domains: []
  certificates: []
recent_research:
- title: Zoom Clients - Improper Certificate Validation
  url: https://www.zoom.com/en/trust/security-bulletin/zsb-26022/
  published_utc: '2026-10-13'
  scope_note: Zoom reports CVE-2026-108185 in the My Notes feature of certain Workplace
    clients; affected versions span Windows, macOS, Linux, Android, and iOS.
chart_aliases:
- source_type: linux
  source_id: us.zoom.Zoom
  name: Zoom
  identity_source: https://flathub.org/apps/us.zoom.Zoom
  corroboration_source: https://github.com/flathub/us.zoom.Zoom/blob/aa823edec0cec6f9fb2015863ef4b5d087b8843a/us.zoom.Zoom.json
  scope_note: Zoom's desktop documentation calls the current client Zoom Workplace,
    and the Flathub Zoom package installs the vendor's desktop archive.
platform_indicators:
  macOS:
    processes:
    - value: zoom.us
      role: Zoom Workplace macOS desktop process in Palo Alto Networks application-path guidance
      source: https://docs.paloaltonetworks.com/prisma-access-agent/user-guide/configure-forwarding-profiles-to-manage-agent-traffic-panorama
      source_party: third-party
    paths:
    - value: /Applications/zoom.us.app/Contents/MacOS/zoom.us
      role: Zoom Workplace macOS desktop executable; package location may vary
      source: https://docs.paloaltonetworks.com/prisma-access-agent/user-guide/configure-forwarding-profiles-to-manage-agent-traffic-panorama
      source_party: third-party
  Linux:
    processes:
    - value: ZoomLauncher
      role: Main Linux Flatpak executable or launcher for Zoom
      source: https://github.com/flathub/us.zoom.Zoom/blob/aa823edec0cec6f9fb2015863ef4b5d087b8843a/zoom.sh
      source_party: third-party
    paths:
    - value: /app/extra/zoom/ZoomLauncher
      role: Linux Flatpak executable or launcher path for Zoom
      source: https://github.com/flathub/us.zoom.Zoom/blob/aa823edec0cec6f9fb2015863ef4b5d087b8843a/zoom.sh
      source_party: third-party
---

# Zoom Workplace

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:zoom:workplace:*:*:*:*:*:*:*:*`, `cpe:2.3:a:zoom:workplace_desktop:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Zoom+Workplace). Workplace and Workplace Desktop cover the collaboration client; the separate VDI component is excluded.

## Application brief

[Zoom Workplace](https://www.zoom.com/) is video meetings, team chat, phone, and collaboration through a desktop client. The Windows client handles audio, video, screen sharing, meeting invitations, and optional local recordings. Features and OS support can vary by package and plan; see the support table below.

## Endpoint footprint

The community package manifest identifies `Zoom.exe` on Windows. [Review the source](https://github.com/ScoopInstaller/Extras/blob/master/bucket/zoom.json) alongside the observed file hash and signer. A stable default Windows executable directory was not established from the reviewed sources; confirm the observed `FolderPath` before attribution. The generated searches are presence leads; a filename can be copied or renamed.

On macOS, [Palo Alto Networks application-path guidance](https://docs.paloaltonetworks.com/prisma-access-agent/user-guide/configure-forwarding-profiles-to-manage-agent-traffic-panorama) identifies Zoom's main desktop executable as `zoom.us` at `/Applications/zoom.us.app/Contents/MacOS/zoom.us`. Zoom's [own macOS exclusion guide](https://support.zoom.com/hc/en/article?id=zm_kb&sysparm_article=KB0058758) lists additional helper app bundles and plugin locations, which are not interchangeable with the main process. Confirm the installed package and its path, especially for VDI or managed variants.

On Linux, The Flathub zoom launcher executes /app/extra/zoom/ZoomLauncher, and the manifest installs the Zoom archive under /app/extra/zoom. This is a Flatpak launcher observation, not an inventory of every Zoom subprocess. Corroborate us.zoom.Zoom and the release version. [Package manifest](https://github.com/flathub/us.zoom.Zoom/blob/aa823edec0cec6f9fb2015863ef4b5d087b8843a/us.zoom.Zoom.json) (Third party) and [process observation](https://github.com/flathub/us.zoom.Zoom/blob/aa823edec0cec6f9fb2015863ef4b5d087b8843a/zoom.sh) (Third party).

## Network telemetry

No stable, process-specific service destination was established in the reviewed sources for this profile. The catalog does not turn a homepage or broad vendor domain into an endpoint network indicator. For an investigation, correlate `DeviceNetworkEvents` with the observed process, tenant configuration, proxy logs, and the vendor's current network requirements.

## Signing certificates

No current certificate subject, serial, and fingerprint were verified for the Windows binary from the selected sources. The signing KQL joins observed process hashes to Defender's certificate table; validate the actual signature and trust chain before using it for policy.

## Company and iconography

The product is published under the **Zoom** brand. The [official product site](https://www.zoom.com/) is the reference for current company and product iconography. Confirm the contracting legal entity, subsidiaries, and any reseller relationship during intake; this catalog does not redistribute the logo.

## Analyst notes

Confirm the installation owner, package version, path, signer, user, and deployment date. Process-name presence alone does not establish unauthorized use or prove the connected account belongs to the organization.

## TPRM intake considerations

**Potential risk.** Meeting links, external participants, screen sharing, and recordings can disclose confidential conversations. Assess the actual configuration and access scope before assigning a control rating.

**Questions and evidence to request.**

- Identify the purchased edition, deployment method, administrator or operator roles, devices in scope, and any third-party access. Obtain configuration evidence for SSO, MFA, least privilege, and audit logging where the product supports them.
- Map the data processed: Meeting metadata, chat, recordings, transcripts, contacts, and shared screens. Specify region, retention, deletion, cross-border transfers, and subprocessors; review the DPA if the service is externally hosted.
- Confirm update channel, patch cadence, application or plugin controls, vulnerability disclosure, incident notification, and recovery commitments applicable to this product.
- Test log export and endpoint removal. Define offboarding for accounts, tokens, local software, cached data, and externally stored content.

## CVEs published in the past six months

**NVD count for mapped CPE: 4.** CVEs published from 2026-06-05 through 2026-12-05 UTC and associated with the mapped CPE family; checked 2026-12-05T22:59:43Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-53412](https://nvd.nist.gov/vuln/detail/CVE-2026-53412) | 2026-07-16 | Improper Input Validation in Zoom Desktop Client for Windows, Zoom VDI Client for Windows, and Zoom Meeting SDK for Windows may allow an unauthenticated user to conduct an account takeover via network access. | 9.8 (v3.1, CRITICAL) |
| [CVE-2026-53410](https://nvd.nist.gov/vuln/detail/CVE-2026-53410) | 2026-07-16 | A time-of-check to time-of-use (TOCTOU) race condition in the installation and uninstallation process of certain Zoom Clients for Windows could allow an authenticated local user to escalate privileges. | 7.0 (v3.1, HIGH) |
| [CVE-2026-53408](https://nvd.nist.gov/vuln/detail/CVE-2026-53408) | 2026-06-12 | Improper Authorization in Handler for Custom URL Scheme in Zoom Workplace before version 7.0.4 for Android and before 7.0.3 for iOS may allow an unauthenticated user to conduct an escalation of privilege via network access. | 8.1 (v3.1, HIGH) |
| [CVE-2026-53407](https://nvd.nist.gov/vuln/detail/CVE-2026-53407) | 2026-06-12 | Improper Authorization in Handler for Custom URL Scheme in Zoom Workplace before version 7.0.4 for Android and before 7.0.3 for iOS may allow an unauthenticated user to conduct an escalation of privilege via network access. | 9.8 (v3.1, CRITICAL) |

## Threat intelligence and security research

Reviewed research published in the past six calendar months as of 2026-12-05:

- [Zoom Clients - Improper Certificate Validation](https://www.zoom.com/en/trust/security-bulletin/zsb-26022/) — 2026-10-13 UTC. Zoom reports CVE-2026-108185 in the My Notes feature of certain Workplace clients; affected versions span Windows, macOS, Linux, Android, and iOS.
