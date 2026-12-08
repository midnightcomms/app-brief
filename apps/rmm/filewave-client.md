---
title: FileWave Client
slug: filewave-client
summary: Privileged FileWave endpoint client for inventory, software delivery, scripting, and remote support.
vendor: FileWave AG
website: https://filewave.com/
category: rmm
updated: '2026-12-08'
updated_utc: '2026-12-08T22:05:09Z'
supported_os:
- name: Windows
  scope: Native FileWave Client service and optional Kiosk on supported Windows desktops and servers.
  source: https://kb.filewave.com/books/downloads/page/filewave-version-1700
  source_party: first-party
- name: macOS
  scope: Native privileged FileWave Client daemon and optional Kiosk on supported Macs.
  source: https://kb.filewave.com/books/downloads/page/filewave-version-1700
  source_party: first-party
- name: Linux
  scope: Native Debian-family client begins with FileWave 17.0; older Linux imaging components are a different deployment scope.
  source: https://kb.filewave.com/books/downloads/page/filewave-version-1700
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: fwcld.exe
    role: FileWave Client Windows service; correlate with the FileWave install path and authorized server.
    source: https://kb.filewave.com/books/filewave-client/page/filewave-client-status-check-how-to-ask-the-client-what-it-is-doing-on-macos-and-windows
    source_party: first-party
  - value: fwGUI.exe
    role: Legacy user-facing client helper in FileWave 15.5 and earlier; not expected as the primary 17.0 service.
    source: https://kb.filewave.com/books/filewave-client/page/executing-a-client-side-script-based-verification
    source_party: first-party
    detect: false
  paths:
  - value: 'C:\Program Files\FileWave\client\fwcld.exe'
    role: Vendor-documented current Windows client image; pair with fwcld.exe.
    source: https://kb.filewave.com/books/filewave-client/page/filewave-client-status-check-how-to-ask-the-client-what-it-is-doing-on-macos-and-windows
    source_party: first-party
  - value: 'C:\Program Files (x86)\FileWave\fwcld.exe'
    role: Legacy 32-bit FileWave client path; useful for older installations, not a 17.0 default.
    source: https://kb.filewave.com/books/filewave-client/page/filewave-client-status-check-how-to-ask-the-client-what-it-is-doing-on-macos-and-windows/revisions/801
    source_party: first-party
    detect: false
  - value: 'C:\ProgramData\FileWave\FWClient\'
    role: Client logs and identity certificates; corroborating artifact only.
    source: https://kb.filewave.com/books/filewave-general-info/page/filewave-log-file-locations
    source_party: first-party
    detect: false
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: fwcld
      role: Privileged FileWave Client launch daemon.
      source: https://kb.filewave.com/books/filewave-general-info/page/filewave-components
      source_party: first-party
    paths:
    - value: /usr/local/sbin/FileWave.app/Contents/MacOS/fwcld
      role: Vendor-documented macOS client executable path.
      source: https://kb.filewave.com/books/filewave-client/page/filewave-client-status-check-how-to-ask-the-client-what-it-is-doing-on-macos-and-windows
      source_party: first-party
    - value: /usr/local/etc/fwcld.plist
      role: macOS client configuration, including the tenant server address; context only.
      source: https://kb.filewave.com/books/filewave-client/page/filewave-client-configuration-settings
      source_party: first-party
      detect: false
  Linux:
    processes:
    - value: fwcld
      role: Native FileWave 17.0 Linux client process; match the installed filewave-client DEB package for attribution.
      source: https://kb.filewave.com/books/downloads/page/filewave-version-1700
      source_party: first-party
    paths: []
recent_research:
- title: 'FileWave Technical Bulletin 2026-004: Certificate Issue Affecting FileWave Client on macOS'
  url: https://notifications.filewave.com/blog/filewave-technical-bulletin-2026-004-certificate-issue-affecting-filewave-client-on-macos?hs_amp=true
  published_utc: '2026-07-30'
  scope_note: A closed Apple Developer account left Kiosk-related macOS code untrusted; FileWave described a signing transition issue rather than a software compromise.
- title: 'FileWave Technical Bulletin 2026-004: macOS Client Recovery Steps Are Now Available'
  url: https://notifications.filewave.com/blog/filewave-technical-bulletin-2026-004-macos-client-recovery-steps-available
  published_utc: '2026-07-31'
  scope_note: Corrected macOS packages and a vendor recovery path were released for affected FileWave environments.
---

# FileWave Client

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:filewave:filewave:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=FileWave). FileWave suite CPE; CVE impact must be checked against the affected server, client, or other component.

## Application brief

FileWave Client is the installed management component of FileWave's unified endpoint-management suite. On Windows it runs as a Local System service; on macOS its daemon runs as root. It reports inventory, receives software and configuration assignments, executes approved scripts, and can participate in remote-support workflows. FileWave 17.0 added a native Debian-family Linux client; earlier Linux imaging clients are a separate scope. The [component guide](https://kb.filewave.com/books/filewave-general-info/page/filewave-components) and [17.0 release](https://kb.filewave.com/books/downloads/page/filewave-version-1700) distinguish Client, Central, Server, Booster, Kiosk, and MDM enrollment.

## Endpoint footprint

