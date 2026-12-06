---
title: Nextcloud Desktop
slug: nextcloud-desktop
category: cloud-storage
summary: File synchronization client for a selected Nextcloud server deployment.
vendor: Nextcloud
website: https://nextcloud.com/install/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:13:06Z'
supported_os:
- name: Windows
  scope: Desktop sync client; feature and version support follow the linked vendor
    requirements.
  source: https://nextcloud.com/install/
- name: macOS
  scope: Desktop sync client; feature and version support follow the linked vendor
    requirements.
  source: https://nextcloud.com/install/
- name: Linux
  scope: Desktop sync client; feature and version support follow the linked vendor
    requirements.
  source: https://nextcloud.com/install/
indicators:
  binaries:
  - value: nextcloud.exe
    role: Windows application process
    source: https://docs.nextcloud.com/server/stable/admin_manual/desktop/troubleshooting.html
  paths:
  - value: C:\Program Files\Nextcloud\
    role: Documented Windows application directory
    source: https://docs.nextcloud.com/server/stable/admin_manual/desktop/troubleshooting.html
  domains: []
  certificates: []
recent_research: []
chart_aliases:
- source_type: linux
  source_id: com.nextcloud.desktopclient.nextcloud
  name: Nextcloud Desktop Client
  identity_source: https://flathub.org/apps/com.nextcloud.desktopclient.nextcloud
  corroboration_source: https://github.com/flathub/com.nextcloud.desktopclient.nextcloud/blob/6b546e63f16730896ef2bdfe1e1612bd2c32dec6/com.nextcloud.desktopclient.nextcloud.yml
  scope_note: The official Nextcloud desktop repository and Flathub app ID identify
    the same sync client; this is distinct from Nextcloud Server and Talk.
platform_indicators:
  macOS:
    processes:
    - value: Nextcloud
      role: Nextcloud Desktop macOS process observed in stable client 33.0.6
      source: https://github.com/nextcloud/desktop/issues/10227
      source_party: third-party
    paths:
    - value: /Applications/Nextcloud.app/Contents/MacOS/Nextcloud
      role: Nextcloud Desktop stable client 33.0.6 executable observed on macOS
      source: https://github.com/nextcloud/desktop/issues/10227
      source_party: third-party
  Linux:
    processes:
    - value: nextcloud
      role: Nextcloud Desktop Client Flatpak process
      source: https://github.com/flathub/com.nextcloud.desktopclient.nextcloud/blob/6b546e63f16730896ef2bdfe1e1612bd2c32dec6/com.nextcloud.desktopclient.nextcloud.yml
      source_party: third-party
    paths:
    - value: /app/bin/nextcloud
      role: Executable path inside the Flatpak sandbox, also observed in generated
        autostart configuration
      source: https://help.nextcloud.com/t/autostart-of-the-flatpak-desktop-client-does-not-work/158281
      source_party: third-party
---

# Nextcloud Desktop

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:nextcloud:desktop:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Nextcloud+Desktop). The reviewed NVD application family identifies Nextcloud Desktop; unrelated plugins, extensions, and sibling products are excluded.

## Application brief

[Nextcloud Desktop](https://nextcloud.com/install/) is file synchronization client for a selected Nextcloud server deployment. The client synchronizes configured folders with an organization-hosted or third-party Nextcloud instance; the destination is tenant-specific. Features and OS support can vary by package and plan; see the support table below.

## Endpoint footprint

The linked technical source identifies `nextcloud.exe` on Windows. [Review the source](https://docs.nextcloud.com/server/stable/admin_manual/desktop/troubleshooting.html) alongside the observed file hash and signer. The documented Windows directory is `C:\Program Files\Nextcloud\`. A custom or versioned installation may differ. The generated searches are presence leads; a filename can be copied or renamed.

On macOS, a [Nextcloud Desktop project issue](https://github.com/nextcloud/desktop/issues/10227) records the stable version 33.0.6 `Nextcloud` process at `/Applications/Nextcloud.app/Contents/MacOS/Nextcloud`. Current [project guidance](https://github.com/nextcloud/desktop/blob/master/AGENTS.md) also shows that executable name inside `Nextcloud.app`. The [vendor troubleshooting page](https://docs.nextcloud.com/server/stable/admin_manual/desktop/troubleshooting.html) uses lowercase `nextcloud` in an example; preserve the case from the observed installation and verify the local executable before attribution.

On Linux, the [Flathub manifest](https://github.com/flathub/com.nextcloud.desktopclient.nextcloud/blob/6b546e63f16730896ef2bdfe1e1612bd2c32dec6/com.nextcloud.desktopclient.nextcloud.yml) (Third party) sets `nextcloud` as the Flatpak launch command for `com.nextcloud.desktopclient.nextcloud`. A [Nextcloud community autostart report](https://help.nextcloud.com/t/autostart-of-the-flatpak-desktop-client-does-not-work/158281) (Third party) records `/app/bin/nextcloud` inside the sandbox; the report explains that this path is not directly callable from the host autostart file. Treat it as a Flatpak-specific process path and corroborate the installed app ID and sync-client version. The sync server hostname is tenant-specific and should not be inferred from the publisher domain.

## Network telemetry

No stable, process-specific service destination was established in the reviewed sources for this profile. The catalog does not turn a homepage or broad vendor domain into an endpoint network indicator. For an investigation, correlate `DeviceNetworkEvents` with the observed process, tenant configuration, proxy logs, and the vendor's current network requirements.

## Signing certificates

No current certificate subject, serial, and fingerprint were verified for the Windows binary from the selected sources. The signing KQL joins observed process hashes to Defender's certificate table; validate the actual signature and trust chain before using it for policy.

## Company and iconography

The product is published under the **Nextcloud** brand. The [official product site](https://nextcloud.com/install/) is the reference for current company and product iconography. Confirm the contracting legal entity, subsidiaries, and any reseller relationship during intake; this catalog does not redistribute the logo.

## Analyst notes

Confirm the installation owner, package version, path, signer, user, and deployment date. Process-name presence alone does not establish unauthorized use or prove the connected account belongs to the organization.

## TPRM intake considerations

**Potential risk.** A self-hosted or external server configuration determines who receives synchronized files and logs. Assess the actual configuration and access scope before assigning a control rating.

**Questions and evidence to request.**

- Identify the purchased edition, deployment method, administrator or operator roles, devices in scope, and any third-party access. Obtain configuration evidence for SSO, MFA, least privilege, and audit logging where the product supports them.
- Map the data processed: Synchronized documents, server address, account credentials, and local client logs. Specify region, retention, deletion, cross-border transfers, and subprocessors; review the DPA if the service is externally hosted.
- Confirm update channel, patch cadence, application or plugin controls, vulnerability disclosure, incident notification, and recovery commitments applicable to this product.
- Test log export and endpoint removal. Define offboarding for accounts, tokens, local software, cached data, and externally stored content.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-05 through 2026-12-05 UTC and associated with the mapped CPE family; checked 2026-12-05T22:59:43Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

No reviewed security or malware research is linked to this profile as of its last updated UTC timestamp. Check current vendor advisories and independent reporting before relying on this list.
