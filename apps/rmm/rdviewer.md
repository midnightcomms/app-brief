---
title: RdViewer
slug: rdviewer
category: rmm
summary: Chinese remote-control suite with an installed Windows client and self-hostable relay options.
vendor: Jinan Kuai’an Network Technology Co., Ltd.
website: https://www.rdviewer.com/
supported_os:
- name: Windows
  scope: Vendor documents a Windows remote-control client and service.
  source: https://www.rdviewer.com/3895.html
  source_party: first-party
- name: macOS
  scope: Vendor download page advertises a macOS client; install path was not verified.
  source: https://www.rdviewer.com/download
  source_party: first-party
- name: Linux
  scope: Vendor download page advertises a Linux client; install path was not verified.
  source: https://www.rdviewer.com/download
  source_party: first-party
indicators:
  binaries:
  - value: rdclient.exe
    role: Vendor-named remote-control client; pair with documented installation root.
    source: https://www.rdviewer.com/3895.html
    source_party: first-party
  paths:
  - value: C:\Program Files (x86)\rdviewer\rdclient\
    role: Vendor-documented client directory; installer/edition may vary.
    source: https://www.rdviewer.com/3895.html
    source_party: first-party
  domains: []
  certificates: []
windows_process_path_guard: true
platform_indicators: {}
recent_research:
- title: A “Disk Manager” that installs someone else’s remote desktop
  url: https://rogueauthority.org/signed-disk-manager-installs-rdviewer-backdoor
  published_utc: '2026-10-16'
  scope_note: Fake Disk Manager installer deployed relabelled RdViewer as a SYSTEM service; case-specific
    artifacts.
updated: '2026-12-07'
updated_utc: '2026-12-07T13:05:28Z'
---

# RdViewer

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=RdViewer). No exact RdViewer product CPE was established in the NVD Dictionary review.

## Application brief

[RdViewer](https://www.rdviewer.com/) provides remote desktop, terminal, file transfer and managed client deployment, with optional self-hosted relay nodes. The [vendor uninstall guide](https://www.rdviewer.com/3895.html) identifies its Windows client and service, and [LOLRMM](https://lolrmm.io/tools/rdviewer/) documents a separate malicious-delivery history. The similarly named Pierschel RdClient is a distinct product.

## Endpoint footprint

The [vendor guide](https://www.rdviewer.com/3895.html) removes service `rd_service`, stops `rdclient.exe`, and deletes `C:\Program Files (x86)\rdviewer\rdclient\`. The directory is the guarded detection prefix. [LOLRMM](https://lolrmm.io/tools/rdviewer/) also records `rdService.exe` in a July campaign and relabelled `dmservice.exe`/`diskmgr.exe` in an October campaign; these are campaign-scoped, not default product images. macOS and Linux are advertised on the [download page](https://www.rdviewer.com/download), but exact resident process/path names were not verified, so no Unix endpoint hunt is emitted.

## Operating system support

**Windows**, **macOS**, **Linux**. Deployment type and installer options may change paths.

## Network telemetry

RdViewer can use vendor or self-hosted relay nodes. Installation and campaign relay addresses are deployment-specific; the observed `rdviewer.oss-cn-hangzhou.aliyuncs.com` host is a download location, not a universal agent check-in. Inspect the enrolled relay configuration and compare the destination with an approved support deployment.

## Signing certificates

No certificate was established as universal across RdViewer editions. The October campaign used relabelled and re-signed components; an observed signer on those files cannot establish the legitimate publisher of every client. Review signature, original filename, path and relay configuration together.

## Company and iconography

The [vendor site](https://www.rdviewer.com/) identifies Jinan Kuai’an Network Technology Co., Ltd. and supplies current Chinese product branding/iconography. A defensible company founding year was not verified in this review; the vendor name indicates a Chinese legal entity, but legal domicile should be checked during intake.

## Analyst notes

[Rogue Authority](https://rogueauthority.org/signed-disk-manager-installs-rdviewer-backdoor) reported an October 2026 fake disk-manager installer that deployed renamed RdViewer components as SYSTEM. Treat `C:\ProgramData\host` and the reported relay as campaign evidence only; do not match them as generic RdViewer. Review service creation, installer parent, signature chain, relay configuration and remote session history.

## TPRM intake considerations

Ask whether relay nodes are vendor-hosted or self-hosted, their region and retention, operator MFA and role model, consent prompts, file-transfer and clipboard controls, session recording, client updates, emergency account revocation, and device de-enrollment. Assess software-supply and certificate controls for locally branded clients.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T13:03:37Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [A “Disk Manager” that installs someone else’s remote desktop](https://rogueauthority.org/signed-disk-manager-installs-rdviewer-backdoor) — Fake Disk Manager installer deployed relabelled RdViewer as a SYSTEM service; case-specific artifacts.

## Credits and sources

- [https://www.rdviewer.com/3895.html](https://www.rdviewer.com/3895.html) (First party; Windows service and install root)
- [https://www.rdviewer.com/download](https://www.rdviewer.com/download) (First party; platform claims)
- [https://rogueauthority.org/signed-disk-manager-installs-rdviewer-backdoor](https://rogueauthority.org/signed-disk-manager-installs-rdviewer-backdoor) (Third party; October 2026 abuse case)
- [https://lolrmm.io/tools/rdviewer/](https://lolrmm.io/tools/rdviewer/) (Third party; product artifacts and campaign distinctions)
- [https://lolrmm.io/about/](https://lolrmm.io/about/) (Third party; LOLRMM credit)
