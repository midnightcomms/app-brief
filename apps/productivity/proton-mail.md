---
title: Proton Mail
slug: proton-mail
category: productivity
summary: Proton desktop client for encrypted Mail and Calendar accounts on Windows, macOS, and Linux.
vendor: Proton AG
website: https://proton.me/mail
updated: '2026-12-10'
updated_utc: '2026-12-10T13:52:45Z'
supported_os:
- name: Windows
  scope: Proton desktop Windows download; observed EXE name and per-user installation path are independent versioned examples, not the Linux Flatpak footprint.
  source: https://proton.me/support/mail-desktop-app
  source_party: first-party
- name: macOS
  scope: Proton macOS desktop download and Homebrew cask for the app bundle.
  source: https://proton.me/support/mail-desktop-app
  source_party: first-party
- name: Linux
  scope: Exact Flathub Flatpak me.proton.Mail built from Proton's desktop source; Proton's DEB/RPM are distinct distribution channels.
  source: https://flathub.org/apps/me.proton.Mail
  source_party: third-party
indicators:
  binaries:
  - value: Proton Mail.exe
    role: Windows desktop executable in observed per-user Squirrel builds; contextual until deployment path is confirmed
    source: https://github.com/electron/electron/issues/51770
    source_party: third-party
    detect: false
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: Proton Mail
      role: macOS bundle executable observed in product-specific endpoint report
      source: https://www.1password.community/1password-at-work-58/secure-input-blocking-other-apps-event-taps-25015/index2.html
      source_party: third-party
    paths:
    - value: /Applications/Proton Mail.app/
      role: Homebrew macOS app bundle target
      source: https://formulae.brew.sh/cask/proton-mail
      source_party: third-party
  Linux:
    processes:
    - value: Proton Mail
      role: Electron executable launched by exact Flathub Flatpak wrapper
      source: https://github.com/flathub/me.proton.Mail/blob/master/me.proton.Mail.yml
      source_party: third-party
    paths:
    - value: /app/proton-mail/Proton Mail
      role: Executable target explicitly named by exact Flatpak launch wrapper
      source: https://github.com/flathub/me.proton.Mail/blob/master/me.proton.Mail.yml
      source_party: third-party
    - value: /app/bin/start-proton-mail
      role: Flatpak wrapper entry point; transient shell launch evidence
      source: https://github.com/flathub/me.proton.Mail/blob/master/me.proton.Mail.yml
      source_party: third-party
recent_research:
- title: Sender spoofing in Proton Mail via display-name homograph
  url: https://www.cyberhub.blog/article/32734-sender-spoofing-in-proton-mail-via-display-name-homograph
  published_utc: '2026-09-30'
  scope_note: Researcher demonstrated a sender-display spoofing issue in the Proton Mail web interface; this does not establish a flaw in the Flatpak packaging or desktop executable itself.
---

# Proton Mail

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Proton+Mail+desktop). Exact NVD searches for Proton Mail desktop and Proton Mail returned zero CPEs on 2026-12-10. Proton Mail Bridge, web service, and Proton VPN are separate assets and cannot be assigned to this desktop Flatpak by name.

## Application brief

