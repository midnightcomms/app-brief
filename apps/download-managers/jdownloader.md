---
title: JDownloader
slug: jdownloader
category: download-managers
summary: Java download manager that resolves links, schedules transfers, and extracts archives.
vendor: AppWork GmbH
website: https://jdownloader.org/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:25:10Z'
supported_os:
- name: Windows
  scope: Official desktop availability; executable evidence for this OS, if any, is stated separately.
  source: https://jdownloader.org/download/index
  source_party: first-party
- name: macOS
  scope: Official macOS installer; installed product image and path are not established by the installer artifact.
  source: https://jdownloader.org/download/index
  source_party: first-party
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/org.jdownloader.JDownloader
  source_party: third-party
indicators:
  binaries:
  - value: JDownloader2.exe
    role: Official Windows launcher; separate OS build.
    source: https://support.jdownloader.org/en/knowledgebase/article/jdownloader-directory-files-folders-cleanup
    source_party: first-party
    detect: false
  - value: JDownloader2Update.exe
    role: Official Windows updater; separate OS build.
    source: https://support.jdownloader.org/en/knowledgebase/article/jdownloader-directory-files-folders-cleanup
    source_party: first-party
    detect: false
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: java
      role: Reviewed Flathub launch process
      source: https://github.com/flathub/org.jdownloader.JDownloader/blob/master/jd-wrapper.sh
      source_party: third-party
      command_line_marker: /jdownloader/JDownloader.jar
      require_marker: true
    paths:
    - value: /app/jre/bin/java
      role: Reviewed runtime image path; context only with a required product command-line marker
      source: https://github.com/flathub/org.jdownloader.JDownloader/blob/master/jd-wrapper.sh
      source_party: third-party
      detect: false
    - source_party: third-party
      value: /app/bin/jd-wrapper
      detect: false
      source: https://github.com/flathub/org.jdownloader.JDownloader/blob/master/jd-wrapper.sh
      role: Product-specific launch shell script; it execs Java and is not the sustained native
        image.
    - source_party: third-party
      value: /app/extra/JDownloader.jar
      detect: false
      source: https://github.com/flathub/org.jdownloader.JDownloader/blob/master/org.jdownloader.JDownloader.yaml
      role: SHA-256-pinned bootstrap JAR copied into the per-user data folder if needed.
    - value: ~/.var/app/org.jdownloader.JDownloader/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# JDownloader

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=JDownloader). No exact current NVD CPE was returned for the reviewed JDownloader product search; similar names and dependencies are excluded. NVD keyword CPE and CVE queries returned no exact product entry. Do not substitute jDownloads (Joomla), Java runtime, FFmpeg, file-host plugins, or the malicious May 2026 installer link targets.

## Application brief

