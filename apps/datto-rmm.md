---
title: Datto RMM
slug: datto-rmm
category: rmm
summary: Cloud remote monitoring and management platform with CentraStage Windows agent components.
vendor: Datto, a Kaseya company
website: https://www.datto.com/products/rmm/
updated: '2026-12-05'
indicators:
  binaries:
    - value: CagService.exe
      role: Windows agent service
      source: https://rmm.datto.com/help/en/Content/1INTRODUCTION/Requirements/AllowListRequirements.htm
    - value: AEMAgent.exe
      role: Windows agent component
      source: https://rmm.datto.com/help/en/Content/1INTRODUCTION/Requirements/AllowListRequirements.htm
  paths:
    - value: C:\Program Files (x86)\CentraStage\
      role: Service install directory
      source: https://rmm.datto.com/help/en/Content/1INTRODUCTION/Requirements/AllowListRequirements.htm
    - value: C:\ProgramData\CentraStage\AEMAgent\
      role: Agent data and component directory
      source: https://rmm.datto.com/help/en/Content/1INTRODUCTION/Requirements/AllowListRequirements.htm
  domains:
    - value: '*.centrastage.net'
      role: Regional RMM service domain
      source: https://rmm.datto.com/help/en/Content/1INTRODUCTION/Requirements/AllowListRequirements.htm
    - value: '*.rmm.datto.com'
      role: RMM service domain
      source: https://rmm.datto.com/help/en/Content/1INTRODUCTION/Requirements/AllowListRequirements.htm
---

# Datto RMM

## Application brief

Datto RMM manages, monitors, patches, and supports endpoints through a cloud console and installed agent. The Datto brand is part of [Kaseya](https://www.kaseya.com/). The original CentraStage name remains visible in Windows paths and service components.

## Endpoint footprint

The [Datto allowlist requirements](https://rmm.datto.com/help/en/Content/1INTRODUCTION/Requirements/AllowListRequirements.htm) identify `CagService.exe` under `C:\Program Files (x86)\CentraStage\` and `AEMAgent.exe` under `C:\ProgramData\CentraStage\AEMAgent\`. These are the basis of the process and path templates. Versioned components and tenant-specific installations may add more files.

## Network telemetry

The same [official requirements](https://rmm.datto.com/help/en/Content/1INTRODUCTION/Requirements/AllowListRequirements.htm) list `*.centrastage.net` and `*.rmm.datto.com` as service domains. The generated network hunt scopes matches to documented agent filenames, and the DNS Sigma rule is deliberately broader because generic DNS logs do not always identify a process.

## Signing certificates

No durable signer subject or certificate serial is pinned in this profile. The signing KQL retrieves Defender's observed certificate data for matched process hashes. Validate the value and certificate chain before turning it into a fixed allowlist.

## Company and iconography

Datto's [product page](https://www.datto.com/products/rmm/) provides the current Datto RMM branding and iconography. [Kaseya completed its acquisition in 2022](https://www.datto.com/news/press-releases/kaseya-closes-acquisition-of-datto-with-promise-to-boost-innovation-and-lower-prices/); Datto remains a brand within that company. This page describes the mark and links to its owner instead of copying a logo into the repository.

## Analyst notes

Compare the service installation, process tree, signer, tenant, and remote support activity with authorized administration records. A CentraStage path can persist through product rebranding.
