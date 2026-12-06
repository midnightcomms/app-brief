---
title: Docker Desktop
slug: docker-desktop
category: developer-tools
summary: Local container development environment with a background backend and container networking.
vendor: Docker
website: https://www.docker.com/products/docker-desktop/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:15:38Z'
supported_os:
- name: Windows
  scope: Desktop containers; feature and version support follow the linked vendor requirements.
  source: https://docs.docker.com/desktop/
- name: macOS
  scope: Desktop containers; feature and version support follow the linked vendor requirements.
  source: https://docs.docker.com/desktop/
- name: Linux
  scope: Desktop containers; feature and version support follow the linked vendor requirements.
  source: https://docs.docker.com/desktop/
indicators:
  binaries:
  - value: com.docker.backend.exe
    role: Windows application process
    source: https://docs.docker.com/desktop/features/networking/
  paths:
  - value: C:\Program Files\Docker\Docker\
    role: Documented Windows application directory
    source: https://docs.docker.com/desktop/setup/install/windows-install/
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: com.docker.backend
      role: Docker Desktop macOS backend process; location observed in version 4.93.0
      source: https://github.com/docker/desktop-feedback/issues/725
      source_party: third-party
    - value: com.docker.vmnetd
      role: Optional privileged Docker Desktop network helper; context only, may remain after app removal
      source: https://docs.docker.com/desktop/setup/install/mac-permission-requirements/
      source_party: first-party
      detect: false
    paths:
    - value: /Applications/Docker.app/Contents/MacOS/com.docker.backend
      role: Docker Desktop macOS backend executable observed in version 4.93.0; user-local installs differ
      source: https://github.com/docker/desktop-feedback/issues/725
      source_party: third-party
    - value: /Library/PrivilegedHelperTools/com.docker.vmnetd
      role: Optional vendor-documented privileged helper executable; context only
      source: https://docs.docker.com/desktop/setup/install/mac-permission-requirements/
      source_party: first-party
      detect: false
recent_research: []
---

# Docker Desktop

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:docker:desktop:*:*:*:*:*:*:*:*`, `cpe:2.3:a:docker:docker_desktop:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Docker+Desktop). Two NVD product spellings refer to Docker Desktop; Docker Engine and extensions are excluded.

## Application brief

[Docker Desktop](https://www.docker.com/products/docker-desktop/) is local container development environment with a background backend and container networking. It runs user-selected images and can mount host directories and connect containers to external services. Features and OS support can vary by package and plan; see the support table below.

## Endpoint footprint

The linked technical source identifies `com.docker.backend.exe` on Windows. [Review the source](https://docs.docker.com/desktop/features/networking/) alongside the observed file hash and signer. The documented Windows directory is `C:\Program Files\Docker\Docker\`. A custom or versioned installation may differ. The generated searches are presence leads; a filename can be copied or renamed.

On macOS, [Docker's permissions guide](https://docs.docker.com/desktop/setup/install/mac-permission-requirements/) names `com.docker.backend` as the Desktop backend process. A [Docker project report for version 4.93.0](https://github.com/docker/desktop-feedback/issues/725) records that executable at `/Applications/Docker.app/Contents/MacOS/com.docker.backend`. Docker also documents the optional privileged network helper `com.docker.vmnetd` at `/Library/PrivilegedHelperTools/com.docker.vmnetd`; it is context only because helper presence alone does not establish an active Desktop installation. User-local app installs can change the backend path.

## Network telemetry

No stable, process-specific service destination was established in the reviewed sources for this profile. The catalog does not turn a homepage or broad vendor domain into an endpoint network indicator. For an investigation, correlate `DeviceNetworkEvents` with the observed process, tenant configuration, proxy logs, and the vendor's current network requirements.

## Signing certificates

No current certificate subject, serial, and fingerprint were verified for the Windows binary from the selected sources. The signing KQL joins observed process hashes to Defender's certificate table; validate the actual signature and trust chain before using it for policy.

## Company and iconography

The product is published under the **Docker** brand. The [official product site](https://www.docker.com/products/docker-desktop/) is the reference for current company and product iconography. Confirm the contracting legal entity, subsidiaries, and any reseller relationship during intake; this catalog does not redistribute the logo.

## Analyst notes

Confirm the installation owner, package version, path, signer, user, and deployment date. Process-name presence alone does not establish unauthorized use or prove the connected account belongs to the organization.

## TPRM intake considerations

**Potential risk.** Container images, privileged settings, mounts, and registry credentials require governance. Assess the actual configuration and access scope before assigning a control rating.

**Questions and evidence to request.**

- Identify the purchased edition, deployment method, administrator or operator roles, devices in scope, and any third-party access. Obtain configuration evidence for SSO, MFA, least privilege, and audit logging where the product supports them.
- Map the data processed: Container images, source mounts, registry credentials, volumes, and diagnostic logs. Specify region, retention, deletion, cross-border transfers, and subprocessors; review the DPA if the service is externally hosted.
- Confirm update channel, patch cadence, application or plugin controls, vulnerability disclosure, incident notification, and recovery commitments applicable to this product.
- Test log export and endpoint removal. Define offboarding for accounts, tokens, local software, cached data, and externally stored content.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-05 through 2026-12-05 UTC and associated with the mapped CPE family; checked 2026-12-05T22:59:43Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

No reviewed security or malware research is linked to this profile as of its last updated UTC timestamp. Check current vendor advisories and independent reporting before relying on this list.
