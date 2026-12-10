---
title: ITSupport247 (Continuum / ConnectWise)
slug: itsupport247-connectwise
vendor: ConnectWise
website: https://control.itsupport247.net/
summary: Continuum-era Windows RMM agent using the SAAZOD service tree, later operated within ConnectWise's ITSupport247 platform.
category: rmm
updated: '2026-12-10'
updated_utc: '2026-12-10T13:23:49Z'
supported_os:
- name: Windows
  scope: ITSupport247/Continuum SAAZ endpoint agent and remote-support components; the specific observed builds are historical.
  source: https://www.herdprotect.com/saazapsc.exe-48e02dc384abc395dd2042537aae9f7db82077cf.aspx
  source_party: third-party
indicators:
  binaries:
  - value: SAAZapsc.exe
    role: SAAZ RMM Agent Presence-SC Windows service under the SAAZOD realtime directory.
    source: https://www.herdprotect.com/saazapsc.exe-48e02dc384abc395dd2042537aae9f7db82077cf.aspx
    source_party: third-party
  - value: SAAZServerPlus.exe
    role: ITSupport247-DPMA monitoring and management process in the SAAZOD tree.
    source: https://www.file.net/process/saazserverplus.exe.html
    source_party: third-party
  - value: SAAZRemoteSupport.exe
    role: ITSupport247 remote-support component observed in Continuum and older Zenith builds.
    source: https://www.processchecker.com/file/SAAZRemoteSupport.exe.html
    source_party: third-party
  paths:
  - value: C:\Program Files\SAAZOD\zrealtime\
    role: Observed SAAZapsc.exe Windows service directory in a signed sample inventory.
    source: https://www.herdprotect.com/saazapsc.exe-48e02dc384abc395dd2042537aae9f7db82077cf.aspx
    source_party: third-party
  - value: C:\Program Files (x86)\SAAZOD\
    role: Observed ITSupport247-DPMA and remote-support installation directory.
    source: https://www.file.net/process/saazserverplus.exe.html
    source_party: third-party
  domains:
  - value: agent.service.itsupport247.net
    role: ConnectWise-associated agent-service hostname, useful with SAAZ process attribution; DNS alone is insufficient.
    source: https://www.netify.ai/resources/hostnames/agent.service.itsupport247.net
    source_party: third-party
  - value: control.itsupport247.net
    role: End-user login and ConnectWise Control access portal; browser access is not evidence of the SAAZ RMM agent.
    source: https://www.systemsupport.com/files/2022/10/Connectwise_End_User_Directions-edited.pdf#page=1
    source_party: third-party
    detect: false
  - value: itsupport247.net
    role: Parent domain shared by portal and agent services; too broad to establish installed-agent presence.
    source: https://www.connectwise.com/globalassets/media/documents/legal/connectwise-master-agreement-software--saas-and-education-and-services-addendum--7-23-21-clean.pdf#page=1
    source_party: first-party
    detect: false
  certificates: []
recent_research: []
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ITSupport247
  scope_note: No exact ITSupport247 or SAAZOD agent CPE was returned; ConnectWise Control, Automate, and RMM product CPEs are different scopes.
cve_snapshot:
  checked_utc: '2026-12-10T13:23:49Z'
  window_start_utc: '2026-06-10'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cves: []
  cve_basis: cpe
---

# ITSupport247 (Continuum / ConnectWise)

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ITSupport247). No exact ITSupport247 or SAAZOD agent CPE was returned; ConnectWise Control, Automate, and RMM product CPEs are different scopes.

## Application brief

