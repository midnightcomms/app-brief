---
title: Remote Ripple
slug: remote-ripple
vendor: GlavSoft LLC
website: https://remoteripple.com/
summary: Free VNC viewer that initiates remote desktop sessions from Windows and macOS to a separately installed
  VNC server.
category: rmm
supported_os:
- name: Windows
  scope: Technician/operator VNC viewer; the remote host requires separate VNC server software.
  source: https://remoteripple.com/download/
  source_party: first-party
- name: macOS
  scope: Technician/operator VNC viewer; no product-scoped macOS process or application-bundle path was confirmed
    in this review.
  source: https://remoteripple.com/download/
  source_party: first-party
indicators:
  binaries:
  - value: RemoteRipple.exe
    role: Windows operator-side VNC viewer executable
    source: https://lolrmm.io/tools/remote-ripple/
    source_party: third-party
    detect: true
  paths:
  - value: C:\Program Files\Remote Ripple\
    role: Observed 64-bit Windows viewer installation directory
    source: https://lolrmm.io/tools/remote-ripple/
    source_party: third-party
    detect: true
  - value: C:\Program Files (x86)\Remote Ripple\
    role: Observed 32-bit Windows viewer installation directory
    source: https://lolrmm.io/tools/remote-ripple/
    source_party: third-party
    detect: true
  domains: []
  certificates: []
recent_research: []
updated: '2026-12-08'
updated_utc: '2026-12-08T22:01:14Z'
---

# Remote Ripple

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Remote%20Ripple). No exact NVD CPE for the GlavSoft Remote Ripple viewer was established; TightVNC server and other VNC products are separate.

## Application brief

Remote Ripple is GlavSoft’s VNC client for initiating remote desktop sessions. The viewer stores a list of recent sessions and supports clipboard exchange and file transfer when the remote VNC server offers the necessary extension. It is installed on the operator computer; a remote host needs separate VNC server software such as TightVNC. Therefore a Remote Ripple process indicates a potential viewing endpoint, not an unattended remote-control agent on the target. [Vendor guide](https://remoteripple.com/getting-started/).

## Endpoint footprint

LOLRMM records the Windows executable `RemoteRipple.exe` in `C:\Program Files\Remote Ripple\` or `C:\Program Files (x86)\Remote Ripple\`. These are viewer-side paths. The vendor offers macOS download, but no current product-scoped macOS executable or installation path was verified; no Mac process template should be generated from a guessed app name. Android and iOS versions are outside this endpoint catalog.

## Operating system support

- **Windows:** Technician/operator VNC viewer; the remote host requires separate VNC server software. ([source](https://remoteripple.com/download/); first-party).
- **macOS:** Technician/operator VNC viewer; no product-scoped macOS process or application-bundle path was confirmed in this review. ([source](https://remoteripple.com/download/); first-party).

## Network telemetry

The vendor describes direct VNC connections to operator-configured host addresses, default TCP port 5900, with configurable port. There is no universal Remote Ripple cloud destination to hunt for. Inspect destination, approved server inventory, authentication, and the viewer process together. [Getting started](https://remoteripple.com/getting-started/).

## Signing certificates

A current code-signing subject and leaf certificate for the exact Windows viewer build were not established. Validate the installed executable’s signature and publisher locally; the product owner GlavSoft LLC is a business identity, not a verified signing assertion.

## Company and iconography

GlavSoft LLC has published TightVNC and Remote Ripple software since 2006; its [company site](https://glavsoft.com/) states the timeline, while its [contacts page](https://glavsoft.ru/contacts/) places the firm in Russia. The Remote Ripple site uses a distinct viewer icon and product wordmark visible on its [about page](https://remoteripple.com/about/); keep the viewer branding separate from TightVNC Server.

## Analyst notes

These indicators are application-presence leads. Confirm complete executable path, installed version, source package, signer, management owner, and an approved support record before attributing authorized use. An indicator hit alone does not prove a successful remote session or malicious intent.

## TPRM intake considerations

Assess whether technicians may connect to unapproved VNC hosts, how server credentials are managed, whether TLS/encryption is supplied by the actual VNC server or a network tunnel, and whether clipboard or file transfer is permitted. Request the endpoint fleet’s VNC server inventory separately; approval of the Remote Ripple viewer does not authorize installation of any server component.

**Intake evidence requests**

- Show the installer or package, exact version, publisher, signer, and update chain.
- Document remote-access consent, role permissions, MFA, and session audit retention.
- List endpoint data collected, transfer endpoints, residency, and deletion procedures.
- Demonstrate offboarding, agent removal, and revocation of unattended access.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-08 through 2026-12-08 UTC; checked 2026-12-08T22:01:14Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat, malware, or vulnerability research published in the six months from 2026-06-08 through 2026-12-08 UTC was verified. This is a research gap, not a claim that the viewer cannot be abused.

## Credits and sources

- [https://remoteripple.com/](https://remoteripple.com/) (First party)
- [https://remoteripple.com/about/](https://remoteripple.com/about/) (First party)
- [https://remoteripple.com/download/](https://remoteripple.com/download/) (First party)
- [https://remoteripple.com/getting-started/](https://remoteripple.com/getting-started/) (First party)
- [https://lolrmm.io/tools/remote-ripple/](https://lolrmm.io/tools/remote-ripple/) (Third party)
- [https://glavsoft.com/](https://glavsoft.com/) (First party)
- [https://glavsoft.ru/contacts/](https://glavsoft.ru/contacts/) (First party)
- [https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Remote%20Ripple](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Remote%20Ripple) (Third party)
