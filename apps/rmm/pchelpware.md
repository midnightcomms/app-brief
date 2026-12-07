---
title: PcHelpWare (UltraVNC)
slug: pchelpware
summary: Legacy Windows remote-support viewer and customer-run server with optional repeater; V2 also offered an
  installable service.
vendor: uvnc bvba / UltraVNC project
website: https://uvnc.com/pchelpware/
category: rmm
updated: '2026-12-07'
updated_utc: '2026-12-07T13:51:37Z'
supported_os:
- name: Windows
  scope: Classic 1.0 viewer and support server are documented for legacy Windows; a 2017 update references Windows
    10 Creators. V2 had a Windows MSI service package. Current Windows 11 support is not established.
  source: https://uvnc.com/pchelpware/
  source_party: first-party
indicators:
  binaries:
  - value: PcHelpware_viewer.exe
    role: Classic Windows viewer and server-package builder; vendor-named, not an endpoint host by itself.
    source: https://uvnc.com/docs/pchelpware/61-pchelpware-introduction.html
    source_party: first-party
    detect: false
  - value: pchelpwareV2.exe
    role: Windows V2 server executable installed by the service MSI; exact observed service path below.
    source: https://sc.uvnc.com/products/pchelpwarev2.html
    source_party: first-party
  - value: PCHelpWareV2Viewer.exe
    role: V2 viewer executable from vendor product documentation; operator-side only.
    source: https://sc.uvnc.com/products/pchelpwarev2.html
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files (x86)\uvnc bvba\PCHelpWareV2Server\pchelpwareV2.exe
    role: Historical observed V2 server service image; matches vendor MSI package identity.
    source: https://www.geekstogo.com/forum/topic/370258-edge-not-working-other-browsers-do/
    source_party: third-party
  - value: C:\Program Files (x86)\uvnc bvba\PCHelpWareV2Server\
    role: Historical service installer directory reported on the vendor support forum.
    source: https://forum.uvnc.com/viewtopic.php?t=30969
    source_party: third-party
    detect: false
  domains:
  - value: uvnc.com
    role: Publisher and optional public relay host; customer-run repeaters and direct peers vary. This is not a
      universal session destination.
    source: https://uvnc.com/pchelpware/
    source_party: first-party
    detect: false
  certificates: []
recent_research: []
windows_process_path_guard: true
---

# PcHelpWare (UltraVNC)

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=PCHelpWareV2). No exact current PCHelpWareV2 CPE mapping could be confirmed because the NVD API was unavailable during review. Two V2 1.0.0.5 CVEs were published in March 2026, outside this six-month window; they are not zero-day or current-release claims.

## Application brief

PcHelpWare is an older UltraVNC remote-support system. The classic release ships in a ZIP with an operator viewer, a support server generated for a specific viewer profile, and an optional repeater. The user on the remote PC runs the generated server, which initiates a connection to the viewer or repeater. The separate V2 package adds a Windows MSI server service for unattended remote access. The V2 service identity is the only reviewed resident endpoint path here; classic generated server filenames and locations are operator-selected. This card covers both editions as one product family while keeping their artifacts distinct.

## Operating system support

The vendor classic requirements name Windows 95 through Vista, and a 2017 release note describes a Windows 10 Creators update. V2 downloads are Windows MSI packages. This is legacy evidence, not a claim of support for current Windows 11, macOS or Linux endpoints. EchoVNC and the newer UltraVNC server are related but different packages and are excluded from these process indicators.

## Endpoint footprint

Vendor material names PcHelpware_viewer.exe for the operator-side classic package. A classic remote server is generated under My Servers/<profile> within the extracted ZIP and can be renamed or copied, so its process name is not stable. A third-party Windows service log records V2 at C:\Program Files (x86)\uvnc bvba\PCHelpWareV2Server\pchelpwareV2.exe; a vendor support-forum installation report corroborates the V2Server directory. Match executable product/version metadata and service configuration before attributing the observed historical path to a current host.

