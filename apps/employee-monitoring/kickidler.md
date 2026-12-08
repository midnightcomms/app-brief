---
title: Kickidler 1.0
slug: kickidler
vendor: TELE LINK SOFT (TLS) CY LTD
website: https://www.kickidler.com/for-it/docs/
summary: Employee monitoring suite whose installed Grabber and Viewer can also provide remote desktop control.
category: employee-monitoring
updated: '2026-12-08'
updated_utc: '2026-12-08T22:18:24Z'
supported_os:
- name: Windows
  scope: Kickidler 1.0 Grabber and Viewer; Server is also available. KeepActive 2.0 is a separate generation.
  source: https://www.kickidler.com/for-it/docs/system-requirements.html
  source_party: first-party
- name: macOS
  scope: Kickidler 1.0 Grabber and Viewer; no macOS Server. Vendor lists macOS 11–27 and requires Rosetta on Apple silicon.
  source: https://www.kickidler.com/for-it/docs/system-requirements.html
  source_party: first-party
- name: Linux
  scope: Kickidler 1.0 Grabber and Viewer on selected X.Org distributions; Server also available, including headless use.
  source: https://www.kickidler.com/for-it/docs/system-requirements.html
  source_party: first-party
indicators:
  binaries:
  - value: grabber.exe
    role: Windows Grabber observed in vendor FAQ and independent product analysis; generic basename requires installation-path guard.
    source: https://xakep.ru/2018/12/12/kickidler/
    source_party: third-party
  - value: grabberAgent.exe
    role: Historical Windows Grabber child process observed in independent analysis; confirm current build.
    source: https://covert-pro.com/portfolio-view/covert-vs-kickidler/
    source_party: third-party
    detect: false
  - value: grabberSubAgent.exe
    role: Historical Windows Grabber child process observed in independent analysis; confirm current build.
    source: https://covert-pro.com/portfolio-view/covert-vs-kickidler/
    source_party: third-party
    detect: false
  paths:
  - value: C:\Program Files\TeleLinkSoftHelper\bin\
    role: Historical hidden-mode Windows Grabber service directory; installation can be customized.
    source: https://kraqozorus.com/en/publications/case-study-how-hunters-international-and-friends-target-your-hypervisors
    source_party: third-party
  - value: C:\Program Files\TeleLinkSoft\log\
    role: Vendor-documented standard Windows Grabber log directory, not an executable location.
    source: https://www.kickidler.com/for-it/docs/installation/
    source_party: first-party
    detect: false
  - value: C:\ProgramData\E891C8F2-6D3B-5E17-7F3C-9A1D4E2B8C60\log\
    role: Vendor-documented hidden Grabber log directory for a current installation variant; context only.
    source: https://www.kickidler.com/for-it/docs/installation/
    source_party: first-party
    detect: false
  domains: []
  certificates: []
windows_process_path_guard: true
platform_indicators:
  macOS:
    processes:
    - value: KickidlerGrabberAgent
      role: macOS Grabber agent named by the publisher in its permissions and installation support guide.
      source: https://www.kickidler.com/for-it/faq/
      source_party: first-party
    paths:
    - value: /usr/local/opt/kickidlergrabber/bin/KickidlerGrabberAgent
      role: Vendor-documented macOS Grabber agent executable path.
      source: https://www.kickidler.com/for-it/faq/
      source_party: first-party
    - value: /usr/local/opt/kickidlergrabber/log
      role: Vendor-documented macOS Grabber logs, not executable evidence.
      source: https://www.kickidler.com/for-it/docs/installation/
      source_party: first-party
      detect: false
  Linux:
    processes: []
    paths:
    - value: /opt/TeleLinkSoftHelper/log
      role: Vendor-documented Linux Grabber log directory; exact executable basename remains unverified.
      source: https://www.kickidler.com/for-it/docs/installation/
      source_party: first-party
      detect: false
    - value: /opt/TeleLinkSoftHelper/config
      role: Vendor-documented Linux Grabber configuration directory; context only.
      source: https://www.kickidler.com/for-it/faq/
      source_party: first-party
      detect: false
recent_research: []
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Kickidler
  scope_note: The NVD CPE API was inaccessible during this review. A 2024 Kickidler CVE was located outside the six-month window, but no exact 1.0 CPE and current product-specific count were confirmed.
cve_snapshot:
  checked_utc: '2026-12-08T22:04:15Z'
  window_start_utc: '2026-06-08'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
---

# Kickidler 1.0

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Kickidler). The NVD CPE API was inaccessible during this review. A 2024 Kickidler CVE was located outside the six-month window, but no exact 1.0 CPE and current product-specific count were confirmed.

## Application brief

