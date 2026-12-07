---
title: ScreenConnect
slug: screenconnect
category: rmm
summary: Remote support and access platform with persistent access agents and technician
  clients.
vendor: ConnectWise
website: https://www.connectwise.com/platform/screenconnect
first_party_domains:
- screenconnect.com
updated: '2026-12-07'
updated_utc: '2026-12-07T03:29:05Z'
supported_os:
- name: Windows
  scope: Access agent and control client; feature and version support follow the linked
    vendor requirements.
  source: https://www.screenconnect.com/features/compatibility
- name: macOS
  scope: Access agent and control client; feature and version support follow the linked
    vendor requirements.
  source: https://www.screenconnect.com/features/compatibility
- name: Linux
  scope: Access agent and control client; feature and version support follow the linked
    vendor requirements.
  source: https://www.screenconnect.com/features/compatibility
- name: Android
  scope: Mobile client; feature and version support follow the linked vendor requirements.
  source: https://www.screenconnect.com/features/compatibility
- name: iOS
  scope: Mobile client; feature and version support follow the linked vendor requirements.
  source: https://www.screenconnect.com/features/compatibility
indicators:
  binaries:
  - value: ScreenConnect.ClientService.exe
    role: Windows application process
    source: https://www.microsoft.com/en-us/security/blog/2026/09/29/phishing-abuses-rmm-tools-persistent-access/
  - value: ScreenConnect.WindowsClient.exe
    role: Windows application process
    source: https://www.microsoft.com/en-us/security/blog/2026/09/29/phishing-abuses-rmm-tools-persistent-access/
  paths: []
  domains: []
  certificates:
  - subject: CN=ConnectWise\, LLC,O=ConnectWise\, LLC,L=Tampa,ST=Florida,C=US
    issuer: CN=DigiCert Trusted G4 Code Signing RSA4096 SHA384 2021 CA1,O=DigiCert\,
      Inc.,C=US
    serial: 32284F74D49F7434AD2E4CCB9290158
    sha256: 051A7630EBAA50FACE624788BC72106F9ED96775428E0721824DBC3139BDD24E
    valid_to: '2028-08-14'
    source: https://lolrmm.io/api/rmm_tools.json
    source_party: third-party
  - subject: CN=ConnectWise\, LLC,O=ConnectWise\, LLC,L=Tampa,ST=Florida,C=US
    issuer: CN=DigiCert Trusted G4 Code Signing RSA4096 SHA384 2021 CA1,O=DigiCert\,
      Inc.,C=US
    serial: FCD7F003C9A632C408699F8FAFAE36E
    sha256: 75CDF4A27434F879BDA69E3B407C2D0E35D35DBC1B3EEECCCBE50D6E0F3F13EE
    valid_to: '2028-06-22'
    source: https://lolrmm.io/api/rmm_tools.json
    source_party: third-party
platform_indicators:
  macOS:
    processes:
    - value: ScreenConnect
      role: Native macOS access-client executable observed in one signed, tenant-specific bundle; corroborate bundle ID and signer before attribution
      source: https://jamesvincent.co.uk/2026/02/20/how-to-preconfigure-apple-privacy-settings-within-intune-for-macos-devices/
      source_party: third-party
    paths:
    - value: /Applications/connectwisecontrol-6afb10439ee3f2f0.app/Contents/MacOS/ScreenConnect
      role: One observed macOS access-client path; bundle suffix is instance-specific and this exact value is context only
      source: https://jamesvincent.co.uk/2026/02/20/how-to-preconfigure-apple-privacy-settings-within-intune-for-macos-devices/
      source_party: third-party
      detect: false
recent_research:
- title: SCKit abuses ScreenConnect to deploy remote access and target technician
    sessions
  url: https://www.microsoft.com/en-us/security/blog/2026/11/13/sckit-abuses-screenconnect-deploy-remote-access-target-technician-sessions/
  published_utc: '2026-11-13'
  scope_note: Microsoft analyzes threat actor abuse of ScreenConnect and SCKit.
