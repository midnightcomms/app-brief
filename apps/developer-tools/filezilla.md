---
title: FileZilla Client
slug: filezilla
category: developer-tools
summary: FTP, FTPS, and SFTP client used to browse and transfer remote files.
vendor: FileZilla
website: https://filezilla-project.org/
updated: '2026-12-10'
updated_utc: '2026-12-10T13:57:00Z'
chart_aliases:
- source_type: linux
  source_id: org.filezillaproject.Filezilla
  name: FileZilla
  identity_source: https://flathub.org/apps/org.filezillaproject.Filezilla
  corroboration_source: https://filezilla-project.org/download.php?type=client
  scope_note: Ranked FileZilla Flathub package builds the upstream FileZilla Client source; it is separate from FileZilla Server and the vendor download channel.
supported_os:
- name: Windows
  scope: Desktop client; feature and version support follow the linked vendor requirements.
  source: https://filezilla-project.org/download.php?type=client
- name: macOS
  scope: Desktop client; feature and version support follow the linked vendor requirements.
  source: https://filezilla-project.org/download.php?type=client
- name: Linux
  scope: Desktop client; feature and version support follow the linked vendor requirements.
  source: https://filezilla-project.org/download.php?type=client
indicators:
  binaries:
  - value: filezilla.exe
    role: Windows application process
    source: https://github.com/ScoopInstaller/Extras/blob/master/bucket/filezilla.json
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: filezilla
      role: FileZilla Client macOS executable in a Hexnode-managed installation report
      source: https://www.hexnode.com/forums/topic/filezilla-from-hexnode-repository-installs-on-macos-but-wont-open-due-to-missing-executable-permission/
      source_party: third-party
    paths:
    - value: /Applications/FileZilla.app/Contents/MacOS/filezilla
      role: FileZilla Client macOS executable path in the same deployment report
      source: https://www.hexnode.com/forums/topic/filezilla-from-hexnode-repository-installs-on-macos-but-wont-open-due-to-missing-executable-permission/
      source_party: third-party
  Linux:
    processes:
    - value: filezilla
      role: FileZilla Client image and command in exact ranked org.filezillaproject.Filezilla Flatpak
      source: https://raw.githubusercontent.com/flathub/org.filezillaproject.Filezilla/master/org.filezillaproject.Filezilla.json
      source_party: third-party
    paths:
    - value: /app/bin/filezilla
      role: FileZilla Client executable in the Flatpak app prefix; confirm app ID and installed commit
      source: https://raw.githubusercontent.com/flathub/org.filezillaproject.Filezilla/master/org.filezillaproject.Filezilla.json
      source_party: third-party
recent_research: []
---

# FileZilla Client

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:filezilla-project:filezilla_client:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=FileZilla+Client). The reviewed NVD application family identifies FileZilla Client; unrelated plugins, extensions, and sibling products are excluded.

## Application brief