Kickidler is primarily an **employee-monitoring and time-tracking suite**. The [current 1.0 installation guide](https://www.kickidler.com/for-it/docs/installation/) describes three components: a Server that receives and stores data, a Grabber installed on each monitored endpoint, and a Viewer for employee-monitoring features. The [publisher's management-structure guide](https://www.kickidler.com/for-it/docs/the-central-server/the-management-structure-of-the-organization.html) explicitly documents permission for remote control from a Viewer to an employee computer. That endpoint-control capability is why this product is included among remote-management presence hunts; it should not be confused with a conventional patching RMM. KeepActive 2.0 is a distinct generation with different agents and features.

## Endpoint footprint

An [independent incident analysis](https://kraqozorus.com/en/publications/case-study-how-hunters-international-and-friends-target-your-hypervisors) observed `grabber.exe` as the `ngs` Windows service under `C:\Program Files\TeleLinkSoftHelper\bin\`; an older [product analysis](https://xakep.ru/2018/12/12/kickidler/) corroborates that hidden-mode layout and names `grabberAgent.exe` and `grabberSubAgent.exe` child processes. The vendor's [2026 installation guide](https://www.kickidler.com/for-it/docs/installation/) distinguishes standard and hidden Windows log directories, so its current builds can differ. Generated Windows process searches require the observed directory prefix to reduce collisions with unrelated `grabber.exe` programs; this will miss custom or renamed deployments.

The [publisher FAQ](https://www.kickidler.com/for-it/faq/) identifies the macOS agent file `/usr/local/opt/kickidlergrabber/bin/KickidlerGrabberAgent`. The current [system requirements](https://www.kickidler.com/for-it/docs/system-requirements.html) list Mac Grabber and Viewer support. Linux Grabber logs and configuration are documented under `/opt/TeleLinkSoftHelper`, but the current native executable basename was not verified, so those Linux directories are inventory context only and do not produce a Linux process hunt.

## Operating system support

- **Windows:** Grabber, Viewer and Server for listed Windows 10/11 and supported Server releases ([publisher requirements](https://www.kickidler.com/for-it/docs/system-requirements.html), first party).
- **macOS:** Grabber and Viewer on listed macOS versions; no macOS Server ([publisher requirements](https://www.kickidler.com/for-it/docs/system-requirements.html), first party).
- **Linux:** Grabber and Viewer on listed X.Org distributions, plus Server; Wayland and XWayland are excluded for 1.0 ([publisher requirements](https://www.kickidler.com/for-it/docs/system-requirements.html), first party).

## Network telemetry

The [publisher requirements](https://www.kickidler.com/for-it/docs/system-requirements.html) list Grabber/Viewer-to-Server TCP 7906 for a Windows server and TCP 1025 for a Linux server. The destination is the customer's chosen Server, so there is no universal external domain. Correlate the endpoint process and configured Server address with that deployment's approved topology; a port alone is not product attribution.

## Signing certificates

No product-specific current Windows Authenticode signer or macOS Developer ID was independently verified for the 1.0 Grabber. The [vendor contact page](https://www.kickidler.com/contacts.html) identifies the legal seller, but that does not establish the signer of an installed binary. Collect signature details from the exact endpoint package before constructing signer allowlists.

## Company and iconography

The [publisher's contact page](https://www.kickidler.com/contacts.html) names **TELE LINK SOFT (TLS) CY LTD** in Nicosia, Cyprus as the Kickidler vendor. [CB Insights](https://www.cbinsights.com/company/kickidler) dates the Kickidler business to 2013; this is third-party company data and does not independently establish the Cyprus entity's incorporation date. Current vendor pages use the Kickidler wordmark and separate KeepActive 2.0 branding; no logo asset is copied here.

## Analyst notes

Remote control is one of several sensitive capabilities alongside screen and keystroke collection. Require deployment authorization and distinguish an approved internal monitoring program from suspicious installation on an administrator workstation. The [2025 Varonis case study](https://www.varonis.com/blog/seo-poisoning) described adversary use of Kickidler, but it is outside this brief's six-month recent-research window. Hidden or customized Grabber builds can alter filenames and paths; use service and package evidence alongside process hits.

## TPRM intake considerations

Request a purpose and legal-basis assessment for employee monitoring, notice and consent arrangements, works-council or labor review where applicable, privileged access roles, approvals for remote control, restrictions on keylogging and screen capture, session and administrator audit, retention and deletion, data residency, encryption, update signing, subprocessor list, and incident notification. Map Server, Grabber and Viewer data flows and ports. Require evidence that monitoring features are disabled where policy does not permit them, and document how agents and historical recordings are removed at offboarding.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-08 through 2026-12-08 UTC; checked 2026-12-08T22:04:15Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific security or malware research article published in the preceding six months was independently verified. Earlier reporting of misuse is linked in Analyst notes, outside the window.

## Sources and credits

- [Kickidler 1.0 installation guide](https://www.kickidler.com/for-it/docs/installation/) (First party)
- [Kickidler 1.0 OS and network requirements](https://www.kickidler.com/for-it/docs/system-requirements.html) (First party)
- [Remote-control permission documentation](https://www.kickidler.com/for-it/docs/the-central-server/the-management-structure-of-the-organization.html) (First party)
- [Mac Grabber path and Linux directories](https://www.kickidler.com/for-it/faq/) (First party)
- [Publisher legal identity](https://www.kickidler.com/contacts.html) (First party)
- [Kickidler company data](https://www.cbinsights.com/company/kickidler) (Third party)
- [Historical Windows Grabber service analysis](https://xakep.ru/2018/12/12/kickidler/) (Third party)
- [Windows service observed in an incident](https://kraqozorus.com/en/publications/case-study-how-hunters-international-and-friends-target-your-hypervisors) (Third party)
- [LOLRMM Kickidler record](https://lolrmm.io/tools/kickidler/) (Third party)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (Third party)
