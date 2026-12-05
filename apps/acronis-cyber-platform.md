---
title: Acronis Cyber Platform
slug: acronis-cyber-platform
category: rmm
summary: Cloud cyber protection and endpoint management platform with Acronis Windows agents.
vendor: Acronis
website: https://www.acronis.com/en-us/products/cloud/cyber-protect/
updated: '2026-12-05'
indicators:
  binaries:
    - value: aakore.exe
      role: Agent communication component
      source: https://care.acronis.com/s/article/Acronis-Cyber-Protect-Cloud-Windows-services-and-processes?language=en_US
    - value: adp-agent.exe
      role: Cyber Protect agent component
      source: https://care.acronis.com/s/article/Acronis-Cyber-Protect-Cloud-Windows-services-and-processes?language=en_US
  paths:
    - value: C:\Program Files\BackupClient\
      role: Documented default installation directory; configurable
      source: https://dl.acronis.com/u/pdf/CyberProtectionService_userguide_en-US.pdf
  domains:
    - value: dl.managed-protection.com
      role: Agent download service
      detect: false
      source: https://care.acronis.com/s/article/47189-Acronis-Cyber-Protect-Cloud-access-ports-and-hostnames?language=en_US
    - value: cloud.acronis.com
      role: Cloud portal, not a stable agent endpoint
      detect: false
      source: https://care.acronis.com/s/article/47189-Acronis-Cyber-Protect-Cloud-access-ports-and-hostnames?language=en_US
---

# Acronis Cyber Platform

## Application brief

Acronis Cyber Platform combines endpoint protection, backup, and managed service capabilities. Its [Cyber Protect Cloud agent documentation](https://care.acronis.com/s/article/Acronis-Cyber-Protect-Cloud-Windows-services-and-processes?language=en_US) identifies several Windows services and processes. The product also appears in RMM comparisons, though deployments may use only some platform modules.

## Endpoint footprint

The documented agent components include `aakore.exe` and `adp-agent.exe`. The [user guide](https://dl.acronis.com/u/pdf/CyberProtectionService_userguide_en-US.pdf) gives `C:\Program Files\BackupClient\` as a default installation directory; administrators can change it. `mms.exe` occurs in other Acronis products and is intentionally omitted from automatic attribution.

## Network telemetry

The [Acronis port and host reference](https://care.acronis.com/s/article/47189-Acronis-Cyber-Protect-Cloud-access-ports-and-hostnames?language=en_US) includes regional and role-specific hosts. `dl.managed-protection.com` is a download service and `cloud.acronis.com` is a portal, so neither is treated as a reliable agent connection indicator here. Use tenant and data-center-specific host information when building a network hunt.

## Signing certificates

The cited documentation does not support a fixed signer identity or serial for these binaries. Use the generated signing KQL to inspect `DeviceFileCertificateInfo` for the local file hash and validate certificate trust and issuer.

## Company and iconography

The software publisher is Acronis, which describes itself as a [Swiss technology company founded in Singapore](https://www.acronis.com/en/company/). Its [brand guide](https://logo.acronis.com/typo/) distinguishes the logotype from the logomark; this catalog does not redistribute either asset. Acronis has rebranded parts of its cloud portfolio, so match the installed components as well as the marketing name.

## Analyst notes

The generated process and path searches are inventory leads. Confirm the licensed product, installed modules, service configuration, and signer before deciding whether the agent is expected.
