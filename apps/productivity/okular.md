---
title: Okular
slug: okular
category: productivity
summary: KDE document viewer and annotator for PDF, EPUB, comics, images and other formats.
vendor: KDE
website: https://okular.kde.org/
updated: '2026-12-07'
updated_utc: '2026-12-07T13:07:35Z'
supported_os:
- name: Windows
  scope: Official desktop availability; executable evidence for this OS, if any, is stated separately.
  source: https://okular.kde.org/download/
  source_party: first-party
- name: macOS
  scope: KDE offers untested nightly builds for Apple Silicon and Intel Macs; a stable macOS release is not established.
  source: https://okular.kde.org/download/
  source_party: first-party
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/org.kde.okular
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: okular-bin
      role: Reviewed Flathub launch process
      source: https://github.com/flathub/org.kde.okular/blob/master/org.kde.okular.json
      source_party: third-party
    paths:
    - value: /app/bin/okular-bin
      role: Reviewed Flathub launch executable image
      source: https://github.com/flathub/org.kde.okular/blob/master/org.kde.okular.json
      source_party: third-party
      detect: true
    - value: ~/.var/app/org.kde.okular/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research:
- title: 'Okular: Arbitrary code execution in javascript engine'
  url: https://kde.org/info/security/advisory-20261112-1.txt
  published_utc: '2026-11-12'
  scope_note: 'First-party KDE security advisory for CVE-2026-124454: a crafted PDF can trigger
    JavaScript-engine use-after-free in Okular before 26.08.2. Reviewed Flathub source is 26.08.3.
    Numeric CVSS was not stated by KDE.'
- title: 'DSA-6676-1: okular security update'
  url: https://lists.debian.org/debian-security-announce/2026/msg00598.html
  published_utc: '2026-12-01'
  scope_note: Debian independently confirms CVE-2026-124454 and its patched Debian package. This
    is a distribution advisory, not a separate CVE or a claim about the Flathub build.
---

# Okular

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:kde:okular:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Okular). NVD has the product family a:kde:okular; match affected versions to the installed Flathub build.

## Application brief

