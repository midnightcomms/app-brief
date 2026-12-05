---
title: NinjaOne
slug: ninjaone
category: rmm
summary: Endpoint management and remote support platform with a Windows RMM agent.
vendor: NinjaOne
website: https://www.ninjaone.com/
updated: '2026-12-05'
indicators:
  binaries:
    - value: NinjaRMMAgent.exe
      role: Windows endpoint agent
      source: https://www.ninjaone.com/docs/patch-management/patch-caching-software-deployment/
    - value: NinjaRMMAgentPatcher.exe
      role: Agent patching component
      source: https://www.ninjaone.com/docs/patch-management/patch-caching-software-deployment/
  paths:
    - value: C:\Program Files (x86)\NinjaOne\
      role: Documented Windows install directory
      source: https://www.ninjaone.com/docs/patch-management/patch-caching-software-deployment/
  domains:
    - value: app.ninjarmm.com
      role: Administrative console, not verified agent traffic
      detect: false
      source: https://www.ninjaone.com/docs/getting-started/users-and-permissions/ninjaone-platform-connecting-to-endpoints-as-an-end-user/
---

# NinjaOne

## Application brief

NinjaOne provides endpoint and patch management, monitoring, automation, and remote support. Its agent is expected on managed devices. A process hit is an **application presence lead**, not evidence of unauthorized use.

## Endpoint footprint

The [vendor's patch caching guidance](https://www.ninjaone.com/docs/patch-management/patch-caching-software-deployment/) documents `NinjaRMMAgent.exe`, `NinjaRMMAgentPatcher.exe`, and a Windows installation under `C:\Program Files (x86)\NinjaOne\`. `C:\ProgramData\NinjaRMMAgent\` is also used for agent data. Check both locations during local triage; the generated path hunt focuses on the executable install directory.

## Network telemetry

The [console documentation](https://www.ninjaone.com/docs/getting-started/users-and-permissions/ninjaone-platform-connecting-to-endpoints-as-an-end-user/) lists `app.ninjarmm.com` and regional console hosts. These are **console addresses**; they are excluded from automatic agent network detections until endpoint communication is independently documented. Search DNS, proxy, and `DeviceNetworkEvents` manually when investigating a specific tenant.

## Signing certificates

A stable signer subject or certificate thumbprint was not established from the cited vendor material. The signing KQL download joins agent process SHA1 to `DeviceFileCertificateInfo` and returns signer, issuer, trust, and serial for review. Treat a signer value found in your tenant as an observed value, not a global constant.

## Company and iconography

The publisher and product brand are NinjaOne. The company lists [Austin, Texas, as its headquarters](https://www.ninjaone.com/faq/). Use the [official site](https://www.ninjaone.com/) and [brand guide](https://www.ninjaone.com/wp-content/uploads/2022/12/NinjaOne-Brand-Guide-Final-11.08.22.pdf) for the wordmark, colors, and logo usage. This catalog links to those sources instead of redistributing an icon.

## Analyst notes

Correlate process names with installation path, signer, parent process, deployment window, and the organization's approved RMM inventory. Filenames alone can be renamed or imitated.
