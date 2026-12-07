---
title: Radmin
slug: radmin
summary: Windows Radmin Server and Viewer remote-control suite for interactive administration.
vendor: Famatech Corp.
website: https://www.radmin.com/
category: rmm
updated: '2026-12-07'
updated_utc: '2026-12-07T13:38:13Z'
supported_os:
- name: Windows
  scope: Radmin Server runs on target Windows systems and Radmin Viewer connects from Windows administrative workstations.
  source: https://www.radmin.com/download/
  source_party: first-party
indicators:
  binaries:
  - value: RServer3.exe
    role: Radmin Server remote-control service image.
    source: https://lolrmm.io/tools/radmin/
    source_party: third-party
  - value: Radmin.exe
    role: Radmin Viewer operator application.
    source: https://lolrmm.io/tools/radmin/
    source_party: third-party
  paths:
  - value: C:\Windows\SysWOW64\rserver30\rserver3.exe
    role: Observed 32-bit Radmin Server installation.
    source: https://lolrmm.io/tools/radmin/
    source_party: third-party
  - value: C:\Program Files (x86)\Radmin Viewer 3\Radmin.exe
    role: Observed Radmin Viewer installation.
    source: https://lolrmm.io/tools/radmin/
    source_party: third-party
  domains:
  - value: radmin.com
    role: Vendor website, not a required session destination.
    source: https://www.radmin.com/download/
    source_party: first-party
    detect: false
  certificates: []
recent_research:
- title: Attack Cases in Korea Involving the Installation of Radmin and UltraVNC
  url: https://asec.ahnlab.com/en/95230/
  published_utc: '2026-09-03'
  scope_note: ASEC describes attackers installing Radmin Server at a nonstandard C:\Intel\RServer path and then
    deploying UltraVNC; this is abuse of legitimate tooling, not a Famatech compromise.
- title: Investigating Ephemeral Supply Chain Tampering
  url: https://cloud.google.com/blog/topics/threat-intelligence/investigating-ephemeral-supply-chain-tampering/
  published_utc: '2026-10-15'
  scope_note: Google describes an AOMEI update compromise that used a trojanized Radmin bundle for SHINYROAD delivery.
    The compromised infrastructure was AOMEI, not Radmin.
windows_process_path_guard: true
---

# Radmin

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Radmin). The reviewed NVD keyword query returned no exact Radmin product record; the absence of a mapping is not a zero-vulnerability finding.

## Application brief

Radmin has two distinct Windows roles. Radmin Server exposes an authenticated remote-control service on the managed endpoint, while Radmin Viewer is the technician application. The product supports screen control, file transfer, text/voice chat and administrative access over a configured network port.

## Operating system support

The reviewed Radmin Server and Viewer packages target Windows. The vendor download page does not establish native macOS or Linux clients for this product.

## Endpoint footprint

LOLRMM identifies RServer3.exe in C:\Windows\SysWOW64\rserver30 and Radmin.exe in C:\Program Files (x86)\Radmin Viewer 3. The Radmin helpdesk independently documents the rserver30 directory for server logs. Attackers can relocate the server; the ASEC case used C:\Intel\RServer, so path-guarded presence searches may miss a deliberately moved installation.

## Network telemetry

Radmin sessions normally connect to an operator-selected host and port, rather than a fixed vendor relay. radmin.com is retained as context for vendor activity but not an agent network detection. Review listening sockets, inbound connections, firewall rules and Radmin security configuration.

## Signing certificates

LOLRMM lists Famatech Corp. as an observed signer for a Radmin sample. This is a source-scoped name, not a current certificate claim; verify the signed publisher and certificate chain on the actual installed image.

## Company and iconography

Famatech is associated with the Radmin name; a RUSSOFT industry survey says the company began in 1999 in Russia. The official Radmin website uses a blue remote-desktop identity and provides the product download imagery.

## Analyst notes

A server process or service added without a change ticket is more significant than the viewer alone. Compare install location, signer, process ancestry, service account, port, local security database and session logs. The 2026 ASEC and Google reports show both ordinary and trojanized Radmin components can appear in intrusions; do not treat all Radmin activity as malicious.

## TPRM intake considerations

For sanctioned deployment, ask whether Radmin Server is allowed, how inbound ports are exposed, how users are authenticated, whether MFA or network-level controls exist, and how technician permissions are scoped. Require logging, retention, file-transfer policy, patch cadence, certificate verification, incident response evidence and an uninstall/revocation plan. Separate vendor risk from the risk of an administrator using the tool outside policy.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [Attack Cases in Korea Involving the Installation of Radmin and UltraVNC](https://asec.ahnlab.com/en/95230/) — 2026-09-03 UTC. ASEC observed attacker installation of legitimate Radmin Server before UltraVNC and proxy tooling.
- [Investigating Ephemeral Supply Chain Tampering](https://cloud.google.com/blog/topics/threat-intelligence/investigating-ephemeral-supply-chain-tampering/) — 2026-10-15 UTC. Google describes a trojanized Radmin bundle staged through compromised AOMEI update infrastructure.

## Sources and credits

LOLRMM is the lead catalog source for this profile. Endpoint, publisher and security claims are scoped to the linked evidence below.

- [Radmin downloads](https://www.radmin.com/download/) (First Party)
- [Radmin server log path guidance](https://helpdesk.radmin.com/kb/faq.php?id=341) (First Party)
- [LOLRMM Radmin record](https://lolrmm.io/tools/radmin/) (Third Party)
- [RUSSOFT company survey](https://russoft.org/wp-content/uploads/2018/12/RUSSOFT_Survey_8_en.pdf#page=91) (Third Party)
- [ASEC 2026 Radmin intrusion report](https://asec.ahnlab.com/en/95230/) (Third Party)
- [Google Threat Intelligence 2026 AOMEI research](https://cloud.google.com/blog/topics/threat-intelligence/investigating-ephemeral-supply-chain-tampering/) (Third Party)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (Third Party)
