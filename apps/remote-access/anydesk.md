---
title: AnyDesk
slug: anydesk
category: remote-access
summary: Remote desktop and support software for interactive sessions and unattended
  access.
vendor: AnyDesk
website: https://anydesk.com/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:07:11Z'
supported_os:
- name: Windows
  scope: Remote-access client and host; feature and version support follow the linked
    vendor requirements.
  source: https://support.anydesk.com/supported-operating-systems
- name: macOS
  scope: macOS 11 and newer in the current vendor guide; a full installation adds
    the background service for login-screen and unattended access, while portable
    mode installs only the client.
  source: https://support.anydesk.com/docs/anydesk-for-macos
- name: Linux
  scope: Remote-access client and host; feature and version support follow the linked
    vendor requirements.
  source: https://support.anydesk.com/supported-operating-systems
- name: Android
  scope: Mobile client and host with limitations; feature and version support follow
    the linked vendor requirements.
  source: https://support.anydesk.com/supported-operating-systems
- name: iOS
  scope: Mobile client with limitations; feature and version support follow the linked
    vendor requirements.
  source: https://support.anydesk.com/supported-operating-systems
- name: ChromeOS
  scope: Client with limitations; feature and version support follow the linked vendor
    requirements.
  source: https://support.anydesk.com/supported-operating-systems
indicators:
  binaries:
  - value: AnyDesk.exe
    role: Windows application process
    source: https://github.com/ScoopInstaller/Extras/blob/master/bucket/anydesk.json
  paths: []
  domains: []
  certificates:
  - subject: CN=AnyDesk Software GmbH,O=AnyDesk Software GmbH,L=Stuttgart,ST=Baden-Württemberg,C=DE
    issuer: CN=DigiCert Trusted G4 Code Signing RSA4096 SHA384 2021 CA1,O=DigiCert\,
      Inc.,C=US
    serial: 300319D7627DE429659A08315D579B5
    sha256: A3789D1D854D7F8E1155C3B08BE5EB6AF1AAA9C5C992939B0F98F9881DDD3577
    valid_to: '2026-02-12'
    source: https://lolrmm.io/api/rmm_tools.json
    source_party: third-party
platform_indicators:
  macOS:
    processes:
    - value: AnyDesk
      role: Native macOS client executable documented by AnyDesk; the same name may
        also run in service mode, so verify the observed command line and package.
      source: https://support.anydesk.com/v1/docs/command-line-interface-for-macos
      source_party: first-party
    paths:
    - value: /Applications/AnyDesk.app/Contents/MacOS/AnyDesk
      role: Native client executable path in AnyDesk's macOS command-line guide
      source: https://support.anydesk.com/v1/docs/command-line-interface-for-macos
      source_party: first-party
    - value: /Applications/AnyDesk.app
      role: Application bundle at the standard install location; context only because
        portable and custom deployments can differ
      source: https://support.anydesk.com/v1/docs/how-do-i-make-sure-i-use-anydesk-with-the-new-certificate
      source_party: first-party
      detect: false
    - value: /etc/anydesk/
      role: Standard-client system configuration directory, not a process image
      source: https://support.anydesk.com/docs/anydesk-for-macos
      source_party: first-party
      detect: false
    - value: /Library/PrivilegedHelperTools/com.philandro.anydesk.Helper
      role: Privileged helper file listed by Homebrew for a full installation; context
        only and absent from a portable client
      source: https://github.com/Homebrew/homebrew-cask/blob/main/Casks/a/anydesk.rb
      source_party: third-party
      detect: false
    - value: /Library/LaunchDaemons/com.philandro.anydesk.service.plist
      role: Full-installation service launch file listed by Homebrew; context only
      source: https://github.com/Homebrew/homebrew-cask/blob/main/Casks/a/anydesk.rb
      source_party: third-party
      detect: false
    - value: /Library/LaunchAgents/com.philandro.anydesk.Frontend.plist
      role: Per-login frontend launch file listed by Homebrew; context only
      source: https://github.com/Homebrew/homebrew-cask/blob/main/Casks/a/anydesk.rb
      source_party: third-party
      detect: false
  Linux:
    processes:
    - value: anydesk
      role: AnyDesk executable invoked by the Flathub launcher
      source: https://github.com/flathub/com.anydesk.Anydesk/blob/5a33f9af9dc39142c1975d54b258dd77f31b0b05/com.anydesk.Anydesk.json
      source_party: third-party
    paths:
    - value: /app/extra/anydesk
      role: AnyDesk executable path invoked by the Flathub launcher
      source: https://github.com/flathub/com.anydesk.Anydesk/blob/5a33f9af9dc39142c1975d54b258dd77f31b0b05/com.anydesk.Anydesk.json
      source_party: third-party
