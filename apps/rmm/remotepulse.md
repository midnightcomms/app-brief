---
title: RemotePulse
slug: remotepulse
vendor: RemotePulse
website: https://www.remotepulse.io/
summary: Windows remote management agent observed in a product-specific community submission.
category: rmm
updated: '2026-12-07'
updated_utc: '2026-12-07T17:02:37Z'
cpe:
  status: not-found
  identifiers: []
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=RemotePulse
  scope_note: An exact product CPE mapping was not established during this review. The NVD API was inaccessible
    from this environment; this is not a claim that no product CVEs exist.
cve_snapshot:
  cves: []
  checked_utc: '2026-12-07T17:02:37Z'
  window_start_utc: '2026-06-07'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
supported_os:
- name: Windows
  scope: RemotePulseAgent Windows installation observed in a sampled installer.
  source: https://github.com/magicsword-io/LOLRMM/issues/226
  source_party: third-party
recent_research:
- title: '[RMM Update]: RemotePulse'
  url: https://github.com/magicsword-io/LOLRMM/issues/226
  published_utc: '2026-07-03'
  scope_note: Community sample of a Windows installation, signer name and domain lead; not a vendor advisory or
    full fleet validation.
indicators:
  binaries:
  - value: InstallCore.exe
    role: Sampled RemotePulseAgent installation/core image; presence does not prove persistent management after
      setup.
    source: https://github.com/magicsword-io/LOLRMM/issues/226
    source_party: third-party
  paths:
  - value: C:\Program Files (x86)\RemotePulseAgent\
    role: Observed sample installation directory; verify version and customer deployment.
    source: https://github.com/magicsword-io/LOLRMM/issues/226
    source_party: third-party
  domains:
  - value: remotepulse.io
    role: Observed domain lead and publisher site; endpoint relay function not proven.
    source: https://github.com/magicsword-io/LOLRMM/issues/226
    source_party: third-party
    detect: false
  certificates: []
---

# RemotePulse

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=RemotePulse). An exact product CPE mapping was not established during this review. The NVD API was inaccessible from this environment; this is not a claim that no product CVEs exist.

## Application brief

RemotePulse is presented as a remote monitoring and management product. A July 2026 LOLRMM community submission documented a Windows installation sample containing an `InstallCore.exe` image and PowerShell setup scripts. That evidence establishes a scoped Windows footprint; it does not establish that every customer runs the same image or that the image remains resident after installation.

## Endpoint footprint

The sampled Windows folder includes `InstallCore.exe`, `agent.ps1`, `defender-exclude.ps1`, `install.ps1` and `install.cmd`. Only the .exe is promoted into a detection template, and the folder path narrows its otherwise generic name. macOS and Linux client claims were not corroborated with product-specific package or process evidence in this review, so no Unix endpoint detection is generated.

## Operating system support

- **Windows:** RemotePulseAgent Windows installation observed in a sampled installer. ([source](https://github.com/magicsword-io/LOLRMM/issues/226), third party).

## Network telemetry

The submission mentions `remotepulse.io`, but the site also serves a publisher role. The destination is context only until a live agent connection is confirmed. Capture the process tree and destination URL from a known-good enrollment and compare it with the organization’s console.

## Signing certificates

LOLRMM’s sample submission reports signer name `EIKON S.A.` for a Windows file. This is sample-level signer-name evidence, not a current certificate fingerprint or assurance for all RemotePulse components.

## Company and iconography

The product website identifies the RemotePulse brand; a legal publisher, founding year, origin country and stable logo provenance were not independently verified in this review. Keep the entity open in vendor intake instead of inferring jurisdiction from the signer name.

## Analyst notes

The observed `defender-exclude.ps1` filename calls for inspection of the actual script and policy changes in an approved sample. Do not infer that exclusions were installed merely from a filename. Hunt process and directory together, then compare service registration, script hashes and outbound connections with the approved deployment.

## TPRM intake considerations

Request the contracting entity, country of incorporation, controller hosting and data residency; obtain a current signed installer, agent hash, component inventory, privilege model, update trust chain and exact outbound destinations. Ask whether the service changes Microsoft Defender exclusions, permits remote shell or file transfer, and exports audit logs.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-07 through 2026-12-07 UTC; checked 2026-12-07T17:02:37Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [[RMM Update]: RemotePulse](https://github.com/magicsword-io/LOLRMM/issues/226) (2026-07-03 UTC). Community sample of a Windows installation, signer name and domain lead; not a vendor advisory or full fleet validation.

## Sources and credits

- [Product or indicator evidence](https://github.com/magicsword-io/LOLRMM/issues/226) (third party)
- [Product or indicator evidence](https://lolrmm.io/tools/remotepulse/) (third party)
- [Product or indicator evidence](https://www.remotepulse.io/) (first party)
- [LOLRMM project and contributors](https://lolrmm.io/about/) (Third party)
