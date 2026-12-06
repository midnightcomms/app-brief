---
title: Signal Desktop
slug: signal-desktop
category: collaboration
summary: End-to-end encrypted messaging client linked to a Signal mobile account.
vendor: Signal
website: https://signal.org/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:09:48Z'
supported_os:
- name: Windows
  scope: Linked desktop client; feature and version support follow the linked vendor requirements.
  source: https://support.signal.org/hc/en-us/articles/360008216551-Installing-Signal
- name: macOS
  scope: Linked desktop client; feature and version support follow the linked vendor requirements.
  source: https://support.signal.org/hc/en-us/articles/360008216551-Installing-Signal
- name: Linux
  scope: Linked desktop client; feature and version support follow the linked vendor requirements.
  source: https://support.signal.org/hc/en-us/articles/360008216551-Installing-Signal
- name: Android
  scope: Primary mobile app; feature and version support follow the linked vendor requirements.
  source: https://support.signal.org/hc/en-us/articles/360008216551-Installing-Signal
- name: iOS
  scope: Primary mobile app; feature and version support follow the linked vendor requirements.
  source: https://support.signal.org/hc/en-us/articles/360008216551-Installing-Signal
indicators:
  binaries:
  - value: Signal.exe
    role: Windows application process
    source: https://github.com/ScoopInstaller/Extras/blob/master/bucket/signal.json
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: Signal
      role: Signal Desktop macOS executable observed in the project's 8.31.0 issue
      source: https://github.com/signalapp/Signal-Desktop/issues/8064
      source_party: third-party
    paths:
    - value: /Applications/Signal.app/Contents/MacOS/Signal
      role: Signal Desktop macOS executable observed in version 8.31.0; user-local installs may differ
      source: https://github.com/signalapp/Signal-Desktop/issues/8064
      source_party: third-party
  Linux:
    processes:
    - value: signal-desktop
      role: Signal executable invoked by the Flathub launcher
      source: https://github.com/flathub/org.signal.Signal/blob/d3b3181c914ae1c23612ddb85af1f3c93fe8acc8/signal-desktop.sh
      source_party: third-party
    paths:
    - value: /app/Signal/signal-desktop
      role: Signal executable path invoked by the Flathub launcher
      source: https://github.com/flathub/org.signal.Signal/blob/d3b3181c914ae1c23612ddb85af1f3c93fe8acc8/signal-desktop.sh
      source_party: third-party
recent_research: []
---

# Signal Desktop

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:signal:signal-desktop:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Signal). NVD identifies the Signal desktop client under signal-desktop; mobile Messenger is excluded.

## Application brief

[Signal Desktop](https://signal.org/) is end-to-end encrypted messaging client linked to a Signal mobile account. The desktop app stores local messaging data and must be linked to an Android or iPhone installation before use. Features and OS support can vary by package and plan; see the support table below.

## Endpoint footprint

The community package manifest identifies `Signal.exe` on Windows. [Review the source](https://github.com/ScoopInstaller/Extras/blob/master/bucket/signal.json) alongside the observed file hash and signer. A stable default Windows executable directory was not established from the reviewed sources; confirm the observed `FolderPath` before attribution. The generated searches are presence leads; a filename can be copied or renamed.

On macOS, a [Signal Desktop project issue](https://github.com/signalapp/Signal-Desktop/issues/8064) records version 8.31.0's `Signal` executable at `/Applications/Signal.app/Contents/MacOS/Signal`. This is user-submitted evidence in the project tracker; corroborate against the installed package, especially if Signal was installed outside `/Applications`.

The [Flathub manifest](https://github.com/flathub/org.signal.Signal/blob/d3b3181c914ae1c23612ddb85af1f3c93fe8acc8/org.signal.Signal.yaml) (Third party) installs Signal Desktop's DEB and a wrapper. The [wrapper](https://github.com/flathub/org.signal.Signal/blob/d3b3181c914ae1c23612ddb85af1f3c93fe8acc8/signal-desktop.sh) invokes `signal-desktop` at `/app/Signal/signal-desktop` through Zypak. This is an in-sandbox path for `org.signal.Signal`; correlate it with the Flatpak app ID.

## Network telemetry

No stable, process-specific service destination was established in the reviewed sources for this profile. The catalog does not turn a homepage or broad vendor domain into an endpoint network indicator. For an investigation, correlate `DeviceNetworkEvents` with the observed process, tenant configuration, proxy logs, and the vendor's current network requirements.

## Signing certificates

No current certificate subject, serial, and fingerprint were verified for the Windows binary from the selected sources. The signing KQL joins observed process hashes to Defender's certificate table; validate the actual signature and trust chain before using it for policy.

## Company and iconography

The product is published under the **Signal** brand. The [official product site](https://signal.org/) is the reference for current company and product iconography. Confirm the contracting legal entity, subsidiaries, and any reseller relationship during intake; this catalog does not redistribute the logo.

## Analyst notes

Confirm the installation owner, package version, path, signer, user, and deployment date. Process-name presence alone does not establish unauthorized use or prove the connected account belongs to the organization.

## TPRM intake considerations

**Potential risk.** Encrypted conversations outside enterprise retention and e-discovery workflows can create records gaps. Assess the actual configuration and access scope before assigning a control rating.

**Questions and evidence to request.**

- Identify the purchased edition, deployment method, administrator or operator roles, devices in scope, and any third-party access. Obtain configuration evidence for SSO, MFA, least privilege, and audit logging where the product supports them.
- Map the data processed: Message history, attachments, contacts, and linked-device identifiers. Specify region, retention, deletion, cross-border transfers, and subprocessors; review the DPA if the service is externally hosted.
- Confirm update channel, patch cadence, application or plugin controls, vulnerability disclosure, incident notification, and recovery commitments applicable to this product.
- Test log export and endpoint removal. Define offboarding for accounts, tokens, local software, cached data, and externally stored content.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-05 through 2026-12-05 UTC and associated with the mapped CPE family; checked 2026-12-05T22:59:43Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

No reviewed security or malware research is linked to this profile as of its last updated UTC timestamp. Check current vendor advisories and independent reporting before relying on this list.
