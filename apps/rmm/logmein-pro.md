---
title: LogMeIn Pro
slug: logmein-pro
vendor: GoTo
website: https://www.logmein.com/products/pro
summary: Remote access service with an installed host for unattended Windows and macOS computer control.
category: rmm
updated: '2026-12-08'
updated_utc: '2026-12-08T22:18:24Z'
supported_os:
- name: Windows
  scope: LogMeIn Pro host and bundled desktop client; component names may overlap with LogMeIn Central.
  source: https://lmi-documentation-origin.azurewebsites.net/webhelp/EN/Pro/LogMeIn/c_lmi_installing_header.html
  source_party: first-party
- name: macOS
  scope: LogMeIn Pro host and desktop client; the exact current native executable and install path remain unverified.
  source: https://www.logmein.com/download
  source_party: first-party
indicators:
  binaries:
  - value: LogMeIn.exe
    role: Windows remote-access host; component family is shared with Central.
    source: https://lmi-documentation-origin.azurewebsites.net/webhelp/EN/Pro/LogMeIn/c_lmi_firewalls.html
    source_party: first-party
  - value: LogMeInSystray.exe
    role: Windows host desktop and notification component.
    source: https://lmi-documentation-origin.azurewebsites.net/webhelp/EN/Pro/LogMeIn/c_lmi_firewalls.html
    source_party: first-party
  - value: LogMeInToolkit.exe
    role: Windows LogMeIn Control Panel; presence context, not proof of an active session.
    source: https://lmi-documentation-origin.azurewebsites.net/webhelp/EN/Pro/LogMeIn/c_lmi_firewalls.html
    source_party: first-party
    detect: false
  - value: LMIIgnition.exe
    role: Windows technician/client desktop application; does not itself establish a host installation.
    source: https://lmi-documentation-origin.azurewebsites.net/webhelp/EN/Pro/LogMeIn/c_lmi_firewalls.html
    source_party: first-party
    detect: false
  - value: LMIGuardianSvc.exe
    role: Windows support service; component may appear in other LogMeIn products.
    source: https://lmi-documentation-origin.azurewebsites.net/webhelp/EN/Pro/LogMeIn/c_lmi_firewalls.html
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files (x86)\LogMeIn\
    role: Observed Windows host directory for LogMeIn Pro and Central; product edition cannot be distinguished from path alone.
    source: https://www.cybertriage.com/blog/dfir-next-steps-suspicious-logmein-use/
    source_party: third-party
  - value: C:\Program Files (x86)\LogMeIn Ignition\
    role: Observed desktop client directory; context only, as client presence does not establish the host product.
    source: https://www.cybertriage.com/blog/dfir-next-steps-suspicious-logmein-use/
    source_party: third-party
    detect: false
  - value: C:\ProgramData\LogMeIn\
    role: Observed host service log and support-data directory; shared family context.
    source: https://www.cybertriage.com/blog/dfir-next-steps-suspicious-logmein-use/
    source_party: third-party
    detect: false
  domains:
  - value: logmein.com
    role: Account, documentation, and product domain; not a unique Pro host relay indicator.
    source: https://www.logmein.com/products/pro
    source_party: first-party
    detect: false
  certificates: []
recent_research:
- title: 'HP Wolf Security Threat Insights Report: June 2026'
  url: https://threatresearch.ext.hp.com/hp-wolf-security-threat-insights-report-june-2026/
  published_utc: '2026-06-11'
  scope_note: HP reported campaigns installing LogMeIn without users' knowledge; its report does not attribute the observed sample specifically to Pro rather than another LogMeIn product.
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=LogMeIn%20Pro
  scope_note: The NVD CPE API was inaccessible during this review, so an exact Pro CPE and product-specific CVE count were not established. Do not treat this as zero vulnerabilities.
cve_snapshot:
  checked_utc: '2026-12-08T21:58:46Z'
  window_start_utc: '2026-06-08'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
---

# LogMeIn Pro

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=LogMeIn%20Pro). The NVD CPE API was inaccessible during this review, so an exact Pro CPE and product-specific CVE count were not established. Do not treat this as zero vulnerabilities.

## Application brief