**Windows:** `fwcld.exe` is the service image at `C:\Program Files\FileWave\client\fwcld.exe` on current clients. Older 32-bit versions used `C:\Program Files (x86)\FileWave\fwcld.exe`; `fwGUI.exe` was a legacy helper, while the 17.0 Kiosk takes over its user interaction. The service name `filewavewinclient` and client log directory `C:\ProgramData\FileWave\FWClient\` provide corroboration. [Current path](https://kb.filewave.com/books/filewave-client/page/filewave-client-status-check-how-to-ask-the-client-what-it-is-doing-on-macos-and-windows), [service](https://kb.filewave.com/books/filewave-client/page/psexec-as-a-helper-in-troubleshooting), [logs](https://kb.filewave.com/books/filewave-general-info/page/filewave-log-file-locations).

**macOS:** The privileged `fwcld` image is `/usr/local/sbin/FileWave.app/Contents/MacOS/fwcld`, with configuration at `/usr/local/etc/fwcld.plist`. Vendor documentation also references `/usr/local/bin/fwcld` in some operations, so verify the real image path and version before writing a strict path rule. [Status check](https://kb.filewave.com/books/filewave-client/page/filewave-client-status-check-how-to-ask-the-client-what-it-is-doing-on-macos-and-windows); [certificate troubleshooting](https://kb.filewave.com/books/filewave-client/page/clearing-filewave-client-certs).

**Linux:** FileWave 17.0 introduced the `filewave-client` DEB package and `fwcld` process for managed Debian-family devices. The reviewed vendor release establishes the process and package but not a stable absolute Linux executable path. Linux process detections therefore need package ownership and tenant context. [Release notes](https://kb.filewave.com/books/downloads/page/filewave-version-1700).

## Network telemetry

The client connects to its configured FileWave Server, not a universal public tenant hostname. The client configuration stores the server FQDN; port 20015 is a configuration value that maps to TLS TCP 20017. Current documentation also describes inventory on TCP 20443 and NATS client messages on TCP 20022; assigned Boosters may receive client content. Correlate `fwcld` with the organization's authorized server address and the relevant FileWave version. A port or FileWave web-domain hit alone does not establish an enrolled agent. [Client settings](https://kb.filewave.com/books/filewave-client/page/filewave-client-configuration-settings); [port matrix](https://kb.filewave.com/books/filewave-general-info/page/default-tcp-and-udp-port-usage).

## Signing certificates

A current release-specific Windows signer subject or certificate fingerprint was not independently established. FileWave's [July 2026 technical bulletin](https://notifications.filewave.com/blog/filewave-technical-bulletin-2026-004-certificate-issue-affecting-filewave-client-on-macos?hs_amp=true) reports former macOS Team ID `UWMR88SA8G` for affected Kiosk-related code and says FileWave moved to a replacement signing certificate. That former Team ID is historical context, not a current signing allowlist. Review the deployed package signature and version before trusting signer telemetry.

## Company and iconography

[FileWave's company page](https://filewave.com/about) states FileWave AG was founded in Switzerland in 1992 and lists its Swiss headquarters. Its product brand uses the FileWave wordmark and a separate Kiosk interface; neither is a reliable endpoint identity without `fwcld`, package, and server association. FileWave AG's [legal imprint](https://www.filewave.com/imprint) corroborates the Swiss entity.

## Analyst notes

Differentiate a managed FileWave Client from FileWave Central (administrator console), Server, Booster, imaging client, and Apple MDM-only enrollment. Check `fwcld` image path, service/package ownership, assigned server, and recent inventory communication. Do not treat the 2026 macOS certificate warning as proof of malware; verify whether corrected packages were deployed. Avoid making a hard Linux path claim until a product-scoped package manifest is reviewed.

## TPRM intake considerations

Request the hosting model and region, data collected from endpoints, administrator RBAC and MFA, approval and audit controls for scripts and remote control, consent prompts, certificate lifecycle, endpoint-to-server and Booster trust, package signing, enrollment token handling, retention, subprocessors, and incident response for server compromise. Ask whether macOS systems affected by the 2026 signing transition received corrected packages and whether Linux 17.0 client features are enabled.

## CVEs published in the past six months

**NVD count for mapped CPE: not established.** The review window was 2026-06-08 through 2026-12-08 UTC; checked 2026-12-08T22:05:09Z. The exact version NVD CVE query returned older entries, but the six-month product-family virtual-match query returned HTTP 404; a complete CPE-associated count was not established. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [FileWave Technical Bulletin 2026-004: Certificate Issue Affecting FileWave Client on macOS](https://notifications.filewave.com/blog/filewave-technical-bulletin-2026-004-certificate-issue-affecting-filewave-client-on-macos?hs_amp=true) (published 2026-07-30 UTC). Explains a certificate transition that caused macOS to distrust affected Kiosk-related FileWave Client code.
- [FileWave Technical Bulletin 2026-004: macOS Client Recovery Steps Are Now Available](https://notifications.filewave.com/blog/filewave-technical-bulletin-2026-004-macos-client-recovery-steps-available) (published 2026-07-31 UTC). Documents corrected package availability for affected clients.

## Credits and sources

- [FileWave 17.0 release and platform support](https://kb.filewave.com/books/downloads/page/filewave-version-1700) (First party)
- [FileWave components](https://kb.filewave.com/books/filewave-general-info/page/filewave-components) (First party)
- [Client status and paths](https://kb.filewave.com/books/filewave-client/page/filewave-client-status-check-how-to-ask-the-client-what-it-is-doing-on-macos-and-windows) (First party)
- [Client configuration](https://kb.filewave.com/books/filewave-client/page/filewave-client-configuration-settings) (First party)
- [Port matrix](https://kb.filewave.com/books/filewave-general-info/page/default-tcp-and-udp-port-usage) (First party)
- [FileWave company history](https://filewave.com/about) (First party)
- [FileWave legal imprint](https://www.filewave.com/imprint) (First party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=FileWave) (Third party)
