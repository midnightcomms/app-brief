---
title: Netviewer
slug: netviewer
vendor: Netviewer AG
website: https://www.netviewer.com/
summary: Historical German attended support and remote-administration suite with portable Windows session clients, an installed remote host, and a macOS support client.
category: rmm
updated: '2026-12-10'
updated_utc: '2026-12-10T13:21:39Z'
supported_os:
- name: Windows
  scope: Native one2one consultant and participant programs, support client, and installed Remote/Admin host; the cited builds are historical.
  source: https://apiqual.fr/docComm/Netviewer_one2one_4.1_Short_manual_participant_tcm26-636.pdf#page=1
  source_party: third-party
- name: macOS
  scope: Historical Netviewer Support and Meet clients for Mac OS X 10.4 and 10.5; exact bundle executable and install path were not established.
  source: https://www.setteb.it/conferenze-online-netviewer-ora-anche-su-mac-5360
  source_party: third-party
indicators:
  binaries:
  - value: nvRemoteHost.exe
    role: Installed Netviewer Remote/Admin Windows host, observed in Netviewer remote-administration directories.
    source: https://www.processchecker.com/file/nvRemoteHost.exe.html
    source_party: third-party
  - value: NV_o2o_Participant_EN.exe
    role: Portable one2one participant program named in an independent product manual and customer support instructions.
    source: https://apiqual.fr/docComm/Netviewer_one2one_4.1_Short_manual_participant_tcm26-636.pdf#page=1
    source_party: third-party
  - value: NV_o2o_Consultant_EN.exe
    role: Portable one2one consultant program documented in a customer remote-diagnosis guide.
    source: https://amth.de/components/com_jshopping/files/demo_products/operating_instruction_flatcom.pdf#page=43
    source_party: third-party
  - value: netviewerK.exe
    role: Customer-branded attended remote-support client documented by SAP; its download location is not an installation directory.
    source: https://help.sap.com/doc/3509be71b370475c98631d0e68d6540b/100/en-US/Operations_Guide_SAP_IT_Infrastructure_ManagementE.PDF#page=55
    source_party: third-party
  - value: netviewer_support.exe
    role: Historical Netviewer Support executable in an independently indexed signed-file sample.
    source: https://www.herdprotect.com/netviewer_support.exe-eee5d6539fd293d960ea641e6895aa99999ea35f.aspx
    source_party: third-party
  - value: Netviewer.exe
    role: Historical signed sample filename, too generic to use alone for product presence.
    source: https://www.herdprotect.com/netviewer.exe-5f1b0ca14fc0400fb43fb83cbeaa718d7fa29d8d.aspx
    source_party: third-party
    detect: false
  paths:
  - value: C:\Program Files\Netviewer\remote\
    role: Observed Windows Netviewer Admin/Remote host directory containing nvRemoteHost.exe.
    source: https://www.processchecker.com/file/nvRemoteHost.exe.html
    source_party: third-party
  - value: C:\Program Files\Netviewer\RemoteAdmin\
    role: Observed Netviewer RemoteAdmin host directory containing nvRemoteHost.exe.
    source: https://www.processchecker.com/file/nvRemoteHost.exe.html
    source_party: third-party
  - value: C:\Program Files (x86)\Netviewer\RemoteAdmin\
    role: Observed 32-bit Netviewer RemoteAdmin host directory containing nvRemoteHost.exe.
    source: https://www.processchecker.com/file/nvRemoteHost.exe.html
    source_party: third-party
  - value: C:\Program Files\Netviewer\Admin\
    role: Observed Netviewer Admin 3.2/3.3 host directory containing nvRemoteHost.exe.
    source: https://www.processchecker.com/file/nvRemoteHost.exe.html
    source_party: third-party
  - value: C:\Programme\Netviewer\Remote\
    role: Localized historical Windows program directory; not a modern default path.
    source: https://www.processchecker.com/file/nvRemoteHost.exe.html
    source_party: third-party
    detect: false
  domains:
  - value: netviewer.com
    role: Historical vendor and one2one session-entry domain; a web visit alone does not establish installation.
    source: https://apiqual.fr/docComm/Netviewer_one2one_4.1_Short_manual_participant_tcm26-636.pdf#page=1
    source_party: third-party
    detect: false
  - value: nvkms01.netviewer.sap.com
    role: SAP-hosted Netviewer one2meet key-management endpoint for one historical deployment, not a generic Netviewer host indicator.
    source: https://ausape.org/documentos/Archivo/1-Presentaciones/Noticias/2015SAPStatement_onNetviewer_one2meet_Migration.pdf#page=3
    source_party: third-party
    detect: false
  - value: nvvm01.netviewer.sap.com
    role: SAP-hosted Netviewer one2meet session endpoint for one historical deployment, not a generic Netviewer host indicator.
    source: https://ausape.org/documentos/Archivo/1-Presentaciones/Noticias/2015SAPStatement_onNetviewer_one2meet_Migration.pdf#page=3
    source_party: third-party
    detect: false
  certificates: []
