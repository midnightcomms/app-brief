---
title: TeamViewer
slug: teamviewer
category: rmm
summary: Remote access and endpoint management platform with a persistent Windows service.
vendor: TeamViewer
website: https://www.teamviewer.com/
updated: '2026-12-05'
indicators:
  binaries:
    - value: TeamViewer.exe
      role: Windows client
      source: https://dl.teamviewer.com/docs/en/TeamViewer_Tensor_SetupGuide_ScriptSolution.pdf
    - value: TeamViewer_Service.exe
      role: Windows service
      source: https://static.teamviewer.com/resources/2022/05/Remote-Management-User-Guide_v11-01-2205.pdf
  paths:
    - value: C:\Program Files (x86)\TeamViewer\
      role: Documented Windows service installation directory
      source: https://static.teamviewer.com/resources/2022/05/Remote-Management-User-Guide_v11-01-2205.pdf
  domains:
    - value: '*.teamviewer.com'
      role: TeamViewer network infrastructure; broad vendor domain
      source: https://www.teamviewer.com/en-us/global/support/knowledge-base/teamviewer-remote/troubleshooting/ports-used-by-teamviewer/
---

# TeamViewer

## Application brief

TeamViewer provides remote access, support, and endpoint management. It may be deployed as a full client, host, or managed endpoint service. An installed service can be legitimate even when no interactive session is active.

## Endpoint footprint

The [official setup guide](https://dl.teamviewer.com/docs/en/TeamViewer_Tensor_SetupGuide_ScriptSolution.pdf) names `TeamViewer.exe` and `TeamViewer_Service.exe`. A [remote management guide](https://static.teamviewer.com/resources/2022/05/Remote-Management-User-Guide_v11-01-2205.pdf) shows the Windows service under `C:\Program Files (x86)\TeamViewer\`. The path can vary by architecture and installation type.

## Network telemetry

TeamViewer's [port guidance](https://www.teamviewer.com/en-us/global/support/knowledge-base/teamviewer-remote/troubleshooting/ports-used-by-teamviewer/) lists `master*.teamviewer.com` and `router*.teamviewer.com`, with 5938 as a preferred port and 443 as a fallback. The generated query uses a broad `*.teamviewer.com` match scoped to the documented process names. Review the exact host and port before attributing traffic to a remote session.

## Signing certificates

No stable signer subject or certificate serial is asserted. The downloadable signing KQL joins process SHA1 with Defender's certificate table to show observed signer and trust details.

## Company and iconography

The publisher is TeamViewer. Its [legal imprint](https://www.teamviewer.com/en/legal/imprint/) lists Göppingen, Germany, as its headquarters. The [official site](https://www.teamviewer.com/) carries the current wordmark and product iconography. This catalog links to it without republishing a potentially outdated logo.

## Analyst notes

Confirm the deployment owner and management tenant. Examine service install time and session records before treating a presence or network hit as suspicious.
