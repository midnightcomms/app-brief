---
title: Mattermost Desktop
slug: mattermost-desktop
category: collaboration
summary: Cross-platform Electron client for Mattermost channels, calls, files, and incident workflows.
vendor: Mattermost, Inc.
website: https://mattermost.com/
updated: '2026-12-10'
updated_utc: '2026-12-10T13:58:20Z'
supported_os:
- name: Windows
  scope: Vendor Microsoft Store and MSI desktop channels; Windows process and Program Files root are scoped to the MSI, not the Store package.
  source: https://docs.mattermost.com/install/desktop
  source_party: first-party
- name: macOS
  scope: Exact Mac App Store product 1614666244 plus separately distributed vendor DMG; bundle root is common but data and signing differ by channel.
  source: https://apps.apple.com/us/app/mattermost-desktop/id1614666244?mt=12
  source_party: first-party
- name: Linux
  scope: Vendor Linux packages plus community-provided Flathub com.mattermost.Desktop; listed executable and path are Flathub-specific.
  source: https://docs.mattermost.com/install/desktop
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: Mattermost.exe
    role: Main Windows desktop process for Mattermost MSI deployment
    source: https://docs.mattermost.com/deployment-guide/desktop/desktop-vdi-deployment
    source_party: first-party
  paths:
  - value: C:\Program Files\Mattermost\
    role: Vendor-documented per-machine MSI application root, not the Microsoft Store root
    source: https://docs.mattermost.com/deployment-guide/desktop/desktop-msi-installer-and-group-policy-install
    source_party: first-party
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: Mattermost
      role: Main macOS app executable named in Mattermost code-signing documentation
      source: https://kaakaa.github.io/mattermost-developer-documentation/contribute/desktop/code-signing/
      source_party: third-party
    paths:
    - value: /Applications/Mattermost.app/
      role: Vendor macOS DMG installation target; Mac App Store installs may use a managed bundle location
      source: https://docs.mattermost.com/deployment-guide/desktop/macos-desktop-install
      source_party: first-party
  Linux:
    processes:
    - value: com.Mattermost.Desktop
      role: Vendor Electron executable repackaged in community Flathub Flatpak
      source: https://github.com/flathub/com.mattermost.Desktop/blob/master/com.mattermost.Desktop.json
      source_party: third-party
    paths:
    - value: /app/main/com.Mattermost.Desktop
      role: Exact community Flatpak wrapper executable target
      source: https://github.com/flathub/com.mattermost.Desktop/blob/master/com.mattermost.Desktop.json
      source_party: third-party
    - value: /app/bin/mattermost-flatpak
      role: Flatpak shell wrapper for the vendor executable; transient launch context
      source: https://github.com/flathub/com.mattermost.Desktop/blob/master/com.mattermost.Desktop.json
      source_party: third-party
recent_research:
- title: Multiples vulnérabilités dans Mattermost Desktop App
  url: https://cert.ssi.gouv.fr/avis/CERTFR-2026-AVI-1040/
  published_utc: '2026-08-18'
  scope_note: French CERT advisory on multiple Mattermost Desktop flaws and affected versions before 6.2.3; assess the installed branch and Mattermost vendor bulletin.
---

# Mattermost Desktop

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:mattermost:mattermost_desktop:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Mattermost+Desktop). NVD exact Desktop CPE family is distinct from Mattermost Server and mobile. Eight CVEs were CPE-mapped and five more were verified exact Desktop product mentions in the same six-month window; a server-only record that merely mentioned desktop links was excluded.

## Application brief