[LogMeIn Pro](https://www.logmein.com/products/pro) provides unattended remote control of enrolled computers, plus file access, remote printing, and multi-monitor viewing. A host is installed on each computer to be accessed; an operator can connect from a browser or the desktop client. The commercial Pro plans target a small number of computers. The publisher distinguishes Pro from Central, Resolve, and Rescue; those products have different management and support scopes.

## Endpoint footprint

The [Pro firewall guide](https://lmi-documentation-origin.azurewebsites.net/webhelp/EN/Pro/LogMeIn/c_lmi_firewalls.html) identifies `LogMeIn.exe` as the Windows host, `LogMeInSystray.exe` as its desktop component, `LogMeInToolkit.exe` as the control panel, `LMIIgnition.exe` as the client, and `LMIGuardianSvc.exe` as a supporting service. [Cyber Triage's product family artifact review](https://www.cybertriage.com/blog/dfir-next-steps-suspicious-logmein-use/) observed the host under `C:\Program Files (x86)\LogMeIn\`, a separate Ignition client folder, and host logs under `C:\ProgramData\LogMeIn\`. Those folders and filenames are shared with Central; verify account and installation metadata before assigning an edition. A current macOS host executable and path were not established, so no macOS process detection is generated.

## Operating system support

- **Windows:** Installed Pro host and desktop client ([Pro install guide](https://lmi-documentation-origin.azurewebsites.net/webhelp/EN/Pro/LogMeIn/c_lmi_installing_header.html), first party).
- **macOS:** Installed Pro host and desktop client ([publisher download center](https://www.logmein.com/download), first party); native process and path require local collection.

## Network telemetry

The [publisher firewall guide](https://lmi-documentation-origin.azurewebsites.net/webhelp/EN/Pro/LogMeIn/c_lmi_firewalls.html) requires outbound TCP 443 for LogMeIn program files. GoTo's [Central/Pro security measures](https://www.goto.com/-/media/PDFs/trust-resource-center/Central-Pro-TOMs-Aug2025) describe encrypted host-to-gateway connections and possible direct peer connectivity. Gateway hostnames and tenant configuration can change; `logmein.com` is account or website context, not a unique relay signature. Correlate process-bound traffic with enrolled host records and session logs.

## Signing certificates

A [third-party catalog of a September 2026 LogMeIn installer](https://download.org/windows/logmein) reports Authenticode signer **GoTo Technologies USA, LLC** for `logmein-4-1-16226.exe`. This is installer-sample evidence, not proof that a collected `LogMeIn.exe` host or a Mac component bears the same signature. No certificate fingerprint or Mac Developer ID was verified. Check the signature of the installed host and compare it with the publisher's current distribution.

## Company and iconography

LogMeIn is a product family of GoTo. Its [company history](https://www.logmein.com/about-us) dates the original 3amLabs business to 2003; [SEC filings](https://www.sec.gov/Archives/edgar/data/1420302/000119312512078099/d274763d10k.htm) describe its early legal incorporation and operations in Massachusetts and Budapest, Hungary. The current [Pro product page](https://www.logmein.com/products/pro) uses LogMeIn branding and distinct Pro imagery. These company facts refer to the corporate family, not a separate incorporation of Pro.

## Analyst notes

Presence of `LMIIgnition.exe` shows a client, not an unattended host. Shared host executables cannot distinguish Pro from Central by name alone. Review installer metadata, account enrollment, service installation, local host logs, and approved remote-access inventory; a file hit by itself does not show an active session or misuse.

## TPRM intake considerations

The host grants remote desktop and file access to enrolled machines. Request evidence of MFA and role controls, account and host enrollment approval, session notifications and logs, file transfer controls, data residency, retention, subprocessor scope, update signing, incident notification, and host removal. Confirm whether the proposed deployment is Pro, Central, or another LogMeIn product, and whether optional antivirus is included. Test offboarding by revoking operator access and removing the host.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-08 through 2026-12-08 UTC; checked 2026-12-08T21:58:46Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [HP Wolf Security Threat Insights Report: June 2026](https://threatresearch.ext.hp.com/hp-wolf-security-threat-insights-report-june-2026/) — 2026-06-11. HP describes campaigns that installed LogMeIn remote access without users' knowledge; the report does not identify the precise LogMeIn edition.

## Sources and credits

- [LogMeIn Pro product page](https://www.logmein.com/products/pro) (First party)
- [Publisher download center](https://www.logmein.com/download) (First party)
- [Pro installation guide](https://lmi-documentation-origin.azurewebsites.net/webhelp/EN/Pro/LogMeIn/c_lmi_installing_header.html) (First party)
- [Pro component and firewall guide](https://lmi-documentation-origin.azurewebsites.net/webhelp/EN/Pro/LogMeIn/c_lmi_firewalls.html) (First party)
- [GoTo Central/Pro security measures](https://www.goto.com/-/media/PDFs/trust-resource-center/Central-Pro-TOMs-Aug2025) (First party)
- [Cyber Triage LogMeIn artifact analysis](https://www.cybertriage.com/blog/dfir-next-steps-suspicious-logmein-use/) (Third party)
- [2026 LogMeIn installer signer observation](https://download.org/windows/logmein) (Third party; installer sample only)
- [HP Wolf Security threat report](https://threatresearch.ext.hp.com/hp-wolf-security-threat-insights-report-june-2026/) (Third party)
- [LOLRMM LogMeIn lead](https://lolrmm.io/tools/logmein/) (Third party)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (Third party)
