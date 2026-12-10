---
title: Mikogo
slug: mikogo
vendor: Snapview GmbH
website: https://www.mikogo.com/
summary: Desktop sharing and attended remote-support client with Windows host and service components, a macOS package, and a discontinued Linux client.
category: rmm
updated: '2026-12-10'
updated_utc: '2026-12-10T13:12:21Z'
supported_os:
- name: Windows
  scope: Native desktop-sharing host, participant viewer, and version-specific helper service; 5.6 installed-file evidence is included.
  source: https://www.advanceduninstaller.com/Mikogo-c03e234eca428e5f40108faed2c3c7f6-application.htm
  source_party: third-party
- name: macOS
  scope: Native Mac application existed; the exact current bundle executable and install path were not established.
  source: https://www.oit.va.gov/Services/TRM/ToolPage.aspx?tab=2&tid=13604
  source_party: third-party
- name: Linux
  scope: Historical native Linux 4.5 client; support was discontinued, and a current native release was not established.
  source: https://askubuntu.com/questions/1265436/what-is-a-good-alternative-to-a-discontinued-version-of-mikogo
  source_party: third-party
indicators:
  binaries:
  - value: Mikogo-host.exe
    role: Windows presenter/host process in observed Mikogo 5.x installations.
    source: https://www.advanceduninstaller.com/Mikogo-c03e234eca428e5f40108faed2c3c7f6-application.htm
    source_party: third-party
  - value: Mikogo-Service.exe
    role: Windows privileged helper service in an independently observed Mikogo 5.x installation.
    source: https://forums.malwarebytes.com/topic/226741-virus-using-my-services-and-svchost-process/
    source_party: third-party
  - value: mikogo-viewer.exe
    role: Windows attended participant viewer placed in the per-user Local AppData viewer folder.
    source: https://www.goodells.net/tutorials/remote-assistance/mikogo.shtml
    source_party: third-party
  - value: mikogo-starter.exe
    role: Windows download/bootstrapper filename; not proof of a persistent installation.
    source: https://download.org/windows/mikogo
    source_party: third-party
    detect: false
  - value: M4-Service.exe
    role: Older Mikogo 4 service component; distinct version scope from Mikogo-Service.exe.
    source: https://www.shouldiremoveit.com/Mikogo-4-17188-program.aspx
    source_party: third-party
    detect: false
  - value: Mikogo.exe
    role: Historical Mikogo 4 package executable; current build presence not established.
    source: https://www.shouldiremoveit.com/mikogo-5606-program.aspx
    source_party: third-party
    detect: false
  paths:
  - value: C:\Users\*\AppData\Roaming\Mikogo\
    role: Observed per-user Mikogo 5.x host and service directory.
    source: https://www.advanceduninstaller.com/Mikogo-c03e234eca428e5f40108faed2c3c7f6-application.htm
    source_party: third-party
  - value: C:\Users\*\AppData\Local\Mikogo\Viewer\
    role: Observed attended participant viewer directory; host installation is separate.
    source: https://www.goodells.net/tutorials/remote-assistance/mikogo.shtml
    source_party: third-party
  - value: C:\Users\*\AppData\Roaming\Mikogo 4\
    role: Historical Mikogo 4 per-user directory; preserve only as older-version context.
    source: https://www.shouldiremoveit.com/Mikogo-4-17188-program.aspx
    source_party: third-party
    detect: false
  domains:
  - value: mikogo.com
    role: Product and account domain; a browser visit alone does not establish installed host activity.
    source: https://www.oit.va.gov/Services/TRM/ToolPage.aspx?tab=2&tid=13604
    source_party: third-party
    detect: false
  - value: go.mikogo.com
    role: Participant session-entry website used by a support provider; not an exclusive host-agent relay.
    source: https://www.ablaketech.com/remote-assistance
    source_party: third-party
    detect: false
  certificates: []
