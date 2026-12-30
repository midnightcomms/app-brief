---
title: ngrok Agent
slug: ngrok
category: networking
summary: Outbound TLS tunnel agent that exposes selected local or private services through ngrok HTTP, TLS, or TCP endpoints.
vendor: ngrok, Inc.
website: https://ngrok.com/
updated: '2026-12-29'
updated_utc: '2026-12-29T23:50:32Z'
supported_os:
- name: Windows
  scope: Microsoft Store item 9MVS1J51GMK6 is the ngrok.ngrok package; this brief's Windows detector is scoped to that Store package rather than standalone ZIP or WinGet community packages.
  source: https://displaycatalog.mp.microsoft.com/v7.0/products/9MVS1J51GMK6?market=US&languages=en-US
  source_party: third-party
- name: macOS
  scope: Official native agent distribution exists; no reviewed macOS executable path is asserted by this Store-focused brief.
  source: https://ngrok.com/download/mac-os
  source_party: first-party
- name: Linux
  scope: Official native agent distribution exists; no reviewed Linux package path is asserted by this Store-focused brief.
  source: https://ngrok.com/download/linux
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: ngrok.exe
    role: Official Windows agent image; require the exact ngrok.ngrok Store package prefix to avoid conflating portable and unrelated copies
    source: https://ngrok.com/docs/faq/is-ngrok-a-virus
    source_party: first-party
  paths:
  - value: C:\Program Files\WindowsApps\ngrok.ngrok_
    role: Version-independent prefix observed for the ranked Microsoft Store package; verify current version and installed image
    source: https://qcai.kr/host-ai-service-on-local-pc-using-fastapi-ngrok/
    source_party: third-party
  domains:
  - value: connect.ngrok-agent.com
    role: Default agent control connection on TCP 443; attribute with a guarded agent process because custom Connect URLs are supported
    source: https://ngrok.com/docs/gateway/agent/connect-url
    source_party: first-party
  certificates: []
recent_research:
- title: Blocking every tunnel blocks the wrong people
  url: https://ngrok.com/blog/suspend-the-abuser
  published_utc: '2026-12-16'
  scope_note: ngrok describes abuse of its tunnel service, including 2026 RAT and C2 staging, and its account-linked detection and suspension controls; this does not establish that a given ngrok agent installation is malicious.
---

# ngrok Agent

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=ngrok). The live NVD CPE keyword search returned no exact official ngrok Agent CPE. npm wrappers and similarly named tunneling alternatives are separate products.

## Application brief

