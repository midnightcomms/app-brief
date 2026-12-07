---
title: Splashtop
slug: splashtop
category: rmm
summary: Remote access platform using a streamer on controlled devices and operator
  clients for sessions.
vendor: Splashtop
website: https://www.splashtop.com/
updated: '2026-12-07'
updated_utc: '2026-12-07T03:29:05Z'
supported_os:
- name: Windows
  scope: Business client and streamer; feature and version support follow the linked
    vendor requirements.
  source: https://support-splashtopbusiness.splashtop.com/hc/en-us/articles/212729003-System-Requirements
- name: macOS
  scope: Business operator client, persistent Streamer host, and attended SOS app;
    these are distinct packages. The vendor lists macOS 10.10 or later for each.
  source: https://support-splashtopbusiness.splashtop.com/hc/en-us/articles/212729003-System-Requirements
- name: Linux
  scope: Business client with feature limits; feature and version support follow the
    linked vendor requirements.
  source: https://support-splashtopbusiness.splashtop.com/hc/en-us/articles/212729003-System-Requirements
- name: Android
  scope: Mobile client; feature and version support follow the linked vendor requirements.
  source: https://support-splashtopbusiness.splashtop.com/hc/en-us/articles/212729003-System-Requirements
- name: iOS
  scope: Mobile client; feature and version support follow the linked vendor requirements.
  source: https://support-splashtopbusiness.splashtop.com/hc/en-us/articles/212729003-System-Requirements
indicators:
  binaries:
  - value: SRManager.exe
    role: Windows application process
    source: https://support-splashtopbusiness.splashtop.com/hc/en-us/articles/212724303-How-to-fix-Unable-to-reach-Splashtop-servers-error-on-Splashtop
  paths: []
  domains: []
  certificates:
  - subject: CN=Splashtop Inc.,O=Splashtop Inc.,L=Cupertino,ST=California,C=US,2.5.4.5=4169881,2.5.4.15=Private
      Organization,1.3.6.1.4.1.311.60.2.1.2=Delaware,1.3.6.1.4.1.311.60.2.1.3=US
    issuer: CN=DigiCert Trusted G4 Code Signing RSA4096 SHA384 2021 CA1,O=DigiCert\,
      Inc.,C=US
    serial: 6D23A706AB85C32490837954B9E41A3
    sha256: C97F2E7E5E57D4EF1ED446D0F5D3A041DB9F87370B403AE617C9B9FFD1A6AD18
    valid_to: '2028-05-19'
    source: https://lolrmm.io/api/rmm_tools.json
    source_party: third-party
platform_indicators:
  macOS:
    processes:
    - value: Splashtop Streamer
      role: Streamer host process observed in a macOS diagnostic report for version
        3.5.2.0; context only pending current package verification
      source: https://community.graphisoft.com/gowhw84577/attachments/gowhw84577/forum_design/161774/5/ArchicadHangLog.pdf
      source_party: third-party
      detect: false
    - value: SRStreamerDaemon
      role: Streamer host daemon observed in the same version 3.5.2.0 macOS
        diagnostic report; context only pending current package verification
      source: https://community.graphisoft.com/gowhw84577/attachments/gowhw84577/forum_design/161774/5/ArchicadHangLog.pdf
      source_party: third-party
      detect: false
    paths:
    - value: /Applications/Splashtop Streamer.app
      role: Streamer host application bundle documented by Atera support; context
        only because deployment and product edition can vary
      source: https://support.atera.com/hc/en-us/articles/21633037144604-Troubleshoot-Splashtop-Remote-connection-to-Mac-agents
      source_party: third-party
      detect: false
    - value: /Applications/Splashtop Streamer.app/Contents/MacOS/Splashtop Streamer
      role: Streamer host executable path observed in a macOS version 3.5.2.0
        diagnostic report; historical context only
      source: https://community.graphisoft.com/gowhw84577/attachments/gowhw84577/forum_design/161774/5/ArchicadHangLog.pdf
      source_party: third-party
      detect: false
    - value: /Applications/Splashtop Streamer.app/Contents/MacOS/SRStreamerDaemon
      role: Streamer host daemon path observed in the same version 3.5.2.0 report;
        historical context only
      source: https://community.graphisoft.com/gowhw84577/attachments/gowhw84577/forum_design/161774/5/ArchicadHangLog.pdf
      source_party: third-party
      detect: false
recent_research:
- title: The Addressed CVEs in Splashtop Version 3.8.6.0
  url: https://support-splashtopbusiness.splashtop.com/hc/en-us/articles/55401318953883-The-Addressed-CVEs-in-Splashtop-Version-3-8-6-0
  published_utc: '2026-09-04'
  scope_note: Splashtop documents OpenSSL dependency CVEs addressed by updating the
    bundled library in version 3.8.6.0; these are dependency fixes, not claimed exploitation.
- title: Fake Adobe Update Emails Are Handing Threat Actors Remote Control of Victims’
    Computers
  url: https://cofense.com/blog/fake-adobe-update-emails-are-handing-threat-actors-remote-control-of-victims-computers
  published_utc: '2026-12-02'
  scope_note: Cofense lists Splashtop in 4% of its observed software-update lure campaigns;
    this is attacker abuse of legitimate remote access software.