ITSupport247 was the branded portal and endpoint-management service used by Continuum Managed Services and later ConnectWise. A [ConnectWise agreement](https://www.connectwise.com/globalassets/media/documents/legal/connectwise-master-agreement-software--saas-and-education-and-services-addendum--7-23-21-clean.pdf#page=1) explicitly names the ITSupport247 MSP portal and defines an installed agent that communicates with a management server for automation and remediation tasks. The older SAAZ agent tree supplied monitoring, patching, and remote-support components. A [remote-access user guide](https://www.systemsupport.com/files/2022/10/Connectwise_End_User_Directions-edited.pdf#page=1) shows ConnectWise Control launched from `control.itsupport247.net`; that portal interaction does not mean the Windows SAAZ agent is present. This card covers the ITSupport247/Continuum agent lineage and names the Control integration only to prevent attribution errors.

## Endpoint footprint

A [signed historical sample](https://www.herdprotect.com/saazapsc.exe-48e02dc384abc395dd2042537aae9f7db82077cf.aspx) records `SAAZapsc.exe` as the `SAAZapsc` Windows service, display name “SAAZ RMM Agent Presence-SC”, from `C:\Program Files\SAAZOD\zrealtime\`. An independent [process review](https://www.file.net/process/saazserverplus.exe.html) associates `SAAZServerPlus.exe` with ITSupport247-DPMA in `C:\Program Files (x86)\SAAZOD\`; another [file inventory](https://www.processchecker.com/file/SAAZRemoteSupport.exe.html) places `SAAZRemoteSupport.exe` there and labels older Zenith and Continuum builds. These are product-scoped Windows artifacts. The directory and service registration should be checked together because the SAAZ family spans historical owners and versions.

## Operating system support

- **Windows:** ITSupport247/Continuum SAAZ agent and support components ([signed service sample](https://www.herdprotect.com/saazapsc.exe-48e02dc384abc395dd2042537aae9f7db82077cf.aspx); third party).

The branded access portal is usable from other operating systems, but a product-specific macOS or Linux SAAZ endpoint package and path were not independently verified for this brief. Browser access must not be mistaken for an installed desktop agent.

## Network telemetry

Independent [network classification](https://www.netify.ai/resources/hostnames/agent.service.itsupport247.net) associates `agent.service.itsupport247.net` with ConnectWise agent services. It is an agent-service lead, not an exclusive SAAZ process endpoint; correlate DNS or connection events with the SAAZ executable, image path, and process ancestry. The [end-user portal instructions](https://www.systemsupport.com/files/2022/10/Connectwise_End_User_Directions-edited.pdf#page=1) document `control.itsupport247.net` for human login and Control session initiation. The apex `itsupport247.net` spans multiple services. Neither portal nor parent-domain traffic alone proves the RMM agent is installed.

## Signing certificates

The [`SAAZapsc.exe` sample record](https://www.herdprotect.com/saazapsc.exe-48e02dc384abc395dd2042537aae9f7db82077cf.aspx) reports a **Continuum Managed Services, LLC** Authenticode subject, VeriSign-issued chain, and 2012–2014 certificate validity. An independent [SAAZServerPlus process review](https://www.file.net/process/saazserverplus.exe.html) says samples are digitally signed but does not give the subject. This is historical sample evidence, not a claim about the signer of every installed release. Verify the observed file's signer, chain, hash, and version before attribution.

## Company and iconography

ConnectWise is the current platform company for the branded portal according to its [legal agreement](https://www.connectwise.com/globalassets/media/documents/legal/connectwise-master-agreement-software--saas-and-education-and-services-addendum--7-23-21-clean.pdf#page=1). Historical SAAZ binaries list **Continuum Managed Services, LLC**, and still earlier samples cite Zenith Infotech. The parent company's founding and country are recorded separately for ConnectWise in the catalog; ITSupport247 itself is a product/service brand, not an independently founded corporation. The portal user guide shows an “ITSupport247” login and a green screen remote-access icon; that UI graphic identifies the Control access workflow, not the SAAZ agent binary. No reusable agent icon was verified.

## Analyst notes

Review service installation and start events for `SAAZapsc`, the `SAAZOD` tree, agent version, account owner, and linked MSP tenant. Confirm whether remote support was enabled separately from monitoring and patching. Because Control may be launched through the same portal, distinguish a browser login or Control session from persistent SAAZ installation. Unexpected deployment, a new MSP tenant, or remote support outside an approved window warrants investigation even if the binary is historically signed.

## TPRM intake considerations

This platform can collect endpoint inventory, apply administrative tasks and patches, and invoke remote support. Intake should establish the contracted ConnectWise/MSP operator, tenant segregation, agent update path, operator privileges, technician MFA, approval and session recording, audit export, and data residency. Review whether legacy SAAZ components remain supported or have been replaced by a current ConnectWise agent.

**Intake evidence requests**

- Supply the exact agent product, version, installer/hash, publisher chain, and support lifecycle for each managed OS.
- Show tenant ownership, delegated admin permissions, MFA, API keys, technician offboarding, and emergency access controls.
- Document inventory and telemetry collected, remote-control consent, file-transfer policy, and log retention.
- Provide network destinations, relay geography, agent removal procedure, and evidence that legacy SAAZ services are decommissioned when no longer needed.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T13:23:49Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No article published in the preceding six months was independently verified as describing this exact ITSupport247 SAAZ agent in a threat campaign. Generic RMM and ConnectWise Control research does not establish an ITSupport247 agent finding.

## Sources and credits

- [ConnectWise agreement naming ITSupport247 and the endpoint agent](https://www.connectwise.com/globalassets/media/documents/legal/connectwise-master-agreement-software--saas-and-education-and-services-addendum--7-23-21-clean.pdf#page=1) (First party)
- [Signed SAAZapsc service sample](https://www.herdprotect.com/saazapsc.exe-48e02dc384abc395dd2042537aae9f7db82077cf.aspx) (Third party)
- [SAAZServerPlus process and directory review](https://www.file.net/process/saazserverplus.exe.html) (Third party)
- [SAAZRemoteSupport product and path observations](https://www.processchecker.com/file/SAAZRemoteSupport.exe.html) (Third party)
- [LOLRMM ITSupport247 source lead](https://lolrmm.io/tools/itsupport247-connectwise/) (Third party)