platform_indicators:
  macOS:
    processes: []
    paths: []
  Linux:
    processes:
    - value: mikogo
      role: Historical Linux 4.5 native client binary; support is discontinued and this basename is generic.
      source: https://askubuntu.com/questions/1265436/what-is-a-good-alternative-to-a-discontinued-version-of-mikogo
      source_party: third-party
      detect: false
    - value: sessionplayer
      role: Historical Linux 4.5 recorded-session player, not a live remote-control host.
      source: https://askubuntu.com/questions/1265436/what-is-a-good-alternative-to-a-discontinued-version-of-mikogo
      source_party: third-party
      detect: false
    paths:
    - value: /usr/local/bin/mikogo
      role: Manual Linux 4.5 binary placement in an independently tested installation recipe, not a universal vendor installer path.
      source: https://askubuntu.com/questions/1265436/what-is-a-good-alternative-to-a-discontinued-version-of-mikogo
      source_party: third-party
      detect: false
    - value: /usr/local/bin/sessionplayer
      role: Manual placement of the historical recorded-session player.
      source: https://askubuntu.com/questions/1265436/what-is-a-good-alternative-to-a-discontinued-version-of-mikogo
      source_party: third-party
      detect: false
recent_research: []
cpe:
  status: matched
  identifiers:
  - cpe:2.3:a:mikogo:mikogo:*:*:*:*:*:*:*:*
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Mikogo
  scope_note: NVD maps Mikogo desktop application versions, including Windows 5.10.2; the family does not identify an installed OS or variant by itself.
cve_snapshot:
  checked_utc: '2026-12-10T13:12:21Z'
  window_start_utc: '2026-06-10'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
---

# Mikogo

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:mikogo:mikogo:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Mikogo). NVD maps Mikogo desktop application versions, including Windows 5.10.2; the family does not identify an installed OS or variant by itself.

## Application brief