platform_indicators:
  macOS:
    processes: []
    paths: []
recent_research: []
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Netviewer
  scope_note: No exact NVD CPE for the historical Netviewer remote-support suite was returned; SAP NetWeaver and unrelated NetViewer products are separate.
cve_snapshot:
  checked_utc: '2026-12-10T13:21:39Z'
  window_start_utc: '2026-06-10'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
---

# Netviewer

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Netviewer). No exact NVD CPE for the historical Netviewer remote-support suite was returned; SAP NetWeaver and unrelated NetViewer products are separate.

## Application brief

Netviewer was a German desktop-sharing suite that combined attended remote support, online meetings, and remote administration. In **one2one**, a consultant starts a session and gives a participant a session number; the participant can grant screen sharing, remote input, and file transfer. The [one2one participant guide](https://apiqual.fr/docComm/Netviewer_one2one_4.1_Short_manual_participant_tcm26-636.pdf#page=1) documents the portable Windows participant executable and consent controls. The [Netviewer Remote/Admin file inventory](https://www.processchecker.com/file/nvRemoteHost.exe.html) is a different, installed host variant. Netviewer was [acquired by Citrix in 2011](https://www.sec.gov/Archives/edgar/data/877890/000119312511213995/d10q.htm); GoToMeeting and GoToAssist are separate successor brands and should not be attributed from Netviewer names alone.

## Endpoint footprint

Independent Windows guides identify `NV_o2o_Participant_EN.exe` and `NV_o2o_Consultant_EN.exe` as the respective attended session programs. A [SAP operations guide](https://help.sap.com/doc/3509be71b370475c98631d0e68d6540b/100/en-US/Operations_Guide_SAP_IT_Infrastructure_ManagementE.PDF#page=55) specifies `netviewerK.exe` for its attended support workflow; it was downloaded and run on demand, so a fixed program directory is not expected for that client. An independent [signed-file catalog](https://www.herdprotect.com/netviewer_support.exe-eee5d6539fd293d960ea641e6895aa99999ea35f.aspx) records `netviewer_support.exe`. These filenames are variant-specific and should be evaluated with command line, parent process, download origin, session timing, and file hash.

For the installed Remote/Admin variant, [process observations](https://www.processchecker.com/file/nvRemoteHost.exe.html) place `nvRemoteHost.exe` in `C:\Program Files\Netviewer\remote\`, `C:\Program Files\Netviewer\RemoteAdmin\`, `C:\Program Files (x86)\Netviewer\RemoteAdmin\`, and `C:\Program Files\Netviewer\Admin\`. A localized `C:\Programme\Netviewer\Remote\` variant is retained as historical context. An independent [service log](https://www.trojaner-board.de/91080-pc-alureon-h-befallen.html) names `nvRemote_Service` with `nvRemoteHost.exe`, but that log's malware-triage context does not classify Netviewer itself as malware. `Netviewer.exe` is a real historical sample name but too ambiguous for standalone detection.


Historical **Mac OS X** Netviewer clients are documented, but their exact bundle executable and path were not established. The Windows image names above must not be applied to those Mac builds.

## Operating system support

- **Windows:** Historical native one2one, Support, and Remote/Admin builds ([one2one guide](https://apiqual.fr/docComm/Netviewer_one2one_4.1_Short_manual_participant_tcm26-636.pdf#page=1); third party).
- **macOS:** Historical Netviewer Support and Meet clients for Mac OS X 10.4/10.5 ([contemporaneous release coverage](https://www.setteb.it/conferenze-online-netviewer-ora-anche-su-mac-5360); third party). The exact app-bundle process and path remain unverified, so no Mac detection is issued.

The historical macOS participant client is documented as a supported variant, but its process and installed bundle path were not verified from product-scoped endpoint evidence. Mac presence detections remain disabled until a sample or reliable installation record is reviewed.

## Network telemetry

The historical `netviewer.com` site supplied one2one participants. The [SAP migration note](https://ausape.org/documentos/Archivo/1-Presentaciones/Noticias/2015SAPStatement_onNetviewer_one2meet_Migration.pdf#page=3) lists `nvkms01.netviewer.sap.com` and `nvvm01.netviewer.sap.com` for SAP's one2meet deployment and TCP 80, 443, or 2377 for a later SAProuter-based client. Those are deployment-specific, now-retired destinations, not reliable Netviewer-family presence indicators. SAP stated its one2meet support ended in 2016; do not assume historical endpoints remain active. Use observed connections only after matching the Netviewer process, installed path, and deployment owner.

## Signing certificates

A [Netviewer 5.1.1 sample record](https://www.herdprotect.com/netviewer.exe-5f1b0ca14fc0400fb43fb83cbeaa718d7fa29d8d.aspx) reports a verified **Netviewer AG** Authenticode subject and VeriSign chain, with a certificate validity period ending in 2014. The [one2one manual](https://manualzz.com/doc/7072594/netviewer-4.0-0.0.919-one2one-user-manual) instructs users to verify the Netviewer digital signature. These claims are historical and sample-specific; the current certificate and the signer of each detected binary must be checked directly.

## Company and iconography

Netviewer AG was [founded in 2001 in Karlsruhe, Germany](https://www.pressebox.de/pressemitteilung/netviewer-gmbh/citrix-schliet-die-netviewer-bernahme-ab/boxid/405215), according to a Citrix acquisition announcement. Citrix completed its acquisition in February 2011. The one2one interface used a red Netviewer control clip and logo, visible in the [participant guide](https://apiqual.fr/docComm/Netviewer_one2one_4.1_Short_manual_participant_tcm26-636.pdf#page=2). The SAP-branded one2meet client also displayed “powered by netviewer”; that branding identifies an integration, not a new publisher. No reusable standalone icon asset was verified.

## Analyst notes

For `nvRemoteHost.exe`, confirm the Netviewer program directory and `nvRemote_Service` registration, then inspect session times, remote operator identity, file transfers, and whether the software is still required. For portable one2one and Support clients, distinguish the consultant and participant roles and record how the file arrived. Treat the signer as an attribution aid, not an allow decision: historical signatures may be expired, and a signed client can still be used in an unauthorized session. Do not merge Netviewer with NetViewer-branded DVR applications or SAP NetWeaver.

## TPRM intake considerations

Netviewer products in this brief are historical. A vendor intake or exception review should establish whether any deployment is still supported and who operates the relay, identities, and logging. A current production request should provide a supported successor product and contract rather than relying on a discontinued Netviewer client. Scope the ability to give remote input, move files, run unattended hosts, and retain meeting or support records.

**Intake evidence requests**

- Identify the exact Netviewer variant, version, installer source, hashes, code-signing chain, and present support owner.
- Document participant consent, consultant MFA, remote-control elevation, file-transfer controls, and session/audit retention.
- Map service registration, outbound destinations, relay geography, data handling, and end-of-life removal plan.
- Confirm that any Citrix or GoTo replacement is tracked as its own product with separate binaries and domains.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T13:21:39Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No article from the preceding six months was independently verified as discussing misuse of this exact historical Netviewer remote-support suite. Search results for SAP NetWeaver and unrelated NetViewer DVR products were excluded from this assessment.

## Sources and credits

- [Netviewer one2one participant guide](https://apiqual.fr/docComm/Netviewer_one2one_4.1_Short_manual_participant_tcm26-636.pdf#page=1) (Third party)
- [SAP Netviewer support-client operations guide](https://help.sap.com/doc/3509be71b370475c98631d0e68d6540b/100/en-US/Operations_Guide_SAP_IT_Infrastructure_ManagementE.PDF#page=55) (Third party)
- [Observed Netviewer Remote/Admin host paths](https://www.processchecker.com/file/nvRemoteHost.exe.html) (Third party)
- [Citrix acquisition announcement](https://www.pressebox.de/pressemitteilung/netviewer-gmbh/citrix-schliet-die-netviewer-bernahme-ab/boxid/405215) (First party)
- [LOLRMM exact Netviewer research lead](https://lolrmm.io/tools/netviewer/) (Third party)