The Proton Mail desktop app combines the encrypted Proton Mail inbox and Proton Calendar in an Electron client. It handles account sign-in, message composition, attachments, contacts, and calendar access while syncing with Proton's service. Proton's [desktop guide](https://proton.me/support/mail-desktop-app) says the app provides the same Mail and Calendar features as its web app, subject to plan and trial eligibility. This card's chart identity is the exact Linux [Flathub `me.proton.Mail` package](https://flathub.org/apps/me.proton.Mail), built from [ProtonMail/WebClients source](https://github.com/flathub/me.proton.Mail/blob/master/me.proton.Mail.yml). Proton Mail Bridge, which exposes IMAP/SMTP to third-party clients, is a different program.

## Operating system support

Proton [provides desktop downloads](https://proton.me/support/mail-desktop-app) for Windows 10+, macOS 12+, and Linux. Proton's [Linux guide](https://proton.me/support/set-up-proton-mail-linux) officially supports recent Ubuntu and Fedora versions through its DEB/RPM; the Flathub Flatpak is a separately maintained package. The Windows and macOS clients are supported products but have different installation roots and signatures from the reviewed Linux chart item. Mobile apps and browser access are separate package identities.

## Endpoint footprint

**Linux.** The exact [Flathub manifest](https://github.com/flathub/me.proton.Mail/blob/master/me.proton.Mail.yml) sets ID `me.proton.Mail`, command `start-proton-mail`, and a wrapper under `/app/bin/start-proton-mail` that executes `/app/proton-mail/Proton Mail`. The manifest currently builds from Proton's `proton-inbox-desktop@1.16.1` source tag and grants network, display, IPC, device, and `org.freedesktop.secrets` access. The generated Linux hunt is scoped to this Flatpak executable path, not Proton's native DEB/RPM paths.

**macOS.** The [Homebrew cask](https://formulae.brew.sh/cask/proton-mail) installs `/Applications/Proton Mail.app/`. A [Mac endpoint report](https://www.1password.community/1password-at-work-58/secure-input-blocking-other-apps-event-taps-25015/index2.html) shows `/Applications/Proton Mail.app/Contents/MacOS/Proton Mail`; verify the deployed version before expecting this internal path. macOS Proton Mail Bridge has a distinct app bundle.

**Windows.** A [product-specific Electron issue](https://github.com/electron/electron/issues/51770) records a versioned `%LOCALAPPDATA%\proton_mail\app-1.13.0\` tree and `Proton Mail.exe`. A separate [user endpoint observation](https://www.reddit.com/r/ProtonVPN/comments/1k6t1ua/split_tunnelling_issues_with_proton_apps/) names the same per-user product tree on 1.8.0. Because the current 1.16 package root and signer were not independently checked, the executable is shown as context and excluded from generated Windows searches.

## Network telemetry

The client signs in and synchronizes mail and calendar with Proton over the network; `mail.proton.me` is the [documented account sign-in web host](https://proton.me/support/mail-desktop-app), not an exclusive desktop presence indicator. The Flatpak [manifest](https://github.com/flathub/me.proton.Mail/blob/master/me.proton.Mail.yml) grants network access and deliberately patches out its own update check so Flatpak updates use Flathub. Proton's native DEB, RPM, Windows, and Mac builds can have different update behavior. Inspect DNS, HTTPS destination, process, and account activity together; a browser visit to Proton Mail does not establish desktop installation.

## Signing certificates

Independent [macOS installer analysis](https://addremoveprograms.com/application/protonmail/macos/) reports **Developer ID Application: Proton AG (2SB5Z68H26)** on a 1.16.1 DMG. A separate [Windows installer analysis](https://addremoveprograms.com/application/protonmail/) reports **Proton AG** on a 1.14.0 EXE. These are distribution-specific historical observations, not signatures for the Linux Flatpak executable or every current release. Proton's [Linux support guide](https://proton.me/support/set-up-proton-mail-linux) documents RPM package signature checking for native RPM 1.16.0 and later, which is separate from the Flatpak trust chain. Check the installed artifact's signature or Flatpak origin.

## Company and iconography

Proton AG is based in Switzerland; its [company account](https://proton.me/about) dates the service to 2014 and its support page [identifies Proton AG](https://proton.me/support/who-owns-protonmail) as the Mail provider. The company's current iconography uses the purple Proton envelope mark, visible on its [official download page](https://proton.me/mail/download) and in the Flathub manifest's desktop icon asset. The logo alone cannot distinguish Proton Mail from Bridge, Calendar, or a web shortcut.

## Analyst notes

Use exact Flatpak ref plus `/app/proton-mail/Proton Mail` for Linux presence. Check whether Windows/macOS observations are the native Proton release, app bundles, or a third-party wrapper before reusing indicators. Proton's [support guide](https://proton.me/support/mail-desktop-app) describes a local cache-clearing option; message and attachment residue still needs testing against the organization's retention policy.

## TPRM intake considerations

**Potential risk.** Mail and calendar contain sensitive correspondence, attachments, contacts, and meeting metadata. The desktop client can retain local cache and depend on account authentication, network availability, and Proton service resilience. The Flathub package is distributed through a different maintainer channel than native Proton packages and has broad Flatpak device and network permissions. Sender-display spoofing research is relevant to user phishing controls, though the identified issue was tested in the web interface.

**Questions and evidence to request.** Record data classification, business owner, account and SSO/MFA controls, approved package channel and hash, Flatpak maintainer and update policy, signature verification, data residency and retention, endpoint cache location and clearing, DLP and email journaling compatibility, incident notification process, backup/export, and offboarding. Ask whether the reported sender-display issue affects deployed desktop versions and how user training and mail authentication checks address it.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T13:52:45Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [Sender spoofing in Proton Mail via display-name homograph](https://alonsovidales.github.io/protonmail-sender-spoofing/) — researcher disclosure in September 2026; [dated republication](https://www.cyberhub.blog/article/32734-sender-spoofing-in-proton-mail-via-display-name-homograph) on 2026-09-30. The demonstrated behavior is in Proton Mail's **web interface** and OS notifications; it is service/UI risk context, not proof that the Linux Flatpak binary itself is vulnerable.

## Sources

- [Proton desktop app guide and OS support](https://proton.me/support/mail-desktop-app) (First party)
- [Proton Linux package and signing guidance](https://proton.me/support/set-up-proton-mail-linux) (First party)
- [Exact Flathub application](https://flathub.org/apps/me.proton.Mail) (Third party)
- [Exact Flatpak manifest and executable paths](https://github.com/flathub/me.proton.Mail/blob/master/me.proton.Mail.yml) (Third party)
- [Windows versioned application path](https://github.com/electron/electron/issues/51770) (Third party)
- [macOS Homebrew bundle target](https://formulae.brew.sh/cask/proton-mail) (Third party)
- [macOS 1.16.1 signer observation](https://addremoveprograms.com/application/protonmail/macos/) (Third party)
- [Windows 1.14 signer observation](https://addremoveprograms.com/application/protonmail/) (Third party)
- [Proton company history](https://proton.me/about) (First party)
- [Recent sender-display research](https://alonsovidales.github.io/protonmail-sender-spoofing/) (Third party)
- [NVD exact desktop CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Proton+Mail+desktop) (Third party)
