---
title: Rufus
slug: rufus
category: utilities
summary: Windows utility for formatting removable media and creating bootable USB installation drives.
vendor: Akeo Consulting
website: https://rufus.ie/
chart_aliases:
- source_type: windows
  source_id: 9PC3H3V7Q9CH
  name: Rufus
  identity_source: https://apps.microsoft.com/detail/9pc3h3v7q9ch
  corroboration_source: https://github.com/pbatard/rufus/issues/1735
  scope_note: The maintainer confirms exact Store ID as his official build; vendor FAQ names rufus.exe but exact
    current Store image path was not verified.
updated: '2026-12-07'
updated_utc: '2026-12-07T03:45:50Z'
supported_os:
- name: Windows
  scope: Official Rufus Microsoft Store item 9PC3H3V7Q9CH; exact Store executable path not established.
  source: https://github.com/pbatard/rufus/issues/1735
  source_party: first-party
indicators:
  binaries:
  - value: rufus.exe
    role: Vendor-documented unversioned Rufus executable; Microsoft Store folder unverified
    source: https://github.com/pbatard/rufus/wiki/FAQ
    source_party: first-party
  paths: []
  domains: []
  certificates: []
recent_research:
- title: Heap buffer overflow in UpdateMD5Sum() from a short md5sum.txt line in an ISO
  url: https://github.com/pbatard/rufus/security/advisories/GHSA-877g-r8h5-fq8p
  published_utc: '2026-11-05'
  scope_note: Project advisory; affected version must be verified against Store build.
- title: Unqualified Executable Search Path resulting in Local Privilege Escalation
  url: https://github.com/pbatard/rufus/security/advisories/GHSA-xh22-8phc-hw8j
  published_utc: '2026-11-05'
  scope_note: Project advisory; affected version must be verified against Store build.
---

# Rufus

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Rufus%20Akeo%20Microsoft%20Store). No exact CPE was verified for Store item 9PC3H3V7Q9CH; generic Rufus version matches need installed-build confirmation.

## Application brief

[Rufus](https://rufus.ie/) formats removable drives and writes bootable USB media from ISO or disk images. The project’s maintainer [personally confirms](https://github.com/pbatard/rufus/issues/1735) the ranked [Microsoft Store item 9PC3H3V7Q9CH](https://apps.microsoft.com/detail/9pc3h3v7q9ch) as his official listing. This card covers that Store identity, while standalone portable executables and earlier AppX releases have different installation paths.

## Operating system support

Rufus is a **Windows** utility. The official Store item is a Windows desktop package; macOS and Linux tools with similar boot-media functions are separate products.

## Endpoint footprint

The [maintainer’s FAQ](https://github.com/pbatard/rufus/wiki/FAQ) identifies `rufus.exe` and versioned `rufus-#.#.exe` filenames and says update-check preferences are stored under `HKEY_CURRENT_USER\Software\Akeo Consulting\Rufus\`. The [maintainer’s Store confirmation](https://github.com/pbatard/rufus/issues/1735) establishes the exact chart item, but no current executable image path inside its Store package was independently verified. A process-name hit is a product presence lead, not proof of this Store package. Check Store package identity, version, signer, and image path locally before promoting the chart OS to complete.

## Network telemetry

Rufus can check for updates and optionally fetch Windows ISO download scripts or images. The [FAQ](https://github.com/pbatard/rufus/wiki/FAQ) explains that an executable literally named `rufus.exe` enables update checks by default, while versioned filenames prompt. No single runtime hostname proves the Store package; downloaded ISO and update endpoints may change. Attribute network traffic to a validated Rufus image and user action.

## Signing certificates

The [official site](https://rufus.ie/) says release executables should be signed as **Akeo Consulting** for version 1.3.0 onward, with older versions naming Pete Batard. This establishes an expected signer name for official releases, but not a current Store-package leaf certificate, fingerprint, or serial. A [historical Store issue](https://github.com/pbatard/rufus/issues/1690) shows the app checking for the Akeo Consulting signature. Validate the actual installed image’s Authenticode chain.

## Company and iconography

[Akeo Consulting](https://akeo.ie/) states it was established in **2010** in **Ireland** and names Rufus among its open-source projects (First party). The project source marks Pete Batard’s copyright from [2011](https://github.com/pbatard/rufus/blob/master/src/rufus.h). The official site uses a USB-drive visual mark. That icon and display name are easy to imitate; match the maintainer-confirmed Store ID and signer.

## Analyst notes

Rufus often runs elevated and writes removable media, so a legitimate session can look destructive. Review user, elevation, selected device, image source, child processes, and output media. The maintainer-confirmed Store identity should not be inferred from an unguarded `rufus.exe` basename alone.

## TPRM intake considerations

**Potential risk.** Rufus can erase and re-partition removable drives, write operating-system images, and process untrusted ISO content at elevated privilege. USB media can carry sensitive data or be used to bypass approved deployment workflows.

**Questions and evidence to request.** Identify authorized operators, approved images and download sources, removable-media controls, elevation policy, hashing and signature validation, update cadence, incident response for malicious images, storage of logs and registry settings, and Store package verification.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [Heap buffer overflow in UpdateMD5Sum() from a short md5sum.txt line in an ISO](https://github.com/pbatard/rufus/security/advisories/GHSA-877g-r8h5-fq8p) — project advisory, 2026-11-05; affected versions through 4.16 beta, patched 4.16. The report concerns crafted ISO processing and had no CVE ID at review.
- [Unqualified Executable Search Path resulting in Local Privilege Escalation](https://github.com/pbatard/rufus/security/advisories/GHSA-xh22-8phc-hw8j) — project advisory, 2026-11-05; affected 4.15, patched 4.16. The report concerns elevated child process lookup and had no CVE ID at review.

Check the installed Store build version before applying either advisory.

## Sources

- [Rufus official site and signature guidance](https://rufus.ie/) (First party)
- [Maintainer confirmation of exact Store item](https://github.com/pbatard/rufus/issues/1735) (First party)
- [Rufus FAQ with process and registry names](https://github.com/pbatard/rufus/wiki/FAQ) (First party)
- [Rufus Store issue with signature-check log](https://github.com/pbatard/rufus/issues/1690) (First party)
- [Akeo Consulting company history](https://akeo.ie/) (First party)
- [2026 project security advisories](https://github.com/pbatard/rufus/security/advisories/GHSA-877g-r8h5-fq8p) (First party publication; reporter supplied findings)
