---
title: Postman
slug: postman
category: developer-tools
summary: API client for creating requests, collections, environments, and automated tests.
vendor: Postman
website: https://www.postman.com/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:15:38Z'
supported_os:
- name: Windows
  scope: Desktop client; feature and version support follow the linked vendor requirements.
  source: https://learning.postman.com/docs/getting-started/installation/system-requirements/
- name: macOS
  scope: Desktop client; feature and version support follow the linked vendor requirements.
  source: https://learning.postman.com/docs/getting-started/installation/system-requirements/
- name: Linux
  scope: Desktop client; feature and version support follow the linked vendor requirements.
  source: https://learning.postman.com/docs/getting-started/installation/system-requirements/
indicators:
  binaries:
  - value: Postman.exe
    role: Windows application process
    source: https://github.com/ScoopInstaller/Extras/blob/master/bucket/postman.json
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: Postman
      role: Postman macOS desktop executable observed in a version 12.8.4 support issue
      source: https://github.com/postmanlabs/postman-app-support/issues/14109
      source_party: third-party
    paths:
    - value: /Applications/Postman.app/Contents/MacOS/Postman
      role: Postman macOS version 12.8.4 executable; confirm installed build and location
      source: https://github.com/postmanlabs/postman-app-support/issues/14109
      source_party: third-party
  Linux:
    processes:
    - value: Postman
      role: Postman executable invoked by the Flathub launcher
      source: https://github.com/flathub/com.getpostman.Postman/blob/b3b7fb5e9fc61e0a9a64d453f9bb9fc4046f949e/com.getpostman.Postman.yaml
      source_party: third-party
    paths:
    - value: /app/extra/Postman/Postman
      role: Postman executable path invoked by the Flathub launcher
      source: https://github.com/flathub/com.getpostman.Postman/blob/b3b7fb5e9fc61e0a9a64d453f9bb9fc4046f949e/com.getpostman.Postman.yaml
      source_party: third-party
recent_research: []
---

# Postman

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:postman:postman:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Postman). The active Postman CPE family covers the API client; deprecated getpostman names are excluded.

## Application brief

[Postman](https://www.postman.com/) is aPI client for creating requests, collections, environments, and automated tests. It can send requests to internal and external APIs using saved tokens and environment variables. Features and OS support can vary by package and plan; see the support table below.

## Endpoint footprint

The community package manifest identifies `Postman.exe` on Windows. [Review the source](https://github.com/ScoopInstaller/Extras/blob/master/bucket/postman.json) alongside the observed file hash and signer. A stable default Windows executable directory was not established from the reviewed sources; confirm the observed `FolderPath` before attribution. The generated searches are presence leads; a filename can be copied or renamed.

On macOS, a [Postman project support issue](https://github.com/postmanlabs/postman-app-support/issues/14109) records the version 12.8.4 `Postman` executable at `/Applications/Postman.app/Contents/MacOS/Postman`. The [current Homebrew cask](https://formulae.brew.sh/cask/postman) corroborates the `Postman.app` installation destination, but not its internal executable. Verify the installed build and path before attribution.

The [Flathub manifest](https://github.com/flathub/com.getpostman.Postman/blob/b3b7fb5e9fc61e0a9a64d453f9bb9fc4046f949e/com.getpostman.Postman.yaml) (Third party) extracts Postman's vendor archive into `/app/extra/Postman` and installs a wrapper that launches `/app/extra/Postman/Postman`. This gives the `Postman` process and path for `com.getpostman.Postman`; corroborate the package ID and version.

## Network telemetry

No stable, process-specific service destination was established in the reviewed sources for this profile. The catalog does not turn a homepage or broad vendor domain into an endpoint network indicator. For an investigation, correlate `DeviceNetworkEvents` with the observed process, tenant configuration, proxy logs, and the vendor's current network requirements.

## Signing certificates

No current certificate subject, serial, and fingerprint were verified for the Windows binary from the selected sources. The signing KQL joins observed process hashes to Defender's certificate table; validate the actual signature and trust chain before using it for policy.

## Company and iconography

The product is published under the **Postman** brand. The [official product site](https://www.postman.com/) is the reference for current company and product iconography. Confirm the contracting legal entity, subsidiaries, and any reseller relationship during intake; this catalog does not redistribute the logo.

## Analyst notes

Confirm the installation owner, package version, path, signer, user, and deployment date. Process-name presence alone does not establish unauthorized use or prove the connected account belongs to the organization.

## TPRM intake considerations

**Potential risk.** Collections and synced environments can expose API keys, customer data, and internal endpoints. Assess the actual configuration and access scope before assigning a control rating.

**Questions and evidence to request.**

- Identify the purchased edition, deployment method, administrator or operator roles, devices in scope, and any third-party access. Obtain configuration evidence for SSO, MFA, least privilege, and audit logging where the product supports them.
- Map the data processed: API requests, responses, credentials, collections, environments, and test scripts. Specify region, retention, deletion, cross-border transfers, and subprocessors; review the DPA if the service is externally hosted.
- Confirm update channel, patch cadence, application or plugin controls, vulnerability disclosure, incident notification, and recovery commitments applicable to this product.
- Test log export and endpoint removal. Define offboarding for accounts, tokens, local software, cached data, and externally stored content.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-05 through 2026-12-05 UTC and associated with the mapped CPE family; checked 2026-12-05T22:59:43Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

No reviewed security or malware research is linked to this profile as of its last updated UTC timestamp. Check current vendor advisories and independent reporting before relying on this list.
