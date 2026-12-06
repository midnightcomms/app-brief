---
title: LM Studio
slug: lm-studio
category: ai-tools
summary: Desktop environment for downloading and running local language models and an optional
  API server.
vendor: Element Labs Inc.
website: https://lmstudio.ai/
updated: '2026-12-06'
updated_utc: '2026-12-06T21:15:19Z'
supported_os:
- name: Windows
  scope: Official desktop availability; executable evidence for this OS, if any, is stated separately.
  source: https://lmstudio.ai/download
  source_party: first-party
- name: macOS
  scope: Official desktop availability; executable evidence for this OS, if any, is stated separately.
  source: https://lmstudio.ai/download
  source_party: first-party
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/ai.lmstudio.lm-studio
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: LM Studio
      role: Main macOS application image in an observed 0.4.17-beta+2 crash report; confirm version and bundle identity
      source: https://github.com/lmstudio-ai/lmstudio-bug-tracker/issues/2062
      source_party: third-party
    paths:
    - value: /Applications/LM Studio.app/Contents/MacOS/LM Studio
      role: Main application executable path in the same 0.4.17-beta+2 Apple Silicon report
      source: https://github.com/lmstudio-ai/lmstudio-bug-tracker/issues/2062
      source_party: third-party
  Linux:
    processes:
    - value: lm-studio
      role: Reviewed Flathub launch process
      source: https://github.com/flathub/ai.lmstudio.lm-studio/blob/master/ai.lmstudio.lm-studio.yaml
      source_party: third-party
    - source_party: third-party
      value: zypak-wrapper
      role: Electron Flatpak wrapper in the launch chain; shared helper, context only
      source: https://github.com/flathub/ai.lmstudio.lm-studio/blob/master/ai.lmstudio.lm-studio.yaml
      detect: false
    paths:
    - value: /app/extra/lmstudio/lm-studio
      role: Reviewed Flathub launch executable image
      source: https://github.com/flathub/ai.lmstudio.lm-studio/blob/master/ai.lmstudio.lm-studio.yaml
      source_party: third-party
      detect: true
    - source_party: third-party
      value: /app/bin/lmstudio
      role: Flathub launcher script, not the native LM Studio image
      source: https://github.com/flathub/ai.lmstudio.lm-studio/blob/master/ai.lmstudio.lm-studio.yaml
      detect: false
    - source_party: third-party
      value: /app/extra/lmstudio/
      role: Unpacked vendor AppImage directory in this Flatpak
      source: https://github.com/flathub/ai.lmstudio.lm-studio/blob/master/ai.lmstudio.lm-studio.yaml
      detect: false
    - value: ~/.var/app/ai.lmstudio.lm-studio/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research:
- title: LM Studio before 0.4.22+1 Path Traversal via Model Downloader
  url: https://www.vulncheck.com/advisories/lm-studio-before-0.4.22-1-path-traversal-via-model-downloader
  published_utc: '2026-10-30'
  scope_note: VulnCheck CNA advisory for CVE-2026-119979; also indexed by NVD as a product mention.
    Reviewed Flatpak is 0.4.30-2.
- title: CVE-2026-119979 Detail
  url: https://nvd.nist.gov/vuln/detail/CVE-2026-119979
  published_utc: '2026-10-30'
  scope_note: NVD product-mention record for LM Studio model-downloader path traversal. Kept in
    research because the CVE table below uses a distinct direct-CNA-advisory evidence basis for
    ZDI-only IDs.
- title: (Pwn2Own) LM Studio JSON Schema Server-Side Request Forgery Information Disclosure Vulnerability
  url: https://www.zerodayinitiative.com/advisories/ZDI-26-1117/
  published_utc: '2026-11-24'
  scope_note: ZDI CNA advisory for CVE-2026-133989; fixed in 0.4.16; NVD ID lookup returned no
    record at review.
- title: (Pwn2Own) LM Studio JSON Schema Validation Error Message Information Disclosure Vulnerability
  url: https://www.zerodayinitiative.com/advisories/ZDI-26-1118/
  published_utc: '2026-11-24'
  scope_note: ZDI CNA advisory for CVE-2026-133991; fixed in 0.4.16; NVD ID lookup returned no
    record at review.
- title: (Pwn2Own) LM Studio Weak Credentials Authentication Bypass Vulnerability
  url: https://www.zerodayinitiative.com/advisories/ZDI-26-1119/
  published_utc: '2026-11-24'
  scope_note: ZDI CNA advisory for CVE-2026-133992; fixed in 0.4.16; NVD ID lookup returned no
    record at review.
