---
title: Minecraft Education
slug: minecraft-education
category: gaming
summary: Classroom edition of Minecraft for lesson worlds, collaborative building, and teacher-managed learning activities.
vendor: Microsoft
website: https://education.minecraft.net/
updated: '2026-12-07'
updated_utc: '2026-12-07T02:50:15Z'
windows_process_path_guard: true
supported_os:
- name: Windows
  scope: Microsoft Store package 9NBLGGH4R2R6; the separate website installer can have a different install path.
  source: https://edusupport.minecraft.net/hc/en-us/articles/13106858087956-Windows-Installation-Guide
  source_party: first-party
- name: macOS
  scope: Native Mac client; the observed bundle spelling can vary by release and deployment route.
  source: https://edusupport.minecraft.net/hc/en-us/articles/360047556591-System-Requirements
  source_party: first-party
indicators:
  binaries:
  - value: Minecraft.Windows.exe
    role: Store package executable observed in a product-specific crash report; require package path because consumer Bedrock can use the same name
    source: https://edusupport.minecraft.net/hc/en-us/community/posts/32326658692116-Minecraft-Education-is-crashing-on-multiple-users-devices
    source_party: third-party
  - value: Minecraft.AdalServer.exe
    role: Login helper named by the publisher; context only because its Store package path was not verified
    source: https://edusupport.minecraft.net/hc/en-us/articles/360047118992-FAQ-IT-Admin-Guide
    source_party: first-party
    detect: false
  paths:
  - value: C:\Program Files\WindowsApps\Microsoft.MinecraftEducationEdition_
    role: Version-independent Store package prefix containing the observed Minecraft.Windows.exe; correlate package family
    source: https://edusupport.minecraft.net/hc/en-us/community/posts/32326658692116-Minecraft-Education-is-crashing-on-multiple-users-devices
    source_party: third-party
  domains:
  - value: login.minecrafteduservices.com
    role: Education edition login service; network lead alone does not prove installation
    source: https://edusupport.minecraft.net/hc/en-us/articles/360047118992-FAQ-IT-Admin-Guide
    source_party: first-party
  - value: discovery.minecrafteduservices.com
    role: Education edition service discovery
    source: https://edusupport.minecraft.net/hc/en-us/articles/360047118992-FAQ-IT-Admin-Guide
    source_party: first-party
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: minecraft-edu
      role: Mac executable seen in a Minecraft Education crash report; verify current bundle and signature
      source: https://edusupport.minecraft.net/hc/en-us/community/posts/31566823670804-install-on-Mac
      source_party: third-party
    paths:
    - value: /Applications/minecraft-edu.app/Contents/MacOS/minecraft-edu
      role: Full Mac executable path in a user crash report; release-specific spelling
      source: https://edusupport.minecraft.net/hc/en-us/community/posts/31566823670804-install-on-Mac
      source_party: third-party
recent_research: []
---

# Minecraft Education

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Minecraft%20Education). No exact NVD CPE was verified for the Minecraft Education Store package. Minecraft Java Edition and consumer Bedrock Edition identities are different products and must not be inherited by this education client.

## Application brief