Mattermost Desktop is the Electron client for a configured Mattermost server. It provides team and channel messaging, direct messages, file transfers, notifications, calls, and incident collaboration while retaining local configuration and cache. The [vendor install guide](https://docs.mattermost.com/install/desktop) instructs users to enter a server URL and authenticate; the app alone is not a hosted Mattermost server. The exact chart identity is the [Mac App Store product 1614666244](https://apps.apple.com/us/app/mattermost-desktop/id1614666244?mt=12), sold by Mattermost, Inc., and its listing states the client needs a Mattermost server. The vendor also distributes Windows and Linux builds and a macOS DMG.

## Operating system support

Mattermost [supports](https://mattermost.com/apps/) Windows, macOS, and Linux desktop clients. The Mac App Store listing is the reviewed chart record; [Mattermost's macOS deployment guide](https://docs.mattermost.com/deployment-guide/desktop/macos-desktop-install) distinguishes that Store build from the DMG. [Windows MSI documentation](https://docs.mattermost.com/deployment-guide/desktop/desktop-msi-installer-and-group-policy-install) distinguishes MSI, legacy per-user EXE, and Microsoft Store channels. Linux vendor archives and the [Flathub package](https://flathub.org/apps/com.mattermost.Desktop) are different distribution paths; Flathub explicitly says its package is community provided and unverified by Mattermost.

## Endpoint footprint

**Windows.** Vendor [VDI documentation](https://docs.mattermost.com/deployment-guide/desktop/desktop-vdi-deployment) names `Mattermost.exe` and `%APPDATA%\Mattermost` for user data. The current [MSI deployment guide](https://docs.mattermost.com/deployment-guide/desktop/desktop-msi-installer-and-group-policy-install) installs per-machine under `C:\Program Files\Mattermost\`; older EXE builds used `%LOCALAPPDATA%\Programs\mattermost-desktop\`. The generated process search guards the MSI root and can miss Microsoft Store or legacy EXE deployments. Cache subfolders include `Cache`, `Code Cache`, and `GPUCache`; configuration and sign-ins are retained independently of uninstall.

**macOS.** The [vendor DMG instructions](https://docs.mattermost.com/deployment-guide/desktop/macos-desktop-install) put `Mattermost.app` in `/Applications/`. A [product-specific signing example](https://kaakaa.github.io/mattermost-developer-documentation/contribute/desktop/code-signing/) names the `Mattermost` bundle executable. The [vendor desktop changelog](https://docs.mattermost.com/install/desktop-app-changelog.html) distinguishes Mac App Store container data under `/Users/<username>/Library/Containers/Mattermost.Desktop/Data/Library/Application Support/Mattermost` from DMG data under the normal user Application Support directory. Verify the installed Store bundle path and sandbox container rather than assuming DMG layout.

**Linux.** The [community Flatpak manifest](https://github.com/flathub/com.mattermost.Desktop/blob/master/com.mattermost.Desktop.json) defines ID `com.mattermost.Desktop`, command `mattermost-flatpak`, and wrapper `/app/bin/mattermost-flatpak` executing `/app/main/com.Mattermost.Desktop`. The [vendor's own Linux desktop-file script](https://github.com/mattermost/desktop/blob/master/src/assets/linux/create_desktop_file.sh) also names `com.Mattermost.Desktop` as the executable in archive builds. The Flatpak wrapper path is specific to that community package; native DEB/RPM paths differ.

## Network telemetry

The principal destination is the **organization-configured Mattermost server URL**, which may be self-hosted or cloud hosted; there is no single universal service domain for all deployments. The [install guide](https://docs.mattermost.com/install/desktop) has users provide that URL. HTTPS/WebSocket session traffic, file downloads, calls, and plugin content can vary by deployment. The desktop CVEs below show why connected-server content, popout windows, URL handling, and local-network access deserve review. Do not attribute arbitrary `mattermost.com` browsing to a desktop installation; correlate process, exact package, configured server, and session timing.

## Signing certificates

An independent [Windows 6.3.0 installer analysis](https://addremoveprograms.com/application/mattermostdesktop/) reports signer **Mattermost, Inc.** A historical [Mac Developer ID signing guide](https://kaakaa.github.io/mattermost-developer-documentation/contribute/desktop/code-signing/) shows the subject **Developer ID Application: Mattermost, Inc.** for DMG-style builds. The exact Mac App Store product lists Mattermost, Inc. as developer, but Store distribution and Apple signing do not prove that historical Developer ID leaf or fingerprint for the installed Store app. Validate the installed bundle's code signature and team ID; the Linux community Flatpak has its own package provenance.

## Company and iconography

Mattermost, Inc. is a United States collaboration software company. Its [2025 company datasheet](https://mattermost.com/wp-content/uploads/2025/11/About-Mattermost-Datasheet.pdf) says it was founded in 2015, and the [official company page](https://mattermost.com/company/about-us/) lists a Virginia office. The platform emphasizes self-hosted and regulated-team deployments. The Mac App Store and [vendor apps page](https://mattermost.com/apps/) show its current blue speech-bubble mark and desktop screenshots; the icon cannot prove that an executable is genuine.

## Analyst notes

Use package origin, process path, configured server, and version together. Separate desktop CVEs from Mattermost Server vulnerabilities: the local Electron client has its own update train. The NVD six-month keyword search found 14 records mentioning the Desktop App; **CVE-2026-133561** is a server landing-page redirect issue and was excluded, leaving 13 client-specific records. Eight have direct Desktop CPE mappings; five newer exact-product records are included via product mention while NVD mapping catches up. Some affect only older branches; compare installed versions with the [Mattermost security updates](https://docs.mattermost.com/security-guide/security-updates) and the app's release channel.

## TPRM intake considerations

**Potential risk.** The client stores server configuration, authentication material, downloaded files, and cache on the endpoint. Connected-server content and plugins can cross into desktop APIs. Recent CVEs include NTLM credential exposure, local-network access, pre-auth secret disclosure in diagnostics, and application denial of service. Calls, screen sharing, notifications, and filesystem access may involve additional permissions. Self-hosting changes which organization controls message data, updates, logs, and server security.

**Questions and evidence to request.** Record server hosting and data residency, business owner, SSO/MFA and session policy, client/server version compatibility, signed distribution channel, package hashes, update cadence and minimum fixed version, plugin governance, file retention, log and diagnostic export controls, local cache protection, call/screen-share permissions, network allowlists, backup, incident response, and account offboarding. Test whether client content can access internal destinations and whether diagnostics redact secrets on the deployed version.

## CVEs published in the past six months

**Verified NVD product mentions: at least 13.** These CVEs were published from 2026-06-10 through 2026-12-10 UTC and mention this product explicitly; checked 2026-12-10T13:57:50Z. Product mentions were reviewed alongside the mapped CPE family, so this is a minimum observed list, not an exhaustive product CVE count. Check the affected edition, OS, and version for each row.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-118985](https://nvd.nist.gov/vuln/detail/CVE-2026-118985) | 2026-12-02 | Repeated crafted authentication challenges from a connected server could block interaction with the whole Desktop window. | 3.1 (v3.1, LOW) |
| [CVE-2026-121591](https://nvd.nist.gov/vuln/detail/CVE-2026-121591) | 2026-11-18 | An unbounded Calls widget resize IPC message from a configured server could terminate the Desktop process. | 6.5 (v3.1, MEDIUM) |
| [CVE-2026-121590](https://nvd.nist.gov/vuln/detail/CVE-2026-121590) | 2026-11-17 | An unparseable server SiteURL could make the Desktop App unusable across restarts through an uncaught configuration exception. | 6.5 (v3.1, MEDIUM) |
| [CVE-2026-85240](https://nvd.nist.gov/vuln/detail/CVE-2026-85240) | 2026-11-16 | A malicious server could trigger a Desktop App crash with a download that causes a filesystem error during finalization. | 6.5 (v3.1, MEDIUM) |
| [CVE-2026-110941](https://nvd.nist.gov/vuln/detail/CVE-2026-110941) | 2026-11-16 | Secondary Desktop browser windows were omitted from the local-network access filter, allowing an attacker-controlled server to reach private resources. | 6.8 (v3.1, MEDIUM) |
| [CVE-2026-75588](https://nvd.nist.gov/vuln/detail/CVE-2026-75588) | 2026-09-17 | The Desktop internal URL check failed to validate the scheme, allowing a network-positioned attacker to downgrade a plugin popout connection. | 2.6 (v3.1, LOW) |
| [CVE-2026-12284](https://nvd.nist.gov/vuln/detail/CVE-2026-12284) | 2026-09-17 | The Desktop leaveCall IPC handler did not validate the sending server view, allowing a malicious connected server to disconnect another server call. | 3.7 (v3.1, LOW) |
| [CVE-2026-75025](https://nvd.nist.gov/vuln/detail/CVE-2026-75025) | 2026-09-16 | Server-rendered content in Desktop 6.2.0-6.2.2 could access local or private network resources; fixed in 6.2.3. | 4.7 (v3.1, MEDIUM) |
| [CVE-2026-75587](https://nvd.nist.gov/vuln/detail/CVE-2026-75587) | 2026-08-17 | Desktop diagnostics reports before the 6.2.3 fix could expose a configured pre-auth secret in plaintext to someone with the report or logs. | 3.6 (v3.1, LOW) |
| [CVE-2026-9602](https://nvd.nist.gov/vuln/detail/CVE-2026-9602) | 2026-07-17 | A malicious server could send a malformed web-to-desktop payload and crash the Desktop App. | 6.5 (v3.1, MEDIUM) |
| [CVE-2026-8075](https://nvd.nist.gov/vuln/detail/CVE-2026-8075) | 2026-07-17 | A malformed embedded-image link missing expected headers could crash other channel members Desktop App clients. | 6.5 (v3.1, MEDIUM) |
| [CVE-2026-8683](https://nvd.nist.gov/vuln/detail/CVE-2026-8683) | 2026-06-15 | A malicious server could crash the Desktop App by causing it to open an extremely long URL. | 6.5 (v3.1, MEDIUM) |
| [CVE-2026-6517](https://nvd.nist.gov/vuln/detail/CVE-2026-6517) | 2026-06-15 | NTLM credentials could be forwarded to attacker-controlled image hosts when a connected Mattermost server lacks the image proxy; affected older Desktop 5.5/6.1 branches. | 6.3 (v3.1, MEDIUM) |

## Threat intelligence and security research

- [Multiples vulnérabilités dans Mattermost Desktop App](https://cert.ssi.gouv.fr/avis/CERTFR-2026-AVI-1040/) — CERT-FR, 2026-08-18; lists multiple Desktop vulnerabilities and versions before 6.2.3. Its scope is the desktop client, not the server.
- [Mattermost Security Updates](https://docs.mattermost.com/security-guide/security-updates) — first-party bulletin index for Server, Desktop, Mobile, and Plugins, with product and affected-version filtering. Review exact Desktop advisory IDs for the deployed branch.

## Sources

- [Exact Mac App Store product 1614666244](https://apps.apple.com/us/app/mattermost-desktop/id1614666244?mt=12) (First party)
- [Mattermost desktop installation guide](https://docs.mattermost.com/install/desktop) (First party)
- [Mattermost macOS deployment](https://docs.mattermost.com/deployment-guide/desktop/macos-desktop-install) (First party)
- [Mattermost Windows MSI deployment](https://docs.mattermost.com/deployment-guide/desktop/desktop-msi-installer-and-group-policy-install) (First party)
- [Mattermost Windows VDI process and data paths](https://docs.mattermost.com/deployment-guide/desktop/desktop-vdi-deployment) (First party)
- [Community Linux Flatpak manifest](https://github.com/flathub/com.mattermost.Desktop/blob/master/com.mattermost.Desktop.json) (Third party)
- [Vendor Linux desktop-file executable](https://github.com/mattermost/desktop/blob/master/src/assets/linux/create_desktop_file.sh) (First party)
- [Desktop app changelog and data paths](https://docs.mattermost.com/install/desktop-app-changelog.html) (First party)
- [Windows signer observation](https://addremoveprograms.com/application/mattermostdesktop/) (Third party)
- [Historical Mac Developer ID subject](https://kaakaa.github.io/mattermost-developer-documentation/contribute/desktop/code-signing/) (Third party)
- [Mattermost company founding datasheet](https://mattermost.com/wp-content/uploads/2025/11/About-Mattermost-Datasheet.pdf) (First party)
- [CERT-FR desktop vulnerability advisory](https://cert.ssi.gouv.fr/avis/CERTFR-2026-AVI-1040/) (Third party)
- [NVD exact Desktop CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Mattermost+Desktop) (Third party)
