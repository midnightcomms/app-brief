---
title: Cloudflare One Client (WARP)
slug: cloudflare-one-client
category: endpoint-security
summary: WARP-family client for encrypted traffic and DNS forwarding, device posture, and Cloudflare Zero Trust
  access.
vendor: Cloudflare
website: https://developers.cloudflare.com/cloudflare-one/team-and-resources/devices/cloudflare-one-client/
supported_os:
- name: Windows
  scope: WARP Windows service and GUI.
  source: https://developers.cloudflare.com/cloudflare-one/team-and-resources/devices/cloudflare-one-client/
  source_party: first-party
- name: macOS
  scope: WARP macOS daemon and GUI.
  source: https://developers.cloudflare.com/cloudflare-one/team-and-resources/devices/cloudflare-one-client/
  source_party: first-party
- name: Linux
  scope: WARP Linux daemon and taskbar app.
  source: https://developers.cloudflare.com/cloudflare-one/team-and-resources/devices/cloudflare-one-client/
  source_party: first-party
indicators:
  binaries:
  - value: warp-svc.exe
    role: Core Windows daemon
    source: https://developers.cloudflare.com/cloudflare-one/team-and-resources/devices/cloudflare-one-client/
    source_party: first-party
  - value: Cloudflare WARP.exe
    role: GUI
    source: https://developers.cloudflare.com/cloudflare-one/team-and-resources/devices/cloudflare-one-client/
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files\Cloudflare\Cloudflare WARP\warp-svc.exe
    role: Core Windows daemon
    source: https://developers.cloudflare.com/cloudflare-one/team-and-resources/devices/cloudflare-one-client/
    source_party: first-party
  - value: C:\Program Files\Cloudflare\Cloudflare WARP\Cloudflare WARP.exe
    role: GUI
    source: https://developers.cloudflare.com/cloudflare-one/team-and-resources/devices/cloudflare-one-client/
    source_party: first-party
    detect: false
  domains: []
  certificates: []
windows_process_path_guard: true
platform_indicators:
  macOS:
    processes:
    - value: CloudflareWARP
      role: Core Mac daemon
      source: https://developers.cloudflare.com/cloudflare-one/team-and-resources/devices/cloudflare-one-client/
      source_party: first-party
    - value: Cloudflare WARP
      role: GUI
      source: https://developers.cloudflare.com/cloudflare-one/team-and-resources/devices/cloudflare-one-client/
      source_party: first-party
      detect: false
    paths:
    - value: /Applications/Cloudflare WARP.app/Contents/Resources/CloudflareWARP
      role: Core Mac daemon
      source: https://developers.cloudflare.com/cloudflare-one/team-and-resources/devices/cloudflare-one-client/
      source_party: first-party
    - value: /Applications/Cloudflare WARP.app/Contents/MacOS/Cloudflare WARP
      role: GUI
      source: https://developers.cloudflare.com/cloudflare-one/team-and-resources/devices/cloudflare-one-client/
      source_party: first-party
      detect: false
  Linux:
    processes:
    - value: warp-svc
      role: Core Linux daemon
      source: https://developers.cloudflare.com/cloudflare-one/team-and-resources/devices/cloudflare-one-client/
      source_party: first-party
    - value: warp-taskbar
      role: Linux taskbar GUI
      source: https://developers.cloudflare.com/cloudflare-one/team-and-resources/devices/cloudflare-one-client/
      source_party: first-party
      detect: false
    paths:
    - value: /bin/warp-svc
      role: Core Linux daemon
      source: https://developers.cloudflare.com/cloudflare-one/team-and-resources/devices/cloudflare-one-client/
      source_party: first-party
    - value: /bin/warp-taskbar
      role: Linux taskbar GUI
      source: https://developers.cloudflare.com/cloudflare-one/team-and-resources/devices/cloudflare-one-client/
      source_party: first-party
      detect: false
recent_research: []
updated: '2026-12-22'
updated_utc: '2026-12-22T22:23:02Z'
---