- title: Rogue ScreenConnect Installations Across Unrelated Hosts Suggest Worm-Like
    Activity
  url: https://www.huntress.com/blog/rogue-screenconnect-installations
  published_utc: '2026-09-03'
  scope_note: Huntress observed rogue, modified ScreenConnect clients launching VBScript
    and propagating the scripts to newly connected endpoints; this is observed abuse.
- title: ScreenConnect 26.6.5 Security Patch
  url: https://www.connectwise.com/company/trust/security-bulletins/2026-09-08-screenconnect-bulletin
  published_utc: '2026-09-08'
  scope_note: ConnectWise fixed CVE-2026-84869, an unauthorized file-transfer and
    execution condition in clients before 26.6.5; servers were not affected by this
    flaw.
- title: Phishing Abuses RMM Tools for Persistent Access
  url: https://www.microsoft.com/en-us/security/blog/2026/09/29/phishing-abuses-rmm-tools-persistent-access/
  published_utc: '2026-09-29'
  scope_note: Microsoft observed phishing-delivered MSP360 installing ScreenConnect
    as a second access channel; it did not observe exploitation of ScreenConnect itself.
- title: 'When trust becomes the payload: Inside the threats, etc quarterly report'
  url: https://www.elastic.co/security-labs/reports/threats-etc-report-november-2026-trouble-with-trust/
  published_utc: '2026-11-04'
  scope_note: Elastic found ScreenConnect was the most frequently named product in
    23 confirmed RMM-abuse findings from its reporting period; this is tool abuse,
    not a vendor breach.
- title: SCKit Worm Installs Rogue ScreenConnect Clients and Session Cookie Relays
    Across Hundreds of Endpoints
  url: https://www.huntress.com/blog/sckit-worm-rogue-screenconnect
  published_utc: '2026-11-11'
  scope_note: Huntress analyzed rogue-client deployment linked to the third-party
    RMM+ extension; it did not observe the attempted endpoint-to-technician spread
    succeed.
- title: Attackers use Crypto Exchange Names to Disguise Unauthorized Sessions on
    100+ ScreenConnect Servers
  url: https://www.huntress.com/blog/fake-crypto-exchange-sessions-screenconnect
  published_utc: '2026-11-14'
  scope_note: Huntress found unauthorized crypto-themed guest sessions on self-hosted
    servers; it had not observed malicious actions from those sessions, and the bait
    hypothesis remains unconfirmed.
- title: CVE-2026-84869 in ScreenConnect Exploited to Run Malicious Files on MSP Technician
    Accounts
  url: https://www.huntress.com/blog/cve-2026-84869-screenconnect-technician-exploitation
  published_utc: '2026-11-16'
  scope_note: Huntress confirmed separate in-the-wild exploitation of the ScreenConnect
    client flaw against technician workstations; it distinguishes this from SCKit
    extension abuse.
- title: 'ScreenConnect security advisory: Precautionary extension disabling and partner
    guidance'
  url: https://www.connectwise.com/company/trust/advisories
  published_utc: '2026-11-16'
  scope_note: ConnectWise says the extension investigation is complete and asks partners
    to disable named third-party extensions and verify technician clients are updated.
- title: 'HP Wolf Security Threat Insights Report: June 2026'
  url: https://threatresearch.ext.hp.com/hp-wolf-security-threat-insights-report-june-2026/
  published_utc: '2026-06-11'
  scope_note: HP reports Q1 phishing and fake-download campaigns installing ScreenConnect
    for attacker-controlled remote access; publication is within six months although
    the observed campaign predates it.
- title: Fake Adobe Update Emails Are Handing Threat Actors Remote Control of Victims’
    Computers
  url: https://cofense.com/blog/fake-adobe-update-emails-are-handing-threat-actors-remote-control-of-victims-computers
  published_utc: '2026-12-02'
  scope_note: Cofense found ScreenConnect in 60% of observed fake-update campaigns
    in its sample; this is attacker installation of legitimate software, not a vendor
    compromise.
---

# ScreenConnect

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:connectwise:screenconnect:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ScreenConnect). The reviewed NVD application family identifies ScreenConnect; unrelated plugins, extensions, and sibling products are excluded.

## Application brief