- title: (Pwn2Own) LM Studio Plugin Sandbox Directory Traversal Arbitrary File Creation Vulnerability
  url: https://www.zerodayinitiative.com/advisories/ZDI-26-1120/
  published_utc: '2026-11-24'
  scope_note: ZDI CNA advisory for CVE-2026-133994; fixed in 0.4.16; NVD ID lookup returned no
    record at review.
- title: (Pwn2Own) LM Studio MCP Tool Schema Code Injection Remote Code Execution Vulnerability
  url: https://www.zerodayinitiative.com/advisories/ZDI-26-1121/
  published_utc: '2026-11-24'
  scope_note: ZDI CNA advisory for CVE-2026-133995; fixed in 0.4.16; NVD ID lookup returned no
    record at review.
---

# LM Studio

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=LM+Studio). No exact current NVD CPE was returned for the reviewed LM Studio product search; similar names and dependencies are excluded. NVD returned no exact LM Studio CPE. One six-month CVE is indexed as an NVD product mention; five additional product CVE IDs are currently supported by direct ZDI CNA advisories but absent from the NVD CVE API.

## Application brief

LM Studio is a desktop environment for discovering, downloading, and running local large language models, chatting with models or locally processed documents, and optionally exposing an OpenAI-compatible or LM Studio REST API server. It supports MCP integrations and independently downloaded model runtimes. The reviewed ai.lmstudio.lm-studio Flatpak is a redistribution of the proprietary vendor AppImage version 0.4.30-2, with separate x86-64 and ARM64 files pinned by SHA-256. Flathub command lmstudio is a script that execs zypak-wrapper /app/extra/lmstudio/lm-studio; the latter is the native LM Studio image to correlate. The manifest grants network, IPC, audio, graphics, and persistent .lmstudio data. Vendor downloads support Windows, macOS, and Linux, but this exact image path is for the Linux Flatpak. [Official product](https://lmstudio.ai/) (First party); [exact Flathub listing](https://flathub.org/apps/ai.lmstudio.lm-studio) (Third party).

## Operating system support

- **Windows:** Official desktop availability; executable evidence for this OS, if any, is stated separately. [Source](https://lmstudio.ai/download) (first-party).
- **macOS:** Official desktop availability; executable evidence for this OS, if any, is stated separately. [Source](https://lmstudio.ai/download) (first-party).
- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/ai.lmstudio.lm-studio) (third-party).

## Endpoint footprint

The reviewed [Flatpak manifest](https://github.com/flathub/ai.lmstudio.lm-studio/blob/master/ai.lmstudio.lm-studio.yaml) declares `lmstudio` as its launch command. The Linux process inventory includes `lm-studio`, with executable path `/app/extra/lmstudio/lm-studio`. The Flatpak per-app data and configuration root is `~/.var/app/ai.lmstudio.lm-studio/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths. A [macOS crash report for 0.4.17-beta+2](https://github.com/lmstudio-ai/lmstudio-bug-tracker/issues/2062) (Third party) identifies the `LM Studio` process at `/Applications/LM Studio.app/Contents/MacOS/LM Studio` with bundle identifier `ai.elementlabs.lmstudio`. This version-scoped observation is separate from the Linux Flatpak image and should be checked against the installed Mac build.

## Network telemetry

Core model inference, downloaded-model chat, document RAG, and a local server can [operate offline](https://lmstudio.ai/docs/app/offline). Discover/model search and downloads may contact huggingface.co and the chosen model repository; the app also checks for runtimes and updates, while the Flathub package obtains its vendor AppImage from installers.lmstudio.ai at packaging time. The [API server](https://lmstudio.ai/docs/developer/rest/quickstart) runs only when started and defaults to http://localhost:1234 without required authentication. [Serve on Local Network](https://lmstudio.ai/docs/developer/core/server/serve-on-network) or a non-loopback bind exposes it beyond localhost; API-token authentication is configurable. Optional MCP integrations can contact user-configured remote servers or invoke locally configured plugins. Correlate /app/extra/lmstudio/lm-studio and the ai.lmstudio.lm-studio Flatpak ID with model-download hosts, local listener and configured bind address, and MCP activity; huggingface.co traffic alone is not product proof.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **Element Labs, Inc.** [on the package listing](https://flathub.org/apps/ai.lmstudio.lm-studio) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

[Element Labs Inc.](https://elementlabs.ai/) says it builds LM Studio and is based in New York, United States. A [FirstMark company profile](https://jobs.firstmark.com/companies/lm-studio-2) dates the publisher to 2022; a [same-name New York foreign-corporation record](https://opengovny.com/corporation/6638276) registered in March 2022 matches the Brooklyn address and executive named in the [company SEC filing](https://www.sec.gov/Archives/edgar/data/2068417/000123191925000063/xslFormDX08/primary_doc.xml), while brand/product profiles sometimes give 2023. The LM Studio app and logo are Element Labs branding. Third-party macOS and Windows sample analyses name Element Labs Inc. as signer for their separate builds, with macOS Team ID D65G88RHWN; the reviewed Linux AppImage/Flatpak binary has no verified signing subject. [History source](https://jobs.firstmark.com/companies/lm-studio-2) (Third Party). [Flathub package and icon](https://flathub.org/apps/ai.lmstudio.lm-studio) (Third party).

## Analyst notes

The exact Flathub manifest has command lmstudio and an inline script exec zypak-wrapper /app/extra/lmstudio/lm-studio, with vendor AppImage 0.4.30-2 and SHA-256 pins. --persist=.lmstudio maps the app legacy data location into the Flatpak per-app home; do not treat a host ~/.lmstudio directory as proof of this package. NVD CPE keyword search for LM Studio returned zero; NVD product-keyword and exact-ID queries found CVE-2026-119979, while five November ZDI CVE IDs were absent from the NVD CVE API at review. NVD keyword also returns CVE-2026-61732 about Decepticon, which only mentions LM Studio as a model-provider example and is excluded. Five ZDI CNA advisories and one VulnCheck CNA advisory are the direct sources for the six table rows; NVD also indexes the VulnCheck-assigned CVE. [FirstMark](https://jobs.firstmark.com/companies/lm-studio-2) states the publisher was founded in 2022; the LM Studio product/brand appears in 2023, which should not replace the company year. Third-party samples report [macOS Developer ID Application: Element Labs Inc (D65G88RHWN)](https://desktopinsights.com/apps/lm-studio) on 0.4.28+2 and [Windows signer Element Labs Inc.](https://tria.ge/260310-zeczeagz5y/static1); neither is a certificate claim about the exact Linux Flatpak 0.4.30-2. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Review provenance and license of downloaded models and runtimes, model-file and plugin trust, local prompt/document retention, permitted corporate data, MCP tool permissions and remote servers, local API authentication and network binding, CORS, credentials, and update ownership for a proprietary AppImage redistributed through Flathub. Five ZDI Pwn2Own advisories dated 2026-11-24 describe pre-0.4.16 API/plugin weaknesses, including unauthenticated MCP schema code execution; a separate 2026-10-30 VulnCheck advisory describes a model-downloader traversal before 0.4.22+1. The reviewed Flatpak pins 0.4.30-2, later than those stated fix versions, but deployed revisions and runtime/plugin components must be verified. Require incident-reporting and data-handling terms from Element Labs. The Linux Flatpak code-signing certificate remains unestablished despite separate Windows and macOS sample signer observations.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**CNA advisory CVEs: at least 6.** The linked CNA advisories assign these CVE IDs in the 2026-06-06 through 2026-12-06 UTC publication window; checked 2026-12-06T20:37:50Z. NVD indexed 1 of 6 at review time. Scores and fixed versions come from the linked CNA advisories. Verify the installed version before treating an endpoint as vulnerable. This is a minimum observed list.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-133995](https://www.zerodayinitiative.com/advisories/ZDI-26-1121/) | 2026-11-24 | MCP tool schema processing can inject generated code and allow unauthenticated remote code execution in the service account context. [CNA advisory](https://www.zerodayinitiative.com/advisories/ZDI-26-1121/) | 9.8 (v3.0, CRITICAL) |
| [CVE-2026-133994](https://www.zerodayinitiative.com/advisories/ZDI-26-1120/) | 2026-11-24 | Plugin sandbox directory traversal can permit arbitrary file creation; the ZDI advisory says authentication is required. [CNA advisory](https://www.zerodayinitiative.com/advisories/ZDI-26-1120/) | 9.1 (v3.0, CRITICAL) |
| [CVE-2026-133992](https://www.zerodayinitiative.com/advisories/ZDI-26-1119/) | 2026-11-24 | Weak credentials in the CLI identity flow can permit authentication bypass. [CNA advisory](https://www.zerodayinitiative.com/advisories/ZDI-26-1119/) | 8.1 (v3.0, HIGH) |
| [CVE-2026-133991](https://www.zerodayinitiative.com/advisories/ZDI-26-1118/) | 2026-11-24 | JSON schema validation error messages can disclose sensitive information to a remote requester. [CNA advisory](https://www.zerodayinitiative.com/advisories/ZDI-26-1118/) | 5.9 (v3.0, MEDIUM) |
| [CVE-2026-133989](https://www.zerodayinitiative.com/advisories/ZDI-26-1117/) | 2026-11-24 | Unauthenticated JSON schema reference processing can cause server-side requests and disclose sensitive data. [CNA advisory](https://www.zerodayinitiative.com/advisories/ZDI-26-1117/) | 6.8 (v3.0, MEDIUM) |
| [CVE-2026-119979](https://www.vulncheck.com/advisories/lm-studio-before-0.4.22-1-path-traversal-via-model-downloader) | 2026-10-30 | LM Studio before 0.4.22+1 permits path traversal in its model downloader. A crafted model repository can write plugin files outside the models directory and run an attacker payload when launched. [CNA advisory](https://www.vulncheck.com/advisories/lm-studio-before-0.4.22-1-path-traversal-via-model-downloader) | 8.7 (v4.0, HIGH) |

## Threat intelligence and security research

- [LM Studio before 0.4.22+1 Path Traversal via Model Downloader](https://www.vulncheck.com/advisories/lm-studio-before-0.4.22-1-path-traversal-via-model-downloader) (2026-10-30 UTC): VulnCheck CNA advisory for CVE-2026-119979; also indexed by NVD as a product mention. Reviewed Flatpak is 0.4.30-2.
- [CVE-2026-119979 Detail](https://nvd.nist.gov/vuln/detail/CVE-2026-119979) (2026-10-30 UTC): NVD product-mention record for LM Studio model-downloader path traversal. Also listed in the CVE table through the direct VulnCheck CNA advisory; NVD independently indexes the same ID.
- [(Pwn2Own) LM Studio JSON Schema Server-Side Request Forgery Information Disclosure Vulnerability](https://www.zerodayinitiative.com/advisories/ZDI-26-1117/) (2026-11-24 UTC): ZDI CNA advisory for CVE-2026-133989; fixed in 0.4.16; NVD ID lookup returned no record at review.
- [(Pwn2Own) LM Studio JSON Schema Validation Error Message Information Disclosure Vulnerability](https://www.zerodayinitiative.com/advisories/ZDI-26-1118/) (2026-11-24 UTC): ZDI CNA advisory for CVE-2026-133991; fixed in 0.4.16; NVD ID lookup returned no record at review.
- [(Pwn2Own) LM Studio Weak Credentials Authentication Bypass Vulnerability](https://www.zerodayinitiative.com/advisories/ZDI-26-1119/) (2026-11-24 UTC): ZDI CNA advisory for CVE-2026-133992; fixed in 0.4.16; NVD ID lookup returned no record at review.
- [(Pwn2Own) LM Studio Plugin Sandbox Directory Traversal Arbitrary File Creation Vulnerability](https://www.zerodayinitiative.com/advisories/ZDI-26-1120/) (2026-11-24 UTC): ZDI CNA advisory for CVE-2026-133994; fixed in 0.4.16; NVD ID lookup returned no record at review.
- [(Pwn2Own) LM Studio MCP Tool Schema Code Injection Remote Code Execution Vulnerability](https://www.zerodayinitiative.com/advisories/ZDI-26-1121/) (2026-11-24 UTC): ZDI CNA advisory for CVE-2026-133995; fixed in 0.4.16; NVD ID lookup returned no record at review.

## Sources

- [LM Studio Flathub package and icon](https://flathub.org/apps/ai.lmstudio.lm-studio) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/ai.lmstudio.lm-studio/blob/master/ai.lmstudio.lm-studio.yaml) (Third party)
- [Product-specific executable mapping](https://github.com/flathub/ai.lmstudio.lm-studio/blob/master/ai.lmstudio.lm-studio.yaml) (Third Party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Platform availability](https://lmstudio.ai/download) (First party)
- [Publisher or project history](https://jobs.firstmark.com/companies/lm-studio-2) (Third Party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=LM+Studio) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
