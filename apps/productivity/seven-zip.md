---
title: 7-Zip
slug: seven-zip
category: productivity
summary: Archive manager for creating and extracting compressed and encrypted files.
vendor: 7-Zip
website: https://www.7-zip.org/
updated: '2026-12-05'
updated_utc: '2026-12-05T21:57:39Z'
supported_os:
- name: Windows
  scope: Desktop archive manager; feature and version support follow the linked vendor requirements.
  source: https://www.7-zip.org/download.html
- name: Linux
  scope: Command-line tools; feature and version support follow the linked vendor requirements.
  source: https://www.7-zip.org/download.html
- name: macOS
  scope: Command-line tools; feature and version support follow the linked vendor requirements.
  source: https://www.7-zip.org/download.html
indicators:
  binaries:
  - value: 7zFM.exe
    role: File Manager GUI
    source: https://github.com/ScoopInstaller/Main/blob/master/bucket/7zip.json
  - value: 7zG.exe
    role: Windows GUI helper
    source: https://github.com/ScoopInstaller/Main/blob/master/bucket/7zip.json
  - value: 7z.exe
    role: Full-featured console archiver
    source: https://github.com/ip7z/7zip/blob/main/DOC/readme.txt
    source_party: first-party
  - value: 7za.exe
    role: Standalone console archiver for major formats
    source: https://github.com/ip7z/7zip/blob/main/DOC/readme.txt
    source_party: first-party
  - value: 7zr.exe
    role: Reduced standalone console archiver
    source: https://github.com/ip7z/7zip/blob/main/DOC/readme.txt
    source_party: first-party
  - value: 7zz.exe
    role: Standalone console archiver for all formats
    source: https://github.com/ip7z/7zip/blob/main/DOC/readme.txt
    source_party: first-party
  paths:
  - value: C:\Program Files\7-Zip\
    role: Installer example directory; configurable at install time
    source: https://www.7-zip.org/faq.html
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: 7z
      role: Homebrew full-featured console archiver
      source: https://github.com/Homebrew/homebrew-core/blob/main/Formula/s/sevenzip.rb
    - value: 7za
      role: Homebrew standalone console archiver
      source: https://github.com/Homebrew/homebrew-core/blob/main/Formula/s/sevenzip.rb
    - value: 7zr
      role: Homebrew reduced console archiver
      source: https://github.com/Homebrew/homebrew-core/blob/main/Formula/s/sevenzip.rb
    - value: 7zz
      role: Homebrew or official standalone console archiver
      source: https://github.com/Homebrew/homebrew-core/blob/main/Formula/s/sevenzip.rb
    paths:
    - value: /opt/homebrew/bin/7zz
      role: Homebrew script at the Apple Silicon default prefix; prefix can vary
      source: https://github.com/Homebrew/homebrew-core/blob/main/Formula/s/sevenzip.rb
    - value: /usr/local/bin/7zz
      role: Homebrew script at the Intel macOS default prefix; prefix can vary
      source: https://github.com/Homebrew/homebrew-core/blob/main/Formula/s/sevenzip.rb
  Linux:
    processes:
    - value: 7z
      role: Debian package console archiver
      source: https://packages.debian.org/trixie/amd64/7zip/filelist
    - value: 7za
      role: Debian package standalone archiver
      source: https://packages.debian.org/trixie/amd64/7zip/filelist
    - value: 7zr
      role: Debian package reduced archiver
      source: https://packages.debian.org/trixie/amd64/7zip/filelist
    - value: 7zz
      role: Debian standalone archiver
      source: https://packages.debian.org/trixie/amd64/7zip-standalone/filelist
    paths:
    - value: /usr/bin/7z
      role: Debian launcher
      source: https://packages.debian.org/trixie/amd64/7zip/filelist
    - value: /usr/bin/7zz
      role: Debian standalone launcher
      source: https://packages.debian.org/trixie/amd64/7zip-standalone/filelist
    - value: /usr/lib/7zip/
      role: Debian package executable directory
      source: https://packages.debian.org/trixie/amd64/7zip/filelist
