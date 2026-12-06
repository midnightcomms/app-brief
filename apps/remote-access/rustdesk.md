---
title: RustDesk
slug: rustdesk
category: remote-access
summary: Open-source remote desktop client that can use public or self-hosted rendezvous and relay servers.
vendor: RustDesk
website: https://rustdesk.com/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:09:48Z'
supported_os:
- name: Windows
  scope: Remote client and host; feature and version support follow the linked vendor requirements.
  source: https://rustdesk.com/docs/en/client/
- name: macOS
  scope: Remote client and host; feature and version support follow the linked vendor requirements.
  source: https://rustdesk.com/docs/en/client/
- name: Linux
  scope: Remote client and host; feature and version support follow the linked vendor requirements.
  source: https://rustdesk.com/docs/en/client/
- name: Android
  scope: Mobile client and host with limitations; feature and version support follow the linked vendor requirements.
  source: https://rustdesk.com/docs/en/client/
- name: iOS
  scope: Mobile client with limitations; feature and version support follow the linked vendor requirements.
  source: https://rustdesk.com/docs/en/client/
indicators:
  binaries:
  - value: rustdesk.exe
    role: Windows application process
    source: https://rustdesk.com/docs/en/client/
  paths:
  - value: C:\Program Files\RustDesk\
    role: Documented Windows application directory
    source: https://rustdesk.com/docs/en/client/
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: RustDesk
      role: RustDesk macOS client and host executable in the vendor deployment guide
      source: https://rustdesk.com/docs/en/self-host/client-deployment/
      source_party: first-party
    paths:
    - value: /Applications/RustDesk.app/Contents/MacOS/RustDesk
      role: Vendor deployment example for the macOS client and host executable
      source: https://rustdesk.com/docs/en/self-host/client-deployment/
      source_party: first-party
  Linux:
    processes:
    - value: rustdesk
      role: RustDesk process installed by the Flathub manifest
      source: https://github.com/flathub/com.rustdesk.RustDesk/blob/714a31711f30f234c1702739d731194ef8c97828/com.rustdesk.RustDesk.json
      source_party: third-party
    paths:
    - value: /app/share/rustdesk/rustdesk
      role: RustDesk executable target of the Flathub launcher symlink
      source: https://github.com/flathub/com.rustdesk.RustDesk/blob/714a31711f30f234c1702739d731194ef8c97828/com.rustdesk.RustDesk.json
      source_party: third-party
recent_research:
- title: RustDesk - FileTransfer Session Authorization Scope Bypass
  url: https://www.vulncheck.com/advisories/rustdesk-filetransfer-session-authorization-scope-bypass
  published_utc: '2026-06-27'
  scope_note: 'VulnCheck describes CVE-2026-58056: file-transfer authorization could permit input and display capture beyond
    the granted scope; fixed in 1.4.9.'
---

# RustDesk

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:rustdesk:rustdesk:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=RustDesk). The reviewed NVD application family identifies RustDesk; unrelated plugins, extensions, and sibling products are excluded.

## Application brief

[RustDesk](https://rustdesk.com/) is open-source remote desktop client that can use public or self-hosted rendezvous and relay servers. It supports interactive remote control and file transfer; relay infrastructure and access controls depend on deployment. Features and OS support can vary by package and plan; see the support table below.

## Endpoint footprint

The linked technical source identifies `rustdesk.exe` on Windows. [Review the source](https://rustdesk.com/docs/en/client/) alongside the observed file hash and signer. The documented Windows directory is `C:\Program Files\RustDesk\`. A custom or versioned installation may differ. The generated searches are presence leads; a filename can be copied or renamed.

On macOS, the [vendor's client deployment guide](https://rustdesk.com/docs/en/self-host/client-deployment/) launches `RustDesk` from `/Applications/RustDesk.app/Contents/MacOS/RustDesk` and checks for the same process name. This path applies to the documented DMG installation into `/Applications`; customized or relocated apps require path confirmation.

The [Flathub manifest](https://github.com/flathub/com.rustdesk.RustDesk/blob/714a31711f30f234c1702739d731194ef8c97828/com.rustdesk.RustDesk.json) (Third party) installs the RustDesk DEB, places its files under `/app`, and links `/app/bin/rustdesk` to `/app/share/rustdesk/rustdesk`. The Linux process indicator is `rustdesk`; the target path is specific to this Flatpak. Correlate with `com.rustdesk.RustDesk` before attributing a host installation.

## Network telemetry

No stable, process-specific service destination was established in the reviewed sources for this profile. The catalog does not turn a homepage or broad vendor domain into an endpoint network indicator. For an investigation, correlate `DeviceNetworkEvents` with the observed process, tenant configuration, proxy logs, and the vendor's current network requirements.

## Signing certificates

No current certificate subject, serial, and fingerprint were verified for the Windows binary from the selected sources. The signing KQL joins observed process hashes to Defender's certificate table; validate the actual signature and trust chain before using it for policy.

## Company and iconography

The product is published under the **RustDesk** brand. The [official product site](https://rustdesk.com/) is the reference for current company and product iconography. Confirm the contracting legal entity, subsidiaries, and any reseller relationship during intake; this catalog does not redistribute the logo.

## Analyst notes

Confirm the installation owner, package version, path, signer, user, and deployment date. Process-name presence alone does not establish unauthorized use or prove the connected account belongs to the organization.

## TPRM intake considerations

**Potential risk.** Self-hosted or public relay choices, unattended passwords, and file transfer affect data and access risk. Assess the actual configuration and access scope before assigning a control rating.

**Questions and evidence to request.**

- Identify the purchased edition, deployment method, administrator or operator roles, devices in scope, and any third-party access. Obtain configuration evidence for SSO, MFA, least privilege, and audit logging where the product supports them.
- Map the data processed: Screen content, peer IDs, relay addresses, transferred files, and session metadata. Specify region, retention, deletion, cross-border transfers, and subprocessors; review the DPA if the service is externally hosted.
- Confirm update channel, patch cadence, application or plugin controls, vulnerability disclosure, incident notification, and recovery commitments applicable to this product.
- Test log export and endpoint removal. Define offboarding for accounts, tokens, local software, cached data, and externally stored content.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-05 through 2026-12-05 UTC and associated with the mapped CPE family; checked 2026-12-05T22:59:43Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

Reviewed research published in the past six calendar months as of 2026-12-05:

- [RustDesk - FileTransfer Session Authorization Scope Bypass](https://www.vulncheck.com/advisories/rustdesk-filetransfer-session-authorization-scope-bypass) — 2026-06-27 UTC. VulnCheck describes CVE-2026-58056: file-transfer authorization could permit input and display capture beyond the granted scope; fixed in 1.4.9.