# Cloudflare One Client (WARP)

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:cloudflare:warp:-:*:*:*:*:windows:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Cloudflare%20One%20Client%20%28WARP%29). This NVD WARP CPE is Windows-scoped and originates in older WARP version records. It does not automatically cover current Cloudflare One Client Mac/Linux releases or Cloudflare Gateway services.

## Application brief

Cloudflare One Client, formerly WARP, can run a traffic tunnel and encrypted DNS proxy, report device posture, and enforce Gateway or Access policy. Consumer WARP and corporate Zero Trust enrollment share this binary family, so they belong on one card; a process hit does not establish a managed tenant.

## Endpoint footprint

### Windows endpoint files

| Image or path | Role and detection scope | Evidence |
| --- | --- | --- |
| `C:\Program Files\Cloudflare\Cloudflare WARP\warp-svc.exe` | Core Windows daemon | [vendor](https://developers.cloudflare.com/cloudflare-one/team-and-resources/devices/cloudflare-one-client/) |
| `C:\Program Files\Cloudflare\Cloudflare WARP\Cloudflare WARP.exe` | GUI (context only) | [vendor](https://developers.cloudflare.com/cloudflare-one/team-and-resources/devices/cloudflare-one-client/) |

### macOS endpoint files

| Image or path | Role and detection scope | Evidence |
| --- | --- | --- |
| `/Applications/Cloudflare WARP.app/Contents/Resources/CloudflareWARP` | Core Mac daemon | [vendor](https://developers.cloudflare.com/cloudflare-one/team-and-resources/devices/cloudflare-one-client/) |
| `/Applications/Cloudflare WARP.app/Contents/MacOS/Cloudflare WARP` | GUI (context only) | [vendor](https://developers.cloudflare.com/cloudflare-one/team-and-resources/devices/cloudflare-one-client/) |

### Linux endpoint files

| Image or path | Role and detection scope | Evidence |
| --- | --- | --- |
| `/bin/warp-svc` | Core Linux daemon | [vendor](https://developers.cloudflare.com/cloudflare-one/team-and-resources/devices/cloudflare-one-client/) |
| `/bin/warp-taskbar` | Linux taskbar GUI (context only) | [vendor](https://developers.cloudflare.com/cloudflare-one/team-and-resources/devices/cloudflare-one-client/) |

## Network telemetry

The daemon can use WireGuard or MASQUE for traffic transport and DNS-over-HTTPS for DNS policy. Inspect the WARP daemon connection, its local configuration, operating mode, and organization enrollment. Cloudflare CDN browsing, a 1.1.1.1 DNS query, or the public WARP icon alone is not proof of enterprise policy.

## Signing certificates

No exact current platform code-signing subject or certificate fingerprint was established. Verify installed `warp-svc.exe` Authenticode, Mac Team ID, and Linux repository signatures before signer-only hunting.

## Company and iconography

[Cloudflare company history](https://www.cloudflare.com/our-story/) traces its start to 2009; its [SEC filing](https://www.sec.gov/Archives/edgar/data/1477333/000147733324000013/cloud-20231231.htm) records Delaware incorporation. The current Cloudflare/WARP icon is visible in the client UI; source brand art from the current publisher site.

## Analyst notes

Different client modes can provide traffic-plus-DNS, DNS-only, traffic-only, local proxy, or posture-only coverage. Confirm the actual mode and device profile before concluding traffic was inspected. The installed `warp-cli` is an on-demand CLI, not a persistent daemon.

## TPRM intake considerations

**Potential risk.** The client routes DNS and potentially all device traffic through a cloud security service and reports posture. Tenant configuration controls network access and can affect privacy and availability.

**Questions and evidence to request.** Request Zero Trust enrollment evidence, tunnel protocol and mode, split-tunnel rules, DNS and HTTP inspection settings, data region, posture fields, IdP/MFA controls, admin roles, retention, incident process, update policy, and offline behavior.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-22 through 2026-12-22 UTC and associated with the mapped CPE family; checked 2026-12-22T22:10:05Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

No product-specific security or malware research story was verified in the six-month review window. Recheck current advisories and incident research before treating this as exhaustive.