JDownloader 2 is a Java-based download manager for HTTP and file-hosting links. LinkGrabber and host plugins resolve URLs, account and premium-host credentials can be saved, transfers can be queued or rate-limited, archives can be extracted, and an optional MyJDownloader service enables remote control. The exact org.jdownloader.JDownloader Flatpak is a Linux desktop bundle: its /app/bin/jd-wrapper shell script checks a per-user JDownloader.jar, copies a SHA-256-pinned bootstrap JAR from /app/extra when needed, and execs Java with -jar. The running native image is /app/jre/bin/java; the product-specific process clue is the /jdownloader/JDownloader.jar command-line fragment. Core.jar, update files, and plug-ins may change through the separately signed in-app updater. Generic Java, FFmpeg, browser, or archive-tool activity does not establish this product. [Official product](https://jdownloader.org/) (First party); [exact Flathub listing](https://flathub.org/apps/org.jdownloader.JDownloader) (Third party).

## Operating system support

- **Windows:** Official desktop availability; executable evidence for this OS, if any, is stated separately. [Source](https://jdownloader.org/download/index) (first-party).
- **macOS:** Official macOS installer; installed product image and path are not established by the installer artifact. [Source](https://jdownloader.org/download/index) (first-party).
- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/org.jdownloader.JDownloader) (third-party).

## Endpoint footprint

The [official download page](https://jdownloader.org/download/index) offers macOS installers. The [Homebrew cask](https://formulae.brew.sh/cask/jdownloader) names `JDownloader 2 Installer.app/Contents/MacOS/JavaApplicationStub`, which belongs to the installer, not an installed JDownloader product process. JDownloader is Java based and may use a separate runtime or user install directory; no unique Mac product image/path is asserted. (First-party availability; third-party installer packaging).

The reviewed [Flatpak manifest](https://github.com/flathub/org.jdownloader.JDownloader/blob/master/org.jdownloader.JDownloader.yaml) declares `jd-wrapper` as its launch command. The Linux process inventory includes `java`, with executable path `/app/jre/bin/java`. The Flatpak per-app data and configuration root is `~/.var/app/org.jdownloader.JDownloader/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

Additional sourced paths (context only; excluded from detections):

- **Windows context path:** `%LOCALAPPDATA%\JDownloader 2.0\` — Typical Windows installation directory, not the reviewed Linux Flatpak path. [Source](https://support.jdownloader.org/en/knowledgebase/article/locate-find-jdownloader-installation-directory) (First party).
- **Linux context path:** `~/.var/app/org.jdownloader.JDownloader/data/jdownloader/` — Flatpak per-user JAR, Core.jar, update, and temporary-file directory; content may self-update. [Source](https://github.com/flathub/org.jdownloader.JDownloader/blob/master/jd-wrapper.sh) (First party).

## Network telemetry

Downloads connect to arbitrary user-supplied hosts and redirect targets, so a destination alone is weak presence evidence. Product-specific flows can include JDownloader update and plugin delivery, optional MyJDownloader account/remote-control traffic, captcha services, and premium-host logins. The reviewed Flatpak grants network and Download/removable-media filesystem access. Correlate the java image with the /jdownloader/JDownloader.jar command-line fragment, exact Flatpak ID, per-app JAR/update files, and download job context. Avoid storing full URLs or account tokens in broad telemetry exports.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **Appwork GmbH** [on the package listing](https://flathub.org/apps/org.jdownloader.JDownloader) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

AppWork GmbH is a German software company based in Abenberg. Its public company page identifies JDownloader as its first product and names the firm and managers; third-party LEI data dates the legal entity to 2009. The JDownloader project predates the company and was founded in 2007. The exact Flathub desktop entry uses the familiar blue-green globe with a curved yellow download arrow. AppWork GmbH is the vendor-stated Windows installer signer, while the icon and Flatpak publisher label are not signing evidence. [History source](https://lei.bloomberg.com/leis/view/529900ZOW6HSQ54MVJ82) (Third Party). [Flathub package and icon](https://flathub.org/apps/org.jdownloader.JDownloader) (Third party).

## Analyst notes

AppWork GmbH traces to the JDownloader project, which began in 2007; the German company formed in 2009 according to its LEI record and a co-founder account. The reviewed Flathub manifest pins a 2025-11-04 bootstrap JAR and uses a mutable per-user JAR for execution, so hash or path claims should be revision-scoped. Official support identifies JDownloader2.exe and JDownloader2Update.exe as Windows launcher/updater images, and a typical Windows installation under %LOCALAPPDATA%\JDownloader 2.0. AppWork states genuine Windows installer signatures show AppWork GmbH; this does not assert a signing certificate for the Linux Flatpak. No exact JDownloader NVD CPE or product CVE was returned in the six-month search. The May website compromise was outside the six-month research publication window and must not be presented as an affected Flatpak build. The generated Defender KQL, Sigma, and LogScale process templates require both the interpreter image and the product-specific command-line marker; the runtime and wrapper paths remain context only.

## TPRM intake considerations

**Potential risk.** Approve allowed content sources and handle copyrighted or prohibited material, file types, and executable downloads under endpoint policy. Review stored file-host accounts, proxy settings, optional MyJDownloader remote control, captcha integrations, auto-extraction, download destinations, and retention. Verify the Flatpak remote, pinned bootstrap JAR, and subsequent in-app RSA-signed updates; distinguish the official Windows AppWork GmbH signer from an arbitrary copied installer. In May 2026, attacker-edited website links briefly delivered malicious Windows alternative and Linux shell installers; AppWork says the Flatpak and in-app update channels were not affected. That event precedes this six-month article window but remains material vendor-intake history.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-06 through 2026-12-06 UTC; checked 2026-12-06T20:28:18Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence, security, or malware research story from the reviewed six-month window was verified. This is a research disposition, not a safety verdict.

## Sources

- [JDownloader Flathub package and icon](https://flathub.org/apps/org.jdownloader.JDownloader) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/org.jdownloader.JDownloader/blob/master/org.jdownloader.JDownloader.yaml) (Third party)
- [Product-specific executable mapping](https://github.com/flathub/org.jdownloader.JDownloader/blob/master/jd-wrapper.sh) (Third Party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Platform availability](https://jdownloader.org/download/index) (First party)
- [Publisher or project history](https://lei.bloomberg.com/leis/view/529900ZOW6HSQ54MVJ82) (Third Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=JDownloader) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
