---
title: Rocket Remote Desktop
slug: rocket-remote-desktop
vendor: Rocket Software, Inc.
website: https://www.rocketsoftware.com/en-us/products/remote-desktop
summary: Windows remote-connection manager that stores connections and can share a credential database.
category: rmm
updated: '2026-12-07'
updated_utc: '2026-12-07T17:02:37Z'
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Rocket%20Remote%20Desktop
  scope_note: An exact product CPE mapping was not established during this review. The NVD API was inaccessible
    from this environment; this is not a claim that no product CVEs exist.
cve_snapshot:
  cves:
  - id: CVE-2026-78835
    published_utc: '2026-10-09'
    summary: Insufficiently protected saved credentials in Rocket Remote Desktop 18.0.8583.1; shared database access
      can expose other users’ stored credentials.
    score: 9.8
    score_version: '3.1'
    severity: CRITICAL
    evidence_url: https://www.redteam-pentesting.de/en/advisories/rt-sa-2026-001/
  checked_utc: '2026-12-07T17:02:37Z'
  window_start_utc: '2026-06-07'
  cve_basis: product-mention
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
supported_os:
- name: Windows
  scope: RDConsole Windows management client.
  source: https://remotedesktop.rocketsoftware.com/showthread.php?tid=13632
  source_party: first-party
recent_research:
- title: Insecure Storage and Weak Encryption of Credentials in Rocket Remote Desktop
  url: https://www.redteam-pentesting.de/en/advisories/rt-sa-2026-001/
  published_utc: '2026-09-21'
  scope_note: Researcher advisory for shared database credential exposure in build 18.0.8583.1.
indicators:
  binaries:
  - value: RDConsole.exe
    role: Rocket Remote Desktop Windows console image in a 2026 installation example.
    source: https://forum.visionapp.com/showthread.php?tid=13795
    source_party: third-party
  - value: RocketRemoteDesktop_Setup.exe
    role: Product installer name from LOLRMM; download artifact, not proof of use.
    source: https://lolrmm.io/tools/rocket-remote-desktop/
    source_party: third-party
    detect: false
  paths:
  - value: C:\Program Files\Rocket Remote Desktop 2026\RDConsole.exe
    role: Version-specific 2026 Windows console path.
    source: https://forum.visionapp.com/showthread.php?tid=13795
    source_party: third-party
  domains:
  - value: rocketsoftware.com
    role: Publisher site; remote target addresses are user-configured.
    source: https://www.rocketsoftware.com/en-us/products/remote-desktop
    source_party: first-party
    detect: false
  certificates: []
windows_process_path_guard: true
---

# Rocket Remote Desktop

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Rocket%20Remote%20Desktop). An exact product CPE mapping was not established during this review. The NVD API was inaccessible from this environment; this is not a claim that no product CVEs exist.

## Application brief

Rocket Remote Desktop is a Windows connection manager for administrators who maintain many RDP and other remote sessions. Its console can hold a shared database with connection metadata and saved credentials. It is an operator-side tool rather than a persistent remote-host agent; a console hit establishes management capability on that workstation, not enrollment of the destinations.

## Endpoint footprint

`RDConsole.exe` is documented in a 2026 installation example under `C:\Program Files\Rocket Remote Desktop 2026\`. The path is version-specific; versions outside 2026 may use a different folder. The installer image is context only. macOS and Linux console releases were not established.

## Operating system support

- **Windows:** RDConsole Windows management client. ([source](https://remotedesktop.rocketsoftware.com/showthread.php?tid=13632), first party).

## Network telemetry

Remote destinations depend on the protocols and hosts configured in each user’s database. The publisher website is unrelated to an actual management session. Correlate console process ancestry, RDP/SSH target connections, database access, user identity and session audit rather than blocking a vendor domain.

## Signing certificates

LOLRMM reports `Rocket Software, Inc.` as a sampled Windows signer. No current certificate serial, thumbprint or expiration was verified; confirm the installed console’s signature in the organization’s environment.

## Company and iconography

Rocket Software is a US company founded in 1990. Its product branding uses the Rocket wordmark; the software was previously known through visionapp/ASG lineage, which can appear in old forum URLs and user data. Confirm the current legal contracting entity during intake.

## Analyst notes

CVE-2026-78835 concerns weakly protected credentials in a shared database for affected build 18.0.8583.1. The researcher rates practical risk based on local database access and mixed privilege use; NVD-derived scoring is 9.8. Review saved-credential use, database ACLs and current patch state before assessing exposure.

## TPRM intake considerations

Determine whether the database is local or shared, who can read it, whether Windows Authentication is used, how stored passwords are encrypted and rotated, and whether privileged and unprivileged operators share a database. Ask for patch level addressing CVE-2026-78835, auditability, SSO, backup encryption and remote-protocol egress policy.

## CVEs published in the past six months

**Verified NVD product mentions: at least 1.** These CVEs were published from 2026-06-07 through 2026-12-07 UTC and mention this product explicitly; checked 2026-12-07T17:02:37Z. No current product CPE is mapped, so this is a minimum observed list, not an exhaustive product CVE count. Check the affected edition, OS, and version for each row.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-78835](https://nvd.nist.gov/vuln/detail/CVE-2026-78835) | 2026-10-09 | Insufficiently protected saved credentials in Rocket Remote Desktop 18.0.8583.1; shared database access can expose other users’ stored credentials. | 9.8 (v3.1, CRITICAL) |

## Threat intelligence and security research

- [Insecure Storage and Weak Encryption of Credentials in Rocket Remote Desktop](https://www.redteam-pentesting.de/en/advisories/rt-sa-2026-001/) (2026-09-21 UTC). Researcher advisory for shared database credential exposure in build 18.0.8583.1.

## Sources and credits

- [Product or indicator evidence](https://forum.visionapp.com/showthread.php?tid=13795) (third party)
- [Product or indicator evidence](https://lolrmm.io/tools/rocket-remote-desktop/) (third party)
- [Product or indicator evidence](https://nvd.nist.gov/vuln/detail/CVE-2026-78835) (third party)
- [Product or indicator evidence](https://remotedesktop.rocketsoftware.com/showthread.php?mode=threaded&pid=66354&tid=13753) (first party)
- [Product or indicator evidence](https://remotedesktop.rocketsoftware.com/showthread.php?tid=13632) (first party)
- [Product or indicator evidence](https://www.redteam-pentesting.de/en/advisories/rt-sa-2026-001/) (third party)
- [Product or indicator evidence](https://www.rocketsoftware.com/en-us/products/remote-desktop) (first party)
- [Product or indicator evidence](https://www.rocketsoftware.com/sites/default/files/RS_CompanyFactSheet_US%20English_Oct2019.pdf) (first party)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (Third party)
