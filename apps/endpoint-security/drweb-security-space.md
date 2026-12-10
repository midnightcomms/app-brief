---
title: Dr.Web Security Space
slug: drweb-security-space
category: endpoint-security
summary: Cross-platform home antivirus suite with Windows, Mac and Linux agents plus a separate Android application.
vendor: Doctor Web, Ltd.
website: https://www.drweb.com/
updated: '2026-12-10'
updated_utc: '2026-12-10T16:12:34Z'
supported_os:
- name: Windows
  scope: Security Space 12.x Windows agent and file-system protection components.
  source: https://www.drweb.com/landing/sysreqdrweb?lng=en
  source_party: first-party
- name: macOS
  scope: Security Space for macOS 12.7; Mac app and privileged helper are distinct from Windows agent.
  source: https://cdn-download.drweb.com/pub/drweb/mac/12.7/documentation/html/en/hmcontent.html
  source_party: first-party
- name: Linux
  scope: Security Space 11.1 workstation package with Dr.Web scanning engine and guard components.
  source: https://cdn-download.drweb.com/pub/drweb/unix/workstation/11.1/documentation/drweb-11.1-ss-linux-en.pdf
  source_party: first-party
- name: Android
  scope: Separate Security Space mobile application; no Windows/Mac/Linux executable equivalence.
  source: https://www.drweb.com/landing/sysreqdrweb?lng=en
  source_party: first-party
indicators:
  binaries:
  - value: dwservice.exe
    role: Windows Dr.Web control service in a 2026 product-labeled endpoint log; shared Dr.Web family.
    source: https://www.bleepingcomputer.com/forums/t/812948/dr-web-cureit-removal/
    source_party: third-party
    detect: true
  paths:
  - value: C:\Program Files\DrWeb\
    role: Publisher default Windows installation root for Security Space 12.x; service path corroborated in 2026 log.
    source: https://support.drweb.com/show_faq/?lng=en&question=13992
    source_party: first-party
    detect: true
  domains: []
  certificates: []
windows_process_path_guard: true
recent_research:
- title: Dr.Web December 2026 product component changelog
  url: https://news.drweb.com/changelog/
  published_utc: '2026-12-02'
  scope_note: Publisher release record includes Security Space components; not a product-specific attack report.
platform_indicators:
  macOS:
    processes:
    - value: Dr.Web for macOS
      role: Dr.Web Mac application process named in the publisher's version 12 uninstall inventory; shared product-family component, so confirm Security Space entitlement.
      source: https://cdn-download.drweb.com/pub/drweb/mac/12/documentation/html/en/installation_and_removal.html
      source_party: first-party
    paths:
    - value: /Applications/Dr.Web/Dr.Web for macOS.app/
      role: Dr.Web Mac application bundle in the publisher's version 12 uninstall inventory, also present in the 12.7 business manual; package identity still required.
      source: https://cdn-download.drweb.com/pub/drweb/mac/12/documentation/html/en/installation_and_removal.html
      source_party: first-party
  Linux:
    processes:
    - value: drweb-se
      role: Linux Security Space 11.1 scanning engine executable.
      source: https://cdn-download.drweb.com/pub/drweb/unix/workstation/11.1/documentation/drweb-11.1-ss-linux-en.pdf
      source_party: first-party
      detect: true
    paths:
    - value: /opt/drweb.com/bin/
      role: Publisher-documented Linux Security Space executable tree.
      source: https://cdn-download.drweb.com/pub/drweb/unix/workstation/11.1/documentation/html/en/configfile_parameters.htm
      source_party: first-party
      detect: true
---

# Dr.Web Security Space

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Dr.Web%20Security%20Space). Windows, Mac and Linux Security Space use different version branches; no exact cross-platform product CPE association was verified.

## Application brief