Okular is KDE’s multi-format document viewer. It renders PDF, EPUB, DjVu, Markdown, images and comic archives through format-specific backends, and supports annotations, forms, text selection and printing. The reviewed org.kde.okular Flatpak builds Okular 26.08.3, then renames the native installed /app/bin/okular image to /app/bin/okular-bin and installs a shell launcher at /app/bin/okular. The launch wrapper sets a Flatpak runtime temporary directory and execs okular-bin. The native image, package ID and document-opening context should be correlated for presence; generic PDF parsers and backends are not unique Okular executables. [Official product](https://okular.kde.org/) (First party); [exact Flathub listing](https://flathub.org/apps/org.kde.okular) (Third party).

## Operating system support

- **Windows:** Official desktop availability; executable evidence for this OS, if any, is stated separately. [Source](https://okular.kde.org/download/) (first-party).
- **macOS:** KDE offers untested nightly builds for Apple Silicon and Intel Macs; a stable macOS release is not established. [Source](https://okular.kde.org/download/) (first-party).
- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/org.kde.okular) (third-party).

## Endpoint footprint

KDE lists macOS ARM and Intel builds only under **untested nightly builds**. A current, product-specific macOS executable image and installed bundle path were not established, so this page does not use the Linux Flatpak `okular-bin` image for Mac detection. [KDE downloads](https://okular.kde.org/download/) (First party).

The reviewed [Flatpak manifest](https://github.com/flathub/org.kde.okular/blob/master/org.kde.okular.json) declares `okular` as its launch command. The Linux process inventory includes `okular-bin`, with executable path `/app/bin/okular-bin`. The Flatpak per-app data and configuration root is `~/.var/app/org.kde.okular/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

The Flatpak grants network access and the CUPS printing socket, but no fixed product telemetry domain was established. A user can open network documents, follow document hyperlinks or use network printing; destinations depend on the document, user action and KDE integration. A URL embedded in an untrusted PDF or a printer destination is not proof of Okular installation. Correlate requests with the /app/bin/okular-bin process and exact Flatpak identity, and distinguish user-opened content from background application behavior.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **KDE** [on the package listing](https://flathub.org/apps/org.kde.okular) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

KDE is an international open-source community announced by Matthias Ettrich in 1996. KDE e.V., formed in Germany in 1997, represents the community legally and financially. KDE publishes Okular and its application branding; the reviewed Flathub build carries the Okular icon. The project’s origin year and KDE e.V.’s founding year have distinct scopes. No signer subject for this exact Linux Flatpak was established. [History source](https://kde.org/contact/) (First Party). [Flathub package and icon](https://flathub.org/apps/org.kde.okular) (Third party).

## Analyst notes

Exact chart identity is org.kde.okular. Its Flathub command is the /app/bin/okular shell wrapper, while the native executable is /app/bin/okular-bin per explicit post-install rename and wrapper exec in the manifest; presence rules should use okular-bin, not generic PDF-related processes. Windows and Linux have official stable distribution routes; the official macOS builds are described as untested nightlies, so macOS support has that scope. KDE dates its community to 1996 and its German legal representative KDE e.V. to 1997; the project is international, and Germany is origin/legal-base context, not a universal development location. The current Flatpak manifest renames the application icon to okular. No Flatpak-specific certificate subject was verified. NVD has the exact a:kde:okular CPE family. NVD keyword and exact-ID API searches did not yet return the newly assigned CVE-2026-124454, but KDE’s first-party 2026-11-12 advisory and Debian’s 2026-12-01 advisory verify it. KDE rates it High without a numeric CVSS; the CVE row leaves score unavailable. Earlier Okular advisories dated 2026-05-11 are outside the six-month window. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Treat PDFs and other document formats as untrusted input; review parser, JavaScript and embedded-action exposure and keep Okular and bundled backends patched. KDE’s November 2026 advisory describes code execution through a crafted PDF in vulnerable builds before 26.08.2; this reviewed Flatpak source is 26.08.3. The manifest grants full host filesystem, network, CUPS, audio and Bluetooth access, so assess document confidentiality, print destination policy, annotations/forms, external links and package update cadence. Determine support and signing for the actual distribution channel; a Flathub publisher label is not a signing-certificate subject.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**Publisher advisory CVEs: at least 1.** The publisher's linked advisories assign these CVE IDs in the 2026-06-06 through 2026-12-06 UTC publication window; checked 2026-12-06T20:28:18Z. This list comes from product-scoped publisher advisories rather than a complete NVD CPE association; scores and affected versions come from the advisory when available. Verify the installed version before treating an endpoint as vulnerable. This is a minimum observed list.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-124454](https://kde.org/info/security/advisory-20261112-1.txt) | 2026-11-12 | A crafted PDF can trigger a use-after-free in Okular’s optional, default-enabled PDF JavaScript engine and potentially execute code when opened. [Vendor confirmation](https://kde.org/info/security/advisory-20261112-1.txt) | Not scored (High vendor rating) |

## Threat intelligence and security research

- [Okular: Arbitrary code execution in javascript engine](https://kde.org/info/security/advisory-20261112-1.txt) (2026-11-12 UTC): First-party KDE security advisory for CVE-2026-124454: a crafted PDF can trigger JavaScript-engine use-after-free in Okular before 26.08.2. Reviewed Flathub source is 26.08.3. Numeric CVSS was not stated by KDE.
- [DSA-6676-1: okular security update](https://lists.debian.org/debian-security-announce/2026/msg00598.html) (2026-12-01 UTC): Debian independently confirms CVE-2026-124454 and its patched Debian package. This is a distribution advisory, not a separate CVE or a claim about the Flathub build.

## Sources

- [Okular Flathub package and icon](https://flathub.org/apps/org.kde.okular) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/org.kde.okular/blob/master/org.kde.okular.json) (Third party)
- [Product-specific executable mapping](https://github.com/flathub/org.kde.okular/blob/master/org.kde.okular.json) (Third Party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Platform availability](https://okular.kde.org/download/) (First party)
- [Publisher or project history](https://kde.org/contact/) (First Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Okular) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
