---
title: Ninite Pro (Ninite Agent)
slug: ninite-agent
vendor: Secure By Design Inc.
website: https://ninite.com/pro
summary: Windows software deployment and patching agent managed from Ninite Pro’s web console.
category: rmm
supported_os:
- name: Windows
  scope: Ninite Agent on Windows 7 and later or equivalent Server versions.
  source: https://ninite.com/pro
  source_party: first-party
indicators:
  binaries:
  - value: NiniteAgent.exe
    role: Resident Windows agent service.
    source: https://barricadecyber.com/cti-report-ninite-pro-remote-agent-leveraged-for-persistence/
    source_party: third-party
  paths:
  - value: C:\Program Files (x86)\Ninite Agent\NiniteAgent.exe
    role: Observed installed agent image path.
    source: https://www.advanceduninstaller.com/Ninite-Agent-87d20227ebfcd1db0eacee6b9fb2ac06-application.htm
    source_party: third-party
  domains: []
  certificates: []
windows_process_path_guard: true
recent_research:
- title: 'CTI Report: Ninite Pro Remote Agent Leveraged for Persistence'
  url: https://barricadecyber.com/cti-report-ninite-pro-remote-agent-leveraged-for-persistence/
  published_utc: '2026-06-30'
  scope_note: Barricade Cyber observed attacker-controlled Ninite Agent enrollment following a phishing
    redirect; legitimate product abuse, not a publisher compromise.
updated: '2026-12-07'
updated_utc: '2026-12-07T13:06:26Z'
---

# Ninite Pro (Ninite Agent)

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ninite%20agent). No exact product CPE was verified from the available NVD query at review time; the API was rate-limited for some searches. This is not evidence of absence or zero CVEs.

## Application brief

Ninite Pro places a lightweight Windows agent on managed PCs. From its web console, an administrator can inventory supported apps, queue installations and updates, remove apps, and have offline devices execute jobs at next check-in. [LOLRMM](https://lolrmm.io/) includes this product in its RMM catalog; endpoint details below are separately scoped to their cited sources.

## Endpoint footprint

A product-specific third-party uninstall record shows `NiniteAgent.exe` in `C:\Program Files (x86)\Ninite Agent\`; June 2026 incident research independently observed it as a SYSTEM service. The vendor documents MSI, standalone and network installer modes. Do not confuse the resident agent with classic `NinitePro.exe` one-shot installers.

## Operating system support

Windows: Ninite Agent on Windows 7 and later or equivalent Server versions.

## Network telemetry

The agent connects to Ninite’s service to receive install/update/remove commands. The vendor docs do not establish one immutable exact agent hostname for all accounts. Resolve current remote IP and TLS host from approved deployment telemetry.

## Signing certificates

A FreeFixer record identifies `Secure By Design Inc.` as the verified Authenticode signer of sampled `NiniteAgent.exe` version 0.1.1.1183. This is historical sample evidence rather than a current leaf certificate; inspect the installed build before allowlisting.

## Company and iconography

Ninite names Secure By Design Inc. and its founders on its about page. Its 2024 W-9 lists a New York address; accelerator records place its start in 2008. The Ninite site uses its orange circular logo and tile-like app selection visuals.

## Analyst notes

Barricade Cyber documented a June 2026 phishing chain that enrolled a rogue Ninite agent under an attacker account, then deployed TeamViewer and AnyDesk. The incident is misuse of a legitimate agent, not a claim that Ninite was compromised.

## TPRM intake considerations

Request tenant and billing ownership, technician account MFA, scope of software install/uninstall rights, package catalogue restrictions, job approvals, agent deployment provenance, logs and retention, data inventory, incident escalation and offboarding.

**Intake evidence requests**

- Which Ninite Pro tenant owns the agent, and how is a device enrollment verified?
- Show technician MFA and permissions for install, update and uninstall jobs.
- Provide job history/retention and controls against unapproved remote tool deployment.
- How are the Ninite Agent service and cloud device record both removed?

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T13:06:26Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [CTI Report: Ninite Pro Remote Agent Leveraged for Persistence](https://barricadecyber.com/cti-report-ninite-pro-remote-agent-leveraged-for-persistence/) — Barricade Cyber observed attacker-controlled Ninite Agent enrollment following a phishing redirect; legitimate product abuse, not a publisher compromise.

## Credits and sources

- [Ninite Pro product page](https://ninite.com/pro) (First Party)
- [Ninite Agent installer docs](https://ninite-docs.com/appsheet/install.html) (Third Party)
- [Barricade Cyber incident report](https://barricadecyber.com/cti-report-ninite-pro-remote-agent-leveraged-for-persistence/) (Third Party)
- [LOLRMM Ninite record](https://lolrmm.io/tools/ninite-pro-ninite-agent/) (Third Party)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (Third party)