recent_research:
- title: 'AnyDesk Security Advisory: Remote Code Execution in AnyDesk Linux Client'
  url: https://trust.anydesk.com/faq
  published_utc: '2026-10-14'
  scope_note: AnyDesk describes CVE-2026-109390, a pre-authentication flaw exploitable
    on Linux 8.0.2 over a direct connection; 8.0.3 fixes it, and the vendor reports
    no known customer exploitation.
- title: Ransomware incidents in Japan in the first half of 2026
  url: https://blog.talosintelligence.com/ransomware-incidents-in-japan-in-the-first-half-of-2026/
  published_utc: '2026-09-17'
  scope_note: Cisco Talos identified AnyDesk among tools in infrastructure associated
    with The Gentlemen ransomware; this is adversary use of legitimate software.
---

# AnyDesk

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:anydesk:anydesk:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=AnyDesk). The reviewed NVD application family identifies AnyDesk; unrelated plugins, extensions, and sibling products are excluded.

## Application brief

[AnyDesk](https://anydesk.com/) is remote desktop and support software for interactive sessions and unattended access. It can display or control remote desktops, transfer files, and establish unattended access when configured. Features and OS support can vary by package and plan; see the support table below.

## Endpoint footprint

The community package manifest identifies `AnyDesk.exe` on Windows. [Review the source](https://github.com/ScoopInstaller/Extras/blob/master/bucket/anydesk.json) alongside the observed file hash and signer. A stable default Windows executable directory was not established from the reviewed sources; confirm the observed `FolderPath` before attribution. The generated searches are presence leads; a filename can be copied or renamed.

[AnyDesk's macOS command-line guide](https://support.anydesk.com/v1/docs/command-line-interface-for-macos) names the native `AnyDesk` executable at `/Applications/AnyDesk.app/Contents/MacOS/AnyDesk`. The vendor's [installation guide](https://support.anydesk.com/docs/install-anydesk) distinguishes a portable client from a full installation, which adds the AnyDesk Service for unattended and login-screen access. The vendor documents `/etc/anydesk/` and `~/.anydesk/` as standard-client configuration directories, with `-ad_<prefix>` variants for custom clients in its [macOS guide](https://support.anydesk.com/docs/anydesk-for-macos). The [Homebrew cask](https://github.com/Homebrew/homebrew-cask/blob/main/Casks/a/anydesk.rb) independently lists the `/Applications/AnyDesk.app` bundle, a privileged helper, and launchd files for full installations. Those helper and launchd paths are context only; their names do not establish a running process, and portable or custom packages can differ. The generated macOS searches match the sourced client process and executable path; confirm the bundle ID and file signature on the endpoint.

The [Flathub manifest](https://github.com/flathub/com.anydesk.Anydesk/blob/5a33f9af9dc39142c1975d54b258dd77f31b0b05/com.anydesk.Anydesk.json) (Third party) creates `/app/bin/anydesk` as a wrapper that executes `/app/extra/anydesk` from the vendor archive. This identifies the in-sandbox `anydesk` process path for `com.anydesk.Anydesk`; check the app ID and deployment role before attribution.

## Network telemetry

No stable, process-specific service destination was established in the reviewed sources for this profile. The catalog does not turn a homepage or broad vendor domain into an endpoint network indicator. For an investigation, correlate `DeviceNetworkEvents` with the observed process, tenant configuration, proxy logs, and the vendor's current network requirements.

## Signing certificates

[LOLRMM's third-party signing observations](https://lolrmm.io/api/rmm_tools.json) include DER-encoded certificates associated with AnyDesk. Their subjects, issuers, serials, SHA-256 fingerprints, and expiration dates are shown below. These are sampled file observations, not a permanent allowlist; compare the certificate on the observed binary and its tenant context.

For macOS, [AnyDesk documented](https://support.anydesk.com/v1/docs/how-do-i-make-sure-i-use-anydesk-with-the-new-certificate) the signer name **philandro Software GmbH** on version 8.0.0 after its 2024 certificate replacement. Its [macOS changelog](https://anydesk.com/en/changelog/mac-os) later reports another signing-identity change in versions 8.1.3 and 8.1.4, so that historical name must not be assumed for current 9.x builds. A [third-party app catalog](https://appcatalog.cloud/apps/anydesk) lists bundle ID `com.philandro.anydesk` and Apple Team ID `KHRWM533LU`; this is a product-scoped observation, not a certificate fingerprint. No current macOS certificate subject, serial, or fingerprint was established. Verify the installed bundle's `Authority=Developer ID Application` and Team ID before signer-based decisions.

## Company and iconography

The product is published under the **AnyDesk** brand. The [official product site](https://anydesk.com/) is the reference for current company and product iconography. Confirm the contracting legal entity, subsidiaries, and any reseller relationship during intake; this catalog does not redistribute the logo.

## Analyst notes

Confirm the installation owner, package version, path, signer, user, and deployment date. Process-name presence alone does not establish unauthorized use or prove the connected account belongs to the organization.

## TPRM intake considerations

**Potential risk.** Unattended access, operator permissions, and file transfer can create persistent third-party access. Assess the actual configuration and access scope before assigning a control rating.

**Questions and evidence to request.**

- Identify the purchased edition, deployment method, administrator or operator roles, devices in scope, and any third-party access. Obtain configuration evidence for SSO, MFA, least privilege, and audit logging where the product supports them.
- Map the data processed: Remote screen content, session metadata, transferred files, and operator identities. Specify region, retention, deletion, cross-border transfers, and subprocessors; review the DPA if the service is externally hosted.
- Confirm update channel, patch cadence, application or plugin controls, vulnerability disclosure, incident notification, and recovery commitments applicable to this product.
- Test log export and endpoint removal. Define offboarding for accounts, tokens, local software, cached data, and externally stored content.

## CVEs published in the past six months

**NVD count for mapped CPE: 3.** CVEs published from 2026-06-05 through 2026-12-05 UTC and associated with the mapped CPE family; checked 2026-12-05T22:59:43Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-15682](https://nvd.nist.gov/vuln/detail/CVE-2026-15682) | 2026-07-13 | AnyDesk Support Information Link Following Denial-of-Service Vulnerability. This vulnerability allows local attackers to create a denial-of-service condition on affected installations of AnyDesk. An attacker must first obtain the ability to execute low-privileged code on the target system in order to exploit this vulnerability. The specific flaw exists… | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-15681](https://nvd.nist.gov/vuln/detail/CVE-2026-15681) | 2026-07-13 | AnyDesk Screen Recording Link Following Denial-of-Service Vulnerability. This vulnerability allows local attackers to create a denial-of-service condition on affected installations of AnyDesk. An attacker must first obtain the ability to execute low-privileged code on the target system in order to exploit this vulnerability. The specific flaw exists… | 5.5 (v3.1, MEDIUM) |
| [CVE-2016-20094](https://nvd.nist.gov/vuln/detail/CVE-2016-20094) | 2026-06-19 | AnyDesk 2.5.0 contains an unquoted service path vulnerability that allows local users to execute arbitrary code with SYSTEM privileges by exploiting the service installation. Attackers can insert malicious executables in the system root path that execute with elevated privileges during application startup or system reboot. | 8.5 (v4.0, HIGH) |

## Threat intelligence and security research

Reviewed research published in the past six calendar months as of 2026-12-05:

- [AnyDesk Security Advisory: Remote Code Execution in AnyDesk Linux Client](https://trust.anydesk.com/faq) — 2026-10-14 UTC. AnyDesk describes CVE-2026-109390, a pre-authentication flaw exploitable on Linux 8.0.2 over a direct connection; 8.0.3 fixes it, and the vendor reports no known customer exploitation.
- [Ransomware incidents in Japan in the first half of 2026](https://blog.talosintelligence.com/ransomware-incidents-in-japan-in-the-first-half-of-2026/) — 2026-09-17 UTC. Cisco Talos identified AnyDesk among tools in infrastructure associated with The Gentlemen ransomware; this is adversary use of legitimate software.