[ngrok](https://ngrok.com/docs/gateway/agent/index) is an outbound tunnel agent. It connects a local service to ngrok's cloud gateway, which can expose HTTP(S), TLS, or TCP endpoints and apply gateway policy without opening an inbound firewall port on the agent host. The CLI agent differs from embedded agent SDKs, Kubernetes operators, reverse SSH agents, and the ngrok cloud service. The ranked [Windows Store item 9MVS1J51GMK6](https://www.microsoft.com/en-us/p/ngrok/9mvs1j51gmk6) is the Windows package in scope here. [ngrok announced](https://ngrok.com/blog/ngrok-microsoft-store) the Store channel in 2025 and distinguishes it from separately packaged Scoop and community WinGet builds.

## Operating system support

The vendor offers native [Windows](https://ngrok.com/download/windows), [macOS](https://ngrok.com/download/mac-os), and [Linux](https://ngrok.com/download/linux) agents. This detector covers the ranked Windows Store package. A portable ZIP, another package manager, an SDK embedded in another process, or a Mac/Linux agent requires its own path and package assessment.

## Endpoint footprint

The vendor's [incident-identification FAQ](https://ngrok.com/docs/faq/is-ngrok-a-virus) explicitly names `ngrok.exe` as the Windows Task Manager image. Microsoft's [exact Store catalog record](https://displaycatalog.mp.microsoft.com/v7.0/products/9MVS1J51GMK6?market=US&languages=en-US) identifies the `ngrok.ngrok_1g87z0zv29zzc` package family. An independent [Windows user deployment guide](https://qcai.kr/host-ai-service-on-local-pc-using-fastapi-ngrok/) records a versioned installation under `C:\Program Files\WindowsApps\ngrok.ngrok_3.39.8.0_x64__1g87z0zv29zzc`. The generated process selector requires the `ngrok.ngrok_` package prefix. This is a historical path observation and a version-independent package guard; validate the installed Store version and executable signature before attributing a device. The [agent configuration guide](https://ngrok.com/docs/gateway/agent/config) lists `%LocalAppData%\ngrok\ngrok.yml` as the Windows default configuration location; that user-data path is context for investigation, not a presence detector.

The macOS edition has a separate installation channel. A current Mac executable image and path were not established in this review, so the generated endpoint detections do not assert macOS presence.

## Network telemetry

The [agent Connect URL documentation](https://ngrok.com/docs/gateway/agent/connect-url) identifies `connect.ngrok-agent.com:443` as the default control endpoint and explicitly permits a custom hostname. The agent creates an outbound, persistent TLS connection to the gateway; application traffic may return over that connection. A tunnel's public endpoint can use customer-owned domains or ngrok-assigned names, so public-URL DNS is not an installed-agent indicator. Correlate the destination with the guarded `ngrok.exe` image, account, tunnel configuration, exposed local port, parent process, and approved use case. A DNS hit alone cannot distinguish a running agent from browsing an ngrok-hosted site.

## Signing certificates

The exact Store item names **ngrok** as publisher, and [ngrok states](https://ngrok.com/blog/suspend-the-abuser) that Windows releases use Authenticode signing. Those statements do not establish a current leaf certificate subject, serial, or fingerprint for the installed Store image. Inspect the local MSIX/AppX package signature and `ngrok.exe` Authenticode chain; no signer-only detection is emitted.

## Company and iconography

The [ngrok careers page](https://ngrok.com/careers) says Alan Shreve founded the company in **2015** and that its headquarters are in San Francisco, **United States**. The open-source ngrok project began in 2013, a separate milestone documented on the [company history page](https://ngrok.com/about). The official [brand guide](https://ngrok.com/brand) offers a lowercase ngrok wordmark and a compact lettermark used for icons and avatars. Branding helps analysts identify the product listing but is not a strong binary authenticity check.

## Analyst notes

The same legitimate tunneling capability can serve development webhooks, vendor support, remote administration, or unauthorized exposure of an internal service. First establish who owns the account and exposed endpoint, whether the connection was expected, and what listener is forwarded. Do not infer maliciousness from the tool name or destination alone. The vendor [describes abuse response](https://ngrok.com/blog/suspend-the-abuser) that ties tunnel addresses to accounts; investigate a suspicious public URL with a precise timestamp because shared infrastructure and recycled addresses can obscure attribution.

## TPRM intake considerations

**Potential risk.** A tunnel can expose an internal web app, API, SSH, RDP, or other service to external clients while bypassing ordinary inbound network controls. Configuration and authtokens can grant persistent access; misconfigured endpoint authentication, broad policies, or unreviewed traffic capture can expose sensitive data.

**Questions and evidence to request.** Identify the account owner, use case, allowed service and port, endpoint domain, approved agent hosts, token scope and rotation, authentication and traffic policies, organizational billing, log and traffic-inspector retention, data residency, incident response, abuse-report handling, and offboarding. Confirm whether security policy requires a custom Connect URL, enterprise account, proxy inspection exception, and approval for public endpoints.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-29 through 2026-12-29 UTC; checked 2026-12-29T23:46:00Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [Blocking every tunnel blocks the wrong people](https://ngrok.com/blog/suspend-the-abuser) (2026-12-16, first party): ngrok discusses 2026 abuse of its service for RAT/C2 infrastructure, the limits of hostname-only blocking, and account-based suspension. The story is about service abuse, not a vulnerability in the Windows Store client.

## Sources

- [Exact Microsoft Store catalog item 9MVS1J51GMK6](https://displaycatalog.mp.microsoft.com/v7.0/products/9MVS1J51GMK6?market=US&languages=en-US) (Third party; exact Windows package identity; reviewed 2026-12-29 UTC)
- [ngrok Microsoft Store release announcement](https://ngrok.com/blog/ngrok-microsoft-store) (First party; Store distribution; reviewed 2026-12-29 UTC)
- [ngrok executable and incident-identification FAQ](https://ngrok.com/docs/faq/is-ngrok-a-virus) (First party; Windows process; reviewed 2026-12-29 UTC)
- [Observed ngrok WindowsApps path](https://qcai.kr/host-ai-service-on-local-pc-using-fastapi-ngrok/) (Third party; historical Store package path; reviewed 2026-12-29 UTC)
- [Agent Connect URL documentation](https://ngrok.com/docs/gateway/agent/connect-url) (First party; default control endpoint; reviewed 2026-12-29 UTC)
- [ngrok company history and founding](https://ngrok.com/careers) (First party; company facts; reviewed 2026-12-29 UTC)
- [ngrok security and abuse analysis](https://ngrok.com/blog/suspend-the-abuser) (First party; dated service-abuse research; reviewed 2026-12-29 UTC)