## Network telemetry

Classic PcHelpWare can use a direct server-to-viewer link or an optional repeater. The vendor documents default server outgoing TCP 5500 and viewer TCP 5901, while the repeater hostname/port can be changed by the operator. uvnc.com is an example/public relay and publisher site, not a product-unique destination; it is excluded from DNS detections. Correlate a V2 service or classic server launch with its configured peer, session authorization and transfer activity.

## Signing certificates

The observed historical V2 process has uvnc bvba company metadata, but the reviewed sources do not establish a verifiable Authenticode leaf certificate or stable signer across classic generated servers and V2 MSI packages. Do not treat a publisher string as signature proof. Check the installed file signature, installer origin, hash and version locally.

## Company and iconography

The UltraVNC project says it began in 2002. The publisher privacy policy names uvnc bvba in Belgium; a Belgian company directory dates the legal entity to 2007. These are distinct founding scopes. PcHelpWare pages use the UltraVNC wordmark and older screen/viewer iconography; generated classic server branding can be customized by an operator, so an icon alone cannot prove publisher origin.

## Analyst notes

A V2 service in the historical uvnc bvba path is a stronger product lead than a filename-only hit. The classic viewer may be present on an administrator workstation without an exposed host. Review whether V2 is still supported, whether a service accepts unattended access, peer/repeater address, group and password settings, session approvals and file transfers. The 2019-numbered PCHelpWareV2 denial-of-service CVEs were published in March 2026 and concern V2 1.0.0.5, outside this card’s six-month table window.

## TPRM intake considerations

Request the exact classic/V2 edition, installer provenance, current support status, code-signing evidence, authentication and group-secret handling, remote-user consent, encryption design, relay ownership and location, session logs, data/file-transfer restrictions, patch response, and uninstall/offboarding procedure. For a legacy package, require a migration or compensating-control plan before approving unattended service use.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No PcHelpWare-specific threat-intelligence or malware article published in the past six months was verified. The historical V2 denial-of-service records [CVE-2019-25563](https://nvd.nist.gov/vuln/detail/CVE-2019-25563) and [CVE-2019-25564](https://nvd.nist.gov/vuln/detail/CVE-2019-25564) were published in March 2026, outside the six-month window despite their 2019 identifiers.

## Sources and credits

LOLRMM is the lead catalog source for this profile. Endpoint, publisher and security claims are scoped to the linked evidence below.

- [LOLRMM PcHelpWare record](https://lolrmm.io/tools/pchelpware/) (Third Party)
- [Vendor classic PcHelpWare capabilities, OS and ports](https://uvnc.com/pchelpware/) (First Party)
- [Vendor classic package layout and viewer](https://uvnc.com/docs/pchelpware/61-pchelpware-introduction.html) (First Party)
- [Vendor 2017 Windows 10 classic update](https://uvnc.com/downloads/pchelpware/84-pchelpware.html) (First Party)
- [Vendor V2 service MSI and executable names](https://sc.uvnc.com/products/pchelpwarev2.html) (First Party)
- [Vendor forum V2Server install directory](https://forum.uvnc.com/viewtopic.php?t=30969) (Third Party; user-reported)
- [Observed V2 Windows service path](https://www.geekstogo.com/forum/topic/370258-edge-not-working-other-browsers-do/) (Third Party)
- [UltraVNC project founding history](https://uvnc.com/component/content/article/65-about-us.html) (First Party)
- [uvnc bvba country and legal identity](https://uvnc.com/docs/documentation/147-ultravnc-privacy-policy.html) (First Party)
- [Belgian corporate registry summary](https://checked.be/nl/c/uvnc-0886648690) (Third Party)
- [Historical PCHelpWareV2 CVE record](https://nvd.nist.gov/vuln/detail/CVE-2019-25564) (Third Party)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (Third Party)