Mikogo is a screen-sharing client used for attended meetings and technical support. A host presents the desktop, gives the participant a session ID, and may grant remote input or transfer files during the session. The [US Department of Veterans Affairs product review](https://www.oit.va.gov/Services/TRM/ToolPage.aspx?tab=2&tid=13604) identifies Windows and Mac client coverage and the remote-support function. A [technician walkthrough](https://www.goodells.net/tutorials/remote-assistance/mikogo.shtml) distinguishes the host program from the smaller participant viewer. Presence of either requires business context: an approved helpdesk session and an unsolicited third-party control session can produce similar endpoint artifacts.

## Endpoint footprint

An independently recorded [Mikogo 5.6 Windows package](https://www.advanceduninstaller.com/Mikogo-c03e234eca428e5f40108faed2c3c7f6-application.htm) installs `Mikogo-host.exe` in the user's `AppData\Roaming\Mikogo` directory. A separate [host diagnostic log](https://forums.malwarebytes.com/topic/226741-virus-using-my-services-and-svchost-process/) shows `Mikogo-Service.exe` running from that directory as a service. A [participant-viewer walkthrough](https://www.goodells.net/tutorials/remote-assistance/mikogo.shtml) places `mikogo-viewer.exe` under `AppData\Local\Mikogo\Viewer`. These are distinct host, helper, and participant roles. An older [Mikogo 4 installed-file list](https://www.shouldiremoveit.com/Mikogo-4-17188-program.aspx) includes `M4-Service.exe` and a `Mikogo 4` directory; those names are retained as historical context rather than merged into current host detections.

A native macOS package is [documented by the VA](https://www.oit.va.gov/Services/TRM/ToolPage.aspx?tab=2&tid=13604), but its executable and installed bundle path were not verified, so no Mac detection is issued. A Linux 4.5 native client historically existed; an [independently tested installation note](https://askubuntu.com/questions/1265436/what-is-a-good-alternative-to-a-discontinued-version-of-mikogo) names `mikogo`, `sessionplayer`, and manual placement in `/usr/local/bin/`. The Linux client was discontinued; those generic names are inventory context only.

## Operating system support

- **Windows:** Native host, viewer, and version-specific service ([Windows 5.6 package](https://www.advanceduninstaller.com/Mikogo-c03e234eca428e5f40108faed2c3c7f6-application.htm); third party).
- **macOS:** Native client, with package-specific executable still unverified ([VA product review](https://www.oit.va.gov/Services/TRM/ToolPage.aspx?tab=2&tid=13604); third party).
- **Linux:** Historical native 4.5 client, later discontinued ([independent installation review](https://askubuntu.com/questions/1265436/what-is-a-good-alternative-to-a-discontinued-version-of-mikogo); third party).

## Network telemetry

Mikogo uses session-mediated remote connectivity. `go.mikogo.com` has been used as a [participant entry point](https://www.ablaketech.com/remote-assistance), and `mikogo.com` is a product/account domain. Neither is a verified exclusive endpoint relay hostname. Source lists also mention `mikogo4.com` and `real-time-collaboration.com`, but this review did not tie them to a particular installed build. DNS alone should not identify a host; combine process image, path, session time, user, and destination before judging use.

## Signing certificates

A [third-party signed-file inventory](https://www.shouldiblockit.com/m4-service.exe-45667.aspx) records **BeamYourScreen GmbH** as Authenticode subject for historical Mikogo 4 `M4-Service.exe`, issued by VeriSign. An [archived installer catalog](https://download.org/windows/mikogo) separately reports **Mikogo GmbH** for older installer samples and **Snapview GmbH** for one later starter sample. These are sample-scoped signer leads, not a verified certificate chain for the installed Mikogo 5.x host, service, or viewer. Validate the actual file hash and signature before using a signer as an allow rule.

## Company and iconography

Mikogo was introduced by Germany's BeamYourScreen GmbH; the company became Snapview GmbH in 2016. A [corporate acquisition release](https://www.ypog.law/hubfs/YPOG%20Press%20Release%20BSI%2029.%20Nov%202021.pdf#page=1) says Snapview was founded in **2004** in Mannheim, Germany, and later operated from Munich. The Mikogo product itself dates to 2007, which is a separate product launch date, not the publisher founding year. Historical installed-file inventories show the Mikogo name and desktop-sharing icon; a specific licensed icon asset was not verified for reproduction.

## Analyst notes

Inspect whether the host, service, or viewer is present. A viewer may only indicate attendance in someone else's session, while a host can expose the local desktop and accept remote input. Match the process to its per-user path, signer and hash; inspect service creation, auto-start entries, session timing, destination, technician account, and authorization ticket. A portable starter download can exist without an installed host. Older `M4-Service.exe` findings require Mikogo 4 context.

## TPRM intake considerations

Mikogo can show sensitive screens and allow remote input or file transfer, so an intake should establish who may start sessions, who can consent, how sessions are logged, whether technicians use MFA, and which jurisdictions process session traffic. Require a supported release and update channel, vendor legal entity, data-processing terms, encryption documentation, retention/deletion rules, and offboarding of any unattended or saved credentials. The discontinued Linux client and older Windows service builds should be assessed for residual installations and unquoted-service-path exposure.

**Intake evidence requests**

- Identify host and viewer package versions for each OS, direct download provenance, and validated code-signing chain.
- Provide MFA, access roles, session-consent, remote-control, file-transfer, recording, and audit-export policies.
- Document service endpoints, encryption, hosting region, subcontractors, retention, and incident notification.
- Show update support and retirement dates for older Windows and Linux clients, plus removal instructions.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-10 through 2026-12-10 UTC and associated with the mapped CPE family; checked 2026-12-10T13:12:21Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

No Mikogo-specific malware or security-research report published in the preceding six months was independently verified. A historical Mikogo service-path CVE published before this window is outside the six-month table.

## Sources and credits

- [US VA Mikogo product review](https://www.oit.va.gov/Services/TRM/ToolPage.aspx?tab=2&tid=13604) (Third party)
- [Mikogo 5.6 installed-file inventory](https://www.advanceduninstaller.com/Mikogo-c03e234eca428e5f40108faed2c3c7f6-application.htm) (Third party)
- [Independent host and viewer walkthrough](https://www.goodells.net/tutorials/remote-assistance/mikogo.shtml) (Third party)
- [Snapview corporate history](https://www.ypog.law/hubfs/YPOG%20Press%20Release%20BSI%2029.%20Nov%202021.pdf#page=1) (Third party)
- [LOLRMM Mikogo source lead](https://lolrmm.io/tools/mikogo/) (Third party)