[Doctor Web’s current requirements](https://www.drweb.com/landing/sysreqdrweb?lng=en) enumerate Security Space for Windows, macOS and Linux, with a separate Android product. The suite combines resident file scanning, on-demand scans, web and email protection and optional firewall/central management functions that differ by OS. [December 2026 publisher changes](https://news.drweb.com/changelog/) show active maintenance of the Windows 12.6 and Mac 12.7 branches; Linux workstation documentation remains at 11.1.

## Endpoint footprint

**Windows:** A [2026 endpoint log](https://www.bleepingcomputer.com/forums/t/812948/dr-web-cureit-removal/) records `dwservice.exe` in `C:\Program Files\DrWeb\` with Dr.Web Security Space enabled, corroborating the [publisher default root](https://support.drweb.com/show_faq/?lng=en&question=13992). The service name is shared across Dr.Web products, so confirm installed display name.

**macOS:** The [publisher's version 12 uninstall inventory](https://cdn-download.drweb.com/pub/drweb/mac/12/documentation/html/en/installation_and_removal.html) names the running `Dr.Web for macOS` application and `/Applications/Dr.Web/Dr.Web for macOS.app/` bundle; the [12.7 business manual](https://cdn-download.drweb.com/pub/drweb/mac/12.7/business/html/dss/en/installation_and_removal.html) corroborates the same process and bundle. These are Dr.Web Mac family indicators, not a standalone proof of a Security Space consumer entitlement; check installed product and license.

**Linux:** The [Security Space 11.1 manual](https://cdn-download.drweb.com/pub/drweb/unix/workstation/11.1/documentation/drweb-11.1-ss-linux-en.pdf) identifies `drweb-se` and the `drweb-workstations` root package under `/opt/drweb.com/`.

## Operating system support

The [publisher requirements page](https://www.drweb.com/landing/sysreqdrweb?lng=en) lists Windows, macOS, Linux and Android. Per-OS package and version branches are different; the Linux drweb-se hit is not a Windows or Mac indicator, and the Android app does not confer desktop coverage.

## Network telemetry

Publisher requirements mention Internet access for updates and optional cloud services. Linux can also run in centralized protection mode against a local server. No fixed destination was verified as unique to the home Security Space product. Distinguish direct vendor update traffic from centrally managed traffic and correlate with each platform’s actual agent.

## Signing certificates

The [2026 Windows endpoint log](https://www.bleepingcomputer.com/forums/t/812948/dr-web-cureit-removal/) attributes the installed service file to Doctor Web, Ltd. This is file publisher information in a third-party log, not a verified current certificate fingerprint or chain. Mac and Linux signing identities were not confirmed for the current builds.

## Company and iconography

[Doctor Web’s history](https://company.drweb.com/history/?lng=en) dates its corporate founding to 2003, and a [publisher company booklet](https://st.drweb.com/static/new-www/files/2012/20_years_270x210mm_en.pdf) places its Russian headquarters in Moscow. Dr.Web uses a green spider mark. For intake, validate the legal entity, sanctions/export considerations and update/data-transfer geography with current counsel and supplier documents.

## Analyst notes

The Windows service and Linux scanning engine are product-family leads and can appear in centrally managed or other Dr.Web packages. Confirm installed Security Space package, license mode, component version and service health. The Mac package path is intentionally context-only until a 12.7 sample is checked.

## TPRM intake considerations

Potential risk includes privileged file and network inspection, cloud/centralized update channels, quarantine and remote policy administration. Request OS-specific component manifests, code-signing proof, update endpoints, sample data and retention, management-server role, administrative access, vulnerability management, incident notification, geopolitical processing and EDR coexistence.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T16:03:37Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [Dr.Web December 2026 product component changelog](https://news.drweb.com/changelog/) — 2026-12-02; Publisher release record includes Security Space components; not a product-specific attack report.

## Sources

- [Current Security Space OS requirements](https://www.drweb.com/landing/sysreqdrweb?lng=en) (First Party)
- [2026 Dr.Web product changelog](https://news.drweb.com/changelog/) (First Party)
- [2026 Windows product-labeled process log](https://www.bleepingcomputer.com/forums/t/812948/dr-web-cureit-removal/) (Third Party)
- [Publisher Windows install defaults](https://support.drweb.com/show_faq/?lng=en&question=13992) (First Party)
- [Security Space Linux 11.1 manual](https://cdn-download.drweb.com/pub/drweb/unix/workstation/11.1/documentation/drweb-11.1-ss-linux-en.pdf) (First Party)
- [Security Space macOS 12.7 manual index](https://cdn-download.drweb.com/pub/drweb/mac/12.7/documentation/html/en/hmcontent.html) (First Party)
- [Mac version 12 process and bundle inventory](https://cdn-download.drweb.com/pub/drweb/mac/12/documentation/html/en/installation_and_removal.html) (First Party)
- [Mac 12.7 corroborating inventory](https://cdn-download.drweb.com/pub/drweb/mac/12.7/business/html/dss/en/installation_and_removal.html) (First Party)
- [Doctor Web company history](https://company.drweb.com/history/?lng=en) (First Party)