[ScreenConnect](https://www.connectwise.com/platform/screenconnect) is a remote support and access platform with persistent access agents and technician clients. The access service can maintain remote reachability while the client supports attended support sessions. It is grouped with RMM tools for hunting because MSP and IT teams use its persistent agents for managed support; it remains a distinct product from ConnectWise RMM. Features and OS support can vary by package and plan; see the support table below.

## Endpoint footprint

On macOS, a [February 2026 deployment write-up](https://jamesvincent.co.uk/2026/02/20/how-to-preconfigure-apple-privacy-settings-within-intune-for-macos-devices/) records `codesign -dr-` output for one access-client bundle: executable `ScreenConnect` at `/Applications/connectwisecontrol-6afb10439ee3f2f0.app/Contents/MacOS/ScreenConnect`, bundle identifier `com.screenconnect.client.access`, and signing Team ID `K8M3XDZV9Y`. This is a third-party observation of one installation, not a fixed path or certificate for every tenant. The bundle suffix varies; corroborate the observed bundle ID, signature, tenant, and complete process path. The specific path is displayed for context but excluded from generated path detections.

The linked technical source identifies `ScreenConnect.ClientService.exe`, `ScreenConnect.WindowsClient.exe` on Windows. [Review the source](https://www.microsoft.com/en-us/security/blog/2026/09/29/phishing-abuses-rmm-tools-persistent-access/) alongside the observed file hash and signer. A stable default Windows executable directory was not established from the reviewed sources; confirm the observed `FolderPath` before attribution. The generated searches are presence leads; a filename can be copied or renamed.

## Network telemetry

No stable, process-specific service destination was established in the reviewed sources for this profile. The catalog does not turn a homepage or broad vendor domain into an endpoint network indicator. For an investigation, correlate `DeviceNetworkEvents` with the observed process, tenant configuration, proxy logs, and the vendor's current network requirements.

## Signing certificates

[LOLRMM's third-party signing observations](https://lolrmm.io/api/rmm_tools.json) include DER-encoded certificates associated with ScreenConnect. Their subjects, issuers, serials, SHA-256 fingerprints, and expiration dates are shown below. These are sampled file observations, not a permanent allowlist; compare the certificate on the observed binary and its tenant context.

## Company and iconography

The product is published under the **ConnectWise** brand. The [official product site](https://www.connectwise.com/platform/screenconnect) is the reference for current company and product iconography. Confirm the contracting legal entity, subsidiaries, and any reseller relationship during intake; this catalog does not redistribute the logo.

## Analyst notes

Confirm the installation owner, package version, path, signer, user, and deployment date. Process-name presence alone does not establish unauthorized use or prove the connected account belongs to the organization.

## TPRM intake considerations

**Potential risk.** An unexpected access agent can give an external operator durable interactive control. Assess the actual configuration and access scope before assigning a control rating.

**Questions and evidence to request.**

- Identify the purchased edition, deployment method, administrator or operator roles, devices in scope, and any third-party access. Obtain configuration evidence for SSO, MFA, least privilege, and audit logging where the product supports them.
- Map the data processed: Screen content, device inventory, session recordings, chat, and transferred files. Specify region, retention, deletion, cross-border transfers, and subprocessors; review the DPA if the service is externally hosted.
- Confirm update channel, patch cadence, application or plugin controls, vulnerability disclosure, incident notification, and recovery commitments applicable to this product.
- Test log export and endpoint removal. Define offboarding for accounts, tokens, local software, cached data, and externally stored content.

## CVEs published in the past six months

**NVD count for mapped CPE: 2.** CVEs published from 2026-06-05 through 2026-12-05 UTC and associated with the mapped CPE family; checked 2026-12-05T22:59:43Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-84869](https://nvd.nist.gov/vuln/detail/CVE-2026-84869) | 2026-09-08 | A condition in the ScreenConnect client may allow files to be transferred and executed through an active remote session without authorization or Host confirmation in certain circumstances. ScreenConnect servers are not impacted. | 9.9 (v3.1, CRITICAL) |
| [CVE-2026-11596](https://nvd.nist.gov/vuln/detail/CVE-2026-11596) | 2026-06-10 | In ScreenConnect™ versions prior to 26.2, input validation within the Host Pass creation functionality could allow an authenticated user with Host Pass creation privileges the ability to specify a token expiration duration beyond the intended maximum when generating delegated access tokens. | 4.7 (v3.1, MEDIUM) |

## Threat intelligence and security research

Reviewed research published in the past six calendar months as of 2026-12-05:

- [Fake Adobe Update Emails Are Handing Threat Actors Remote Control of Victims’ Computers](https://cofense.com/blog/fake-adobe-update-emails-are-handing-threat-actors-remote-control-of-victims-computers) — 2026-12-02 UTC. Cofense found ScreenConnect in 60% of observed fake-update campaigns in its sample; this is attacker installation of legitimate software, not a vendor compromise.
- [CVE-2026-84869 in ScreenConnect Exploited to Run Malicious Files on MSP Technician Accounts](https://www.huntress.com/blog/cve-2026-84869-screenconnect-technician-exploitation) — 2026-11-16 UTC. Huntress confirmed separate in-the-wild exploitation of the ScreenConnect client flaw against technician workstations; it distinguishes this from SCKit extension abuse.
- [ScreenConnect security advisory: Precautionary extension disabling and partner guidance](https://www.connectwise.com/company/trust/advisories) — 2026-11-16 UTC. ConnectWise says the extension investigation is complete and asks partners to disable named third-party extensions and verify technician clients are updated.
- [Attackers use Crypto Exchange Names to Disguise Unauthorized Sessions on 100+ ScreenConnect Servers](https://www.huntress.com/blog/fake-crypto-exchange-sessions-screenconnect) — 2026-11-14 UTC. Huntress found unauthorized crypto-themed guest sessions on self-hosted servers; it had not observed malicious actions from those sessions, and the bait hypothesis remains unconfirmed.
- [SCKit abuses ScreenConnect to deploy remote access and target technician sessions](https://www.microsoft.com/en-us/security/blog/2026/11/13/sckit-abuses-screenconnect-deploy-remote-access-target-technician-sessions/) — 2026-11-13 UTC. Microsoft analyzes threat actor abuse of ScreenConnect and SCKit.
- [SCKit Worm Installs Rogue ScreenConnect Clients and Session Cookie Relays Across Hundreds of Endpoints](https://www.huntress.com/blog/sckit-worm-rogue-screenconnect) — 2026-11-11 UTC. Huntress analyzed rogue-client deployment linked to the third-party RMM+ extension; it did not observe the attempted endpoint-to-technician spread succeed.
- [When trust becomes the payload: Inside the threats, etc quarterly report](https://www.elastic.co/security-labs/reports/threats-etc-report-november-2026-trouble-with-trust/) — 2026-11-04 UTC. Elastic found ScreenConnect was the most frequently named product in 23 confirmed RMM-abuse findings from its reporting period; this is tool abuse, not a vendor breach.
- [Phishing Abuses RMM Tools for Persistent Access](https://www.microsoft.com/en-us/security/blog/2026/09/29/phishing-abuses-rmm-tools-persistent-access/) — 2026-09-29 UTC. Microsoft observed phishing-delivered MSP360 installing ScreenConnect as a second access channel; it did not observe exploitation of ScreenConnect itself.
- [ScreenConnect 26.6.5 Security Patch](https://www.connectwise.com/company/trust/security-bulletins/2026-09-08-screenconnect-bulletin) — 2026-09-08 UTC. ConnectWise fixed CVE-2026-84869, an unauthorized file-transfer and execution condition in clients before 26.6.5; servers were not affected by this flaw.
- [Rogue ScreenConnect Installations Across Unrelated Hosts Suggest Worm-Like Activity](https://www.huntress.com/blog/rogue-screenconnect-installations) — 2026-09-03 UTC. Huntress observed rogue, modified ScreenConnect clients launching VBScript and propagating the scripts to newly connected endpoints; this is observed abuse.
- [HP Wolf Security Threat Insights Report: June 2026](https://threatresearch.ext.hp.com/hp-wolf-security-threat-insights-report-june-2026/) — 2026-06-11 UTC. HP reports Q1 phishing and fake-download campaigns installing ScreenConnect for attacker-controlled remote access; publication is within six months although the observed campaign predates it.