recent_research: []
---

# 7-Zip

## Application brief

[7-Zip](https://www.7-zip.org/) is a local archive manager and command-line file archiver. It creates and extracts 7z, ZIP, and other formats; 7z supports high compression and AES-256 encryption. The Windows build includes a File Manager and console tools. Linux and macOS packages provide command-line tools, with executable names varying by distribution and package manager. Archive handling can create or extract executable content, making process context and extracted-file provenance useful during triage.

## Endpoint footprint

[The upstream source inventory](https://github.com/ip7z/7zip/blob/main/DOC/readme.txt) (First party) describes the Windows console variants `7z.exe`, `7za.exe`, `7zr.exe`, and `7zz.exe`; the [Scoop package manifest](https://github.com/ScoopInstaller/Main/blob/master/bucket/7zip.json) (Third party) also names the File Manager and GUI helper. The [vendor FAQ](https://www.7-zip.org/faq.html) (First party) uses `C:\Program Files\7-Zip\` as an installer example and says the directory can be changed. The [Homebrew formula](https://github.com/Homebrew/homebrew-core/blob/main/Formula/s/sevenzip.rb) (Third party) builds `7z`, `7za`, `7zr`, and `7zz` for macOS and Linux, with launcher scripts under its prefix and binaries under `libexec`. [Debian package file lists](https://packages.debian.org/trixie/amd64/7zip/filelist) (Third party) provide concrete Linux `/usr/bin` and `/usr/lib/7zip` paths. These package-specific paths are leads, not universal installation guarantees.

## Network telemetry

No stable, process-specific service destination was established in the reviewed sources for this profile. The catalog does not turn a homepage or broad vendor domain into an endpoint network indicator. For an investigation, correlate `DeviceNetworkEvents` with the observed process, tenant configuration, proxy logs, and the vendor's current network requirements.

## Signing certificates

No current certificate subject, serial, and fingerprint were verified for the Windows binary from the selected sources. The signing KQL joins observed process hashes to Defender's certificate table; validate the actual signature and trust chain before using it for policy.

## Company and iconography

7-Zip is an individual-led software project associated with developer **Igor Pavlov**. The [Library of Congress format record](https://www.loc.gov/preservation/digital/formats/fdd/fdd000539.shtml) (Third party) dates the project to 1999; this is a product-history date, not a verified company incorporation date. The [vendor FAQ](https://www.7-zip.org/faq.html) (First party) states that use is free, including in commercial organizations, without registration or payment. The [official project site](https://www.7-zip.org/) (First party) identifies the product brand and iconography; package distributors may use their own artwork. A contracting entity, headquarters, and country of origin are not established by these sources, so intake should request them if a vendor relationship exists.

## Analyst notes

Confirm the installation owner, package version, path, signer, user, and deployment date. Process-name presence alone does not establish unauthorized use or prove the connected account belongs to the organization.

## TPRM intake considerations

**Potential risk.** Archive extraction and encryption can affect malware exposure and data egress visibility. Assess the actual configuration and access scope before assigning a control rating.

**Questions and evidence to request.**

- Record the package source (vendor download, Homebrew, Debian, or another distributor), version, device scope, and update owner. For this local utility, verify who can invoke the tool and whether scripts use it; SSO and hosted-account controls are generally outside its function.
- Map the data processed: Archive contents, extracted files, passwords entered by users, and recent file paths. Specify region, retention, deletion, cross-border transfers, and subprocessors; review the DPA if the service is externally hosted.
- Confirm update channel, patch cadence, application or plugin controls, vulnerability disclosure, incident notification, and recovery commitments applicable to this product.
- Test log export and endpoint removal. Define offboarding for accounts, tokens, local software, cached data, and externally stored content.

## Threat intelligence and security research

No reviewed security or malware research is linked to this profile as of its last updated UTC timestamp. Check current vendor advisories and independent reporting before relying on this list.