[Minecraft Education](https://education.minecraft.net/) provides classroom worlds, lessons, collaborative play, and teacher controls. Its account and multiplayer features make it different from consumer Bedrock or Java Edition. The [Windows installation guide](https://edusupport.minecraft.net/hc/en-us/articles/13106858087956-Windows-Installation-Guide) describes both Store and website distribution; this brief identifies the **Store ID 9NBLGGH4R2R6** package. The website installer must be assessed separately before applying this path selector.

## Endpoint footprint

A [product support crash report](https://edusupport.minecraft.net/hc/en-us/community/posts/32326658692116-Minecraft-Education-is-crashing-on-multiple-users-devices) (Third party user content on the publisher's support site) records `Minecraft.Windows.exe` at `C:\Program Files\WindowsApps\Microsoft.MinecraftEducationEdition_1.21.600.0_x64__8wekyb3d8bbwe\minecraft.windows.exe`. The version-independent WindowsApps prefix above is used with a process-path guard because the filename alone is shared with consumer Minecraft. The [publisher's reinstall guide](https://edusupport.minecraft.net/hc/en-us/articles/360047118832-Clean-Reinstall-Minecraft-Education-on-PC) separately identifies `%LOCALAPPDATA%\Packages\Microsoft.MinecraftEducationEdition_8wekyb3d8bbwe\LocalState\games\com.mojang\minecraftWorlds` as world data; this user directory is not an executable selector.

On macOS, a [Mac crash report](https://edusupport.minecraft.net/hc/en-us/community/posts/31566823670804-install-on-Mac) observes `minecraft-edu` under `/Applications/minecraft-edu.app/Contents/MacOS/`. A [current Homebrew cask record](https://formulae.brew.sh/cask/minecraft-education) uses the display bundle name `Minecraft Education.app`, so verify the actual installed bundle and executable before a Mac hunt. The Mac observation is independent of the Windows Store chart identity.

## Operating system support

The [system requirements](https://edusupport.minecraft.net/hc/en-us/articles/360047556591-System-Requirements) cover Windows and macOS desktop clients, plus Chromebook and mobile editions. This brief's executable selectors cover the Windows Store package and an observed Mac build. Mobile and Chromebook package indicators are outside this card.

## Network telemetry

The [publisher's IT admin guide](https://edusupport.minecraft.net/hc/en-us/articles/360047118992-FAQ-IT-Admin-Guide) lists `login.minecrafteduservices.com` and `discovery.minecrafteduservices.com` among required education service destinations. These names are service-contact leads, not proof of local installation. Correlate DNS or proxy records with the guarded Store process, signed package, account sign-in, and classroom activity. Multiplayer and identity flows can involve additional Microsoft and Minecraft infrastructure that should not be treated as product-specific installation indicators.

## Signing certificates

The Store package family has Microsoft publisher context, but no current leaf Authenticode subject, issuer, or fingerprint was verified for `Minecraft.Windows.exe`. Validate the installed AppX package signature and binary chain locally; the package family and Microsoft account traffic alone are insufficient for signer attribution.

## Company and iconography

[Microsoft's company facts](https://news.microsoft.com/facts-about-microsoft/) identify its 1975 founding in the United States. The [Minecraft Education site](https://education.minecraft.net/) and [Store listing](https://www.microsoft.com/en-us/p/minecraft-education/9nblggh4r2r6) provide current product branding: block-based Minecraft imagery with Education naming. The product is offered through Microsoft education licensing; an intake should record the tenant and contracting entity used by the school or organization.

## Analyst notes

Confirm Store ID **9NBLGGH4R2R6**, package family `Microsoft.MinecraftEducationEdition_8wekyb3d8bbwe`, process path, version, and signature together. A saved world directory can persist after uninstall and does not prove the app is running. `Minecraft.Windows.exe` without the package prefix can refer to consumer Minecraft.

## TPRM intake considerations

**Potential risk.** Teacher and student identities, lesson worlds, chat/multiplayer interactions, and user-created content can contain personal or school-sensitive data. Classroom collaboration may expose content beyond a single device; a local app footprint does not reveal sharing configuration.

**Questions and evidence to request.** Identify tenant ownership, age group, account and license provisioning, multiplayer policy, world backup/export and deletion, retention and data region, administrative roles, incident notice, and allowed service endpoints. Review how worlds are transferred between devices and who can restore or inspect them.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-05 through 2026-12-05 UTC; checked 2026-12-05T22:59:43Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific security or malware research published in the reviewed six-month window was verified for this Store package. Consumer Minecraft research must not be attributed to Minecraft Education without product evidence.

## Sources

- [Minecraft Education product site](https://education.minecraft.net/) (First party)
- [Windows installation guide](https://edusupport.minecraft.net/hc/en-us/articles/13106858087956-Windows-Installation-Guide) (First party)
- [System requirements](https://edusupport.minecraft.net/hc/en-us/articles/360047556591-System-Requirements) (First party)
- [IT admin guide and service destinations](https://edusupport.minecraft.net/hc/en-us/articles/360047118992-FAQ-IT-Admin-Guide) (First party)
- [Windows Store package process crash report](https://edusupport.minecraft.net/hc/en-us/community/posts/32326658692116-Minecraft-Education-is-crashing-on-multiple-users-devices) (Third party user content)
- [Mac process crash report](https://edusupport.minecraft.net/hc/en-us/community/posts/31566823670804-install-on-Mac) (Third party user content)
- [World data and package family](https://edusupport.minecraft.net/hc/en-us/articles/360047118832-Clean-Reinstall-Minecraft-Education-on-PC) (First party)
- [Microsoft company facts](https://news.microsoft.com/facts-about-microsoft/) (First party)