---

# Splashtop

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:splashtop:splashtop:*:*:*:*:*:*:*:*`, `cpe:2.3:a:splashtop:streamer:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Splashtop). The Splashtop and Streamer families cover the access client and managed host; separate RMM integrations are excluded.

## Application brief

[Splashtop](https://www.splashtop.com/) is a remote access platform using a streamer on controlled devices and operator clients for sessions. The streamer maintains service connectivity for remote control and can support file transfer and session recording by edition. Its [Remote Support offering](https://www.splashtop.com/products/remote-support) adds managed endpoint access and optional endpoint management capabilities, so this catalog groups the support and streamer footprint with RMM. Features and OS support vary by package and plan; see the support table below.

## Endpoint footprint

The linked technical source identifies `SRManager.exe` on Windows. [Review the source](https://support-splashtopbusiness.splashtop.com/hc/en-us/articles/212724303-How-to-fix-Unable-to-reach-Splashtop-servers-error-on-Splashtop) alongside the observed file hash and signer. A stable default Windows executable directory was not established from the reviewed sources; confirm the observed `FolderPath` before attribution. The generated searches are presence leads; a filename can be copied or renamed.

On macOS, [Splashtop's requirements](https://support-splashtopbusiness.splashtop.com/hc/en-us/articles/212729003-System-Requirements) distinguish the operator Business app, persistent Streamer host, and attended SOS app. The Mac inventory here applies only to the Streamer. A [third-party macOS diagnostic report](https://community.graphisoft.com/gowhw84577/attachments/gowhw84577/forum_design/161774/5/ArchicadHangLog.pdf) records `Splashtop Streamer` and `SRStreamerDaemon` with exact bundle-relative paths for Streamer 3.5.2.0; [Atera support](https://support.atera.com/hc/en-us/articles/21633037144604-Troubleshoot-Splashtop-Remote-connection-to-Mac-agents) separately names the Streamer bundle under `/Applications`. The full paths and processes are historical context until checked against a current package, and they do not identify the operator or SOS apps.

## Network telemetry

No stable, process-specific service destination was established in the reviewed sources for this profile. The catalog does not turn a homepage or broad vendor domain into an endpoint network indicator. For an investigation, correlate `DeviceNetworkEvents` with the observed process, tenant configuration, proxy logs, and the vendor's current network requirements.

## Signing certificates

[LOLRMM's third-party signing observations](https://lolrmm.io/api/rmm_tools.json) include DER-encoded certificates associated with Splashtop. Their subjects, issuers, serials, SHA-256 fingerprints, and expiration dates are shown below. These are sampled file observations, not a permanent allowlist; compare the certificate on the observed binary and its tenant context.

## Company and iconography

The product is published under the **Splashtop** brand. The [official product site](https://www.splashtop.com/) is the reference for current company and product iconography. Confirm the contracting legal entity, subsidiaries, and any reseller relationship during intake; this catalog does not redistribute the logo.

## Analyst notes

Confirm the installation owner, package version, path, signer, user, and deployment date. Process-name presence alone does not establish unauthorized use or prove the connected account belongs to the organization.

## TPRM intake considerations

**Potential risk.** Persistent streamer deployment and operator entitlements need explicit ownership and session audit. Assess the actual configuration and access scope before assigning a control rating.

**Questions and evidence to request.**

- Identify the purchased edition, deployment method, administrator or operator roles, devices in scope, and any third-party access. Obtain configuration evidence for SSO, MFA, least privilege, and audit logging where the product supports them.
- Map the data processed: Remote screen data, session logs, device metadata, and transferred files. Specify region, retention, deletion, cross-border transfers, and subprocessors; review the DPA if the service is externally hosted.
- Confirm update channel, patch cadence, application or plugin controls, vulnerability disclosure, incident notification, and recovery commitments applicable to this product.
- Test log export and endpoint removal. Define offboarding for accounts, tokens, local software, cached data, and externally stored content.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-05 through 2026-12-05 UTC and associated with the mapped CPE family; checked 2026-12-05T22:59:43Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

Reviewed research published in the past six calendar months as of 2026-12-05:

- [Fake Adobe Update Emails Are Handing Threat Actors Remote Control of Victims’ Computers](https://cofense.com/blog/fake-adobe-update-emails-are-handing-threat-actors-remote-control-of-victims-computers) — 2026-12-02 UTC. Cofense lists Splashtop in 4% of its observed software-update lure campaigns; this is attacker abuse of legitimate remote access software.
- [The Addressed CVEs in Splashtop Version 3.8.6.0](https://support-splashtopbusiness.splashtop.com/hc/en-us/articles/55401318953883-The-Addressed-CVEs-in-Splashtop-Version-3-8-6-0) — 2026-09-04 UTC. Splashtop documents OpenSSL dependency CVEs addressed by updating the bundled library in version 3.8.6.0; these are dependency fixes, not claimed exploitation.