[FileZilla Client](https://filezilla-project.org/) is an FTP, FTPS, and SFTP desktop client used to browse remote files, transfer data, keep site profiles, and manage transfer queues. The exact ranked Linux product is [Flathub `org.filezillaproject.Filezilla`](https://flathub.org/apps/org.filezillaproject.Filezilla). Its [manifest](https://raw.githubusercontent.com/flathub/org.filezillaproject.Filezilla/master/org.filezillaproject.Filezilla.json) compiles the FileZilla Client source, declares `command: filezilla`, and grants host filesystem and network access. It is a community Flathub package, separate from a vendor direct download, distro package, or FileZilla Server.

## Endpoint footprint

The community package manifest identifies `filezilla.exe` on Windows. [Review the source](https://github.com/ScoopInstaller/Extras/blob/master/bucket/filezilla.json) alongside the observed file hash and signer. A stable default Windows executable directory was not established from the reviewed sources; confirm the observed `FolderPath` before attribution. The generated searches are presence leads; a filename can be copied or renamed.

A [Hexnode-managed macOS deployment report](https://www.hexnode.com/forums/topic/filezilla-from-hexnode-repository-installs-on-macos-but-wont-open-due-to-missing-executable-permission/) (Third party) identifies `filezilla` at `/Applications/FileZilla.app/Contents/MacOS/filezilla`; a separate [Check Point endpoint guide](https://sc1.checkpoint.com/documents/Infinity_Portal/WebAdminGuides/EN/Harmony-Endpoint-Admin-Guide/CP_Check_Point_Endpoint_Security_Admin_Guide.pdf) (Third party) uses the same path as its macOS trusted-executable example. This covers the standard Mac bundle; verify the observed path, FileZilla package, and signature.

For the ranked Linux edition, the [Flathub manifest](https://raw.githubusercontent.com/flathub/org.filezillaproject.Filezilla/master/org.filezillaproject.Filezilla.json) names `filezilla` as the package command and builds the client into the Flatpak `/app` prefix, where the executable is `/app/bin/filezilla`. The command and path must be paired with installed Flatpak ID `org.filezillaproject.Filezilla`; a host distro package can have the same process name at `/usr/bin/filezilla`. The Flatpak manifest disables FileZilla's own update checks so patch cadence depends on the Flathub package maintainers.

## Network telemetry

No stable, process-specific service destination was established in the reviewed sources for this profile. The [Flatpak manifest](https://raw.githubusercontent.com/flathub/org.filezillaproject.Filezilla/master/org.filezillaproject.Filezilla.json) grants `--share=network`, `--filesystem=host`, and `--socket=ssh-auth`; client destinations depend on user-configured FTP, FTPS, and SFTP sites. The catalog does not turn a homepage or broad vendor domain into an endpoint network indicator. Correlate process, Flatpak ID, transfer destination, protocol, user, and approved data flow.

## Signing certificates

No current certificate subject, serial, and fingerprint were verified for the Windows binary from the selected sources. The signing KQL joins observed process hashes to Defender's certificate table; validate the actual signature and trust chain before using it for policy.

## Company and iconography

The product is published under the **FileZilla** brand. The [official product site](https://filezilla-project.org/) is the reference for current company and product iconography. Confirm the contracting legal entity, subsidiaries, and any reseller relationship during intake; this catalog does not redistribute the logo.

## Analyst notes

Confirm the installation owner, package version, path, signer, user, and deployment date. Process-name presence alone does not establish unauthorized use or prove the connected account belongs to the organization.

## TPRM intake considerations

**Potential risk.** Unapproved FTP, FTPS, or SFTP transfers and saved site credentials can expose internal or customer files. The ranked Flatpak has broad host filesystem, network, and SSH-agent access, and its own update checks are disabled. Assess the actual distribution channel, site profiles, key handling, and transfer logs before assigning a control rating.

**Questions and evidence to request.**

- Identify the purchased edition, deployment method, administrator or operator roles, devices in scope, and any third-party access. Obtain configuration evidence for SSO, MFA, least privilege, and audit logging where the product supports them.
- Map the data processed: Transferred files, site profiles, credentials, and server addresses. Specify region, retention, deletion, cross-border transfers, and subprocessors; review the DPA if the service is externally hosted.
- Confirm update channel, patch cadence, application or plugin controls, vulnerability disclosure, incident notification, and recovery commitments applicable to this product.
- For the ranked Flatpak, record the exact `org.filezillaproject.Filezilla` commit, package maintainer, file access overrides, and SSH-agent policy. Compare its packaged client version with vendor releases.
- Test log export and endpoint removal. Define offboarding for accounts, tokens, local software, cached data, and externally stored content.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-05 through 2026-12-05 UTC and associated with the mapped CPE family; checked 2026-12-05T22:59:43Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

No reviewed security or malware research is linked to this profile as of its last updated UTC timestamp. Check current vendor advisories and independent reporting before relying on this list.
