---
title: ShowMyPC
slug: showmypc
vendor: ShowMyPC INC
website: https://showmypc.com/
summary: Cross-platform screen sharing and support client, with Windows unattended service options.
category: rmm
updated: '2026-12-07'
updated_utc: '2026-12-07T17:07:28Z'
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ShowMyPC
  scope_note: An exact product CPE mapping was not established during this review. The NVD API was inaccessible
    from this environment; this is not a claim that no product CVEs exist.
cve_snapshot:
  cves: []
  checked_utc: '2026-12-07T17:07:28Z'
  window_start_utc: '2026-06-07'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
supported_os:
- name: Windows
  scope: Screen-sharing client plus optional unattended service.
  source: https://showmypc.com/faq/compatibility.html
  source_party: first-party
- name: macOS
  scope: ShowMyMac remote-support app.
  source: https://showmypc.com/faq/mac-screen-sharing.html
  source_party: first-party
- name: Linux
  scope: Java-based screen-sharing applet/session.
  source: https://ise.showmypc.com/faq/linux-screen-sharing.html
  source_party: first-party
recent_research: []
indicators:
  binaries:
  - value: showmypc.exe
    role: Windows screen-sharing executable reported by LOLRMM.
    source: https://lolrmm.io/tools/showmypc/
    source_party: third-party
  - value: smpcsetup.exe
    role: Installer image reported by LOLRMM; not proof of active client.
    source: https://lolrmm.io/tools/showmypc/
    source_party: third-party
    detect: false
  paths: []
  domains:
  - value: showmypc.com
    role: Publisher site and download host; not proven to be session relay.
    source: https://showmypc.com/
    source_party: first-party
    detect: false
  certificates: []
---

# ShowMyPC

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ShowMyPC). An exact product CPE mapping was not established during this review. The NVD API was inaccessible from this environment; this is not a claim that no product CVEs exist.

## Application brief

ShowMyPC provides attended screen sharing and remote support. The vendor also documents an unattended Windows access service. Linux uses a Java applet/JAR workflow, while Mac support uses a separate ShowMyMac application. These platform paths should be assessed separately because a generic Java process or browser download is not sufficient to prove host access.

## Endpoint footprint

LOLRMM identifies Windows `showmypc.exe`; `smpcsetup.exe` is an installer lead only. The vendor Linux guide names `smpcapplet3618.jar` and a Java class entry point, but `java` is too generic for a safe process-only detection and the JAR name is versioned; no Linux detection is generated. The Mac guide names ShowMyMac as an application, but this review did not verify its current executable basename or bundle path, so Mac endpoint detection is also withheld. No fixed Windows install folder was established.

## Operating system support

- **Windows:** Screen-sharing client plus optional unattended service. ([source](https://showmypc.com/faq/compatibility.html), first party).
- **macOS:** ShowMyMac remote-support app. ([source](https://showmypc.com/faq/mac-screen-sharing.html), first party).
- **Linux:** Java-based screen-sharing applet/session. ([source](https://ise.showmypc.com/faq/linux-screen-sharing.html), first party).

## Network telemetry

Sessions use ShowMyPC infrastructure or an edition-specific service, but the publisher domain can also represent downloads, support or marketing. No global relay-only hostname was verified for the reviewed versions. Correlate process/JAR launch with outbound session traffic, session ID and user confirmation.

## Signing certificates

LOLRMM reports `ShowMyPC INC` as signer on sampled Windows files. No current certificate fingerprint, expiry or Mac code-signing identity was verified. Confirm signatures on the actual downloaded edition.

## Company and iconography

The vendor says the ShowMyPC product began in 2007 and that its corporate establishment followed in 2018. Its contact page lists a San Jose, California address; this supports US operations, while the exact contracting entity should still be confirmed. The Mac client is branded ShowMyMac.

## Analyst notes

Differentiate an attended viewer/host session from an installed unattended service. For Linux, inspect the JAR hash and command line rather than elevating generic `java` to a detection. For Mac, use MDM app inventory pending exact executable verification.

## TPRM intake considerations

Document whether unattended access is enabled, how technicians authenticate, how users approve sessions, where screen content relays, how file transfer and clipboard are controlled, log retention, recording, MFA, installer signing and patch cadence. Ask whether Mac and Linux have the same control and audit features as Windows.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T17:07:28Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific threat-intelligence or security-research article published in the past six months was verified in this review. This does not establish absence of abuse.

## Sources and credits

- [Product or indicator evidence](https://case.showmypc.com/faq/about-showmypc.html) (first party)
- [Product or indicator evidence](https://ise.showmypc.com/faq/linux-screen-sharing.html) (first party)
- [Product or indicator evidence](https://lolrmm.io/tools/showmypc/) (third party)
- [Product or indicator evidence](https://showmypc.com/) (first party)
- [Product or indicator evidence](https://showmypc.com/faq/compatibility.html) (first party)
- [Product or indicator evidence](https://showmypc.com/faq/mac-screen-sharing.html) (first party)
- [Product or indicator evidence](https://showmypc.com/feedback.html) (first party)
- [Product or indicator evidence](https://showmypc.com/reboot-remote-pc.html) (first party)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (Third party)
