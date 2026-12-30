---
title: TickTick
slug: ticktick
category: productivity
summary: Appest's task, calendar, habit, reminder, and collaboration client for macOS.
vendor: Appest Limited
website: https://ticktick.com/
updated: '2026-12-29'
updated_utc: '2026-12-29T23:47:30Z'
supported_os:
- name: macOS
  scope: Mac App Store desktop item 966085870 and bundle com.TickTick.task.mac; direct-download and mobile editions require separate version and channel checks.
  source: https://apps.apple.com/us/app/ticktick-to-do-list-calendar/id966085870?mt=12
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: TickTick
      role: Mac application image from a crash report that explicitly records App Store ID 966085870; require the observed full path.
      source: https://www.reddit.com/r/ticktick/comments/qcn649/
      source_party: third-party
      image_path_guard: /Applications/TickTick.app/Contents/MacOS/TickTick
    paths:
    - value: /Applications/TickTick.app/Contents/MacOS/TickTick
      role: Full macOS image path in the exact-ID crash report; image version 4.0.21 is historical.
      source: https://www.reddit.com/r/ticktick/comments/qcn649/
      source_party: third-party
      detect: false
recent_research: []
---

# TickTick

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=TickTick). No product-and-macOS-specific CPE was established for Mac App Store item 966085870. Recent TickTick Android advisories do not establish a vulnerability of the macOS client.

## Application brief

[TickTick](https://ticktick.com/about?language=en_US) combines task capture, recurring reminders, calendars, habits, focus timers, notes, and shared lists. The [Mac App Store item 966085870](https://apps.apple.com/us/app/ticktick-to-do-list-calendar/id966085870?mt=12) also advertises attachments, keyboard shortcuts, AI assistance, and an MCP integration. Because the app can contain business plans, meeting details, shared task comments, and uploaded files, presence and data-handling reviews should cover both the local client and its synchronized account.

## Operating system support

The reviewed chart entry is for **macOS**. The vendor also offers other platforms, but this brief's process and path evidence applies only to a Mac application associated with App Store ID 966085870. A vendor-download package should be checked for receipt, bundle ID, and version before assigning it to the ranked Store item.

## Endpoint footprint

A [Mac crash report shared by a user](https://www.reddit.com/r/ticktick/comments/qcn649/) records process `TickTick`, image `/Applications/TickTick.app/Contents/MacOS/TickTick`, bundle `com.TickTick.task.mac`, and **App Item ID 966085870**. It is a 2021 version 4.0.21 observation, so the path-guarded hunt is a positive historical signature rather than a complete inventory test for current versions. A [separate Mac software inventory](https://fleetdm.com/software-catalog/ticktick-darwin) identifies the app bundle and group-container family as contextual data. Confirm the current path and App Store receipt on each endpoint.

## Network telemetry

Account sync, shared lists, calendar integrations, attachments, and optional AI functions can produce network traffic. No fixed product-exclusive hostname was verified for the ranked Mac package. DNS or HTTPS to an Appest or identity provider domain alone is not proof of local installation; correlate with the guarded process, package receipt, and user account activity.

## Signing certificates

The Mac App Store lists **Appest Limited** as developer. The historical crash report does not establish a current Mac App Store signing leaf, serial, or fingerprint. Collect current code-signing metadata from the installed bundle before using a signer predicate.

## Company and iconography

[TickTick's terms](https://ticktick.com/tos?language=en_us) name **Appest** as the provider. A [third-party publisher directory](https://apptail.io/developer/appest-OXg) dates the company to **2012** and places it in **China**; this should be treated as publisher-directory intelligence, not a certificate or legal-entity verification. The yellow checkmark artwork on the vendor site and App Store card is a visual aid only.

## Analyst notes

Use the full Mac image path to avoid treating an unrelated `TickTick` string as installation. Check whether synchronized tasks, attachment uploads, calendar connections, AI functions, and MCP access are approved. The [2026 Android CVE-2026-11319](https://nvd.nist.gov/vuln/detail/CVE-2026-11319) describes an Android `ShareReceiveActivity`; that activity does not identify a macOS weakness.

## TPRM intake considerations

**Potential risk.** Task titles, comments, attachments, calendars, and collaboration can expose internal project information to a cloud service or to external invitees. AI and MCP features may widen which content external tools can read or act on.

**Questions and evidence to request.** Confirm account ownership, data residency, encryption, retention and deletion, calendar permission scope, attachment limits, external sharing controls, AI and MCP data handling, audit exports, SSO or MFA options, vulnerability response, incident notification, and Mac update cadence. Test offboarding and removal of synchronized data from lost devices.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-29 through 2026-12-29 UTC; checked 2026-12-29T23:42:06Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month security story was verified as assessing Mac App Store item 966085870. The Android advisory above is documented as a platform-scope exclusion, not a macOS finding.

## Sources

- [TickTick Mac App Store item](https://apps.apple.com/us/app/ticktick-to-do-list-calendar/id966085870?mt=12) (Third-party platform; exact identity, macOS features, developer, icon; GET reviewed 2026-12-29 UTC)
- [TickTick about page](https://ticktick.com/about?language=en_US) (First party; product capabilities and history; GET reviewed 2026-12-29 UTC)
- [TickTick terms](https://ticktick.com/tos?language=en_us) (First party; Appest provider relationship; GET reviewed 2026-12-29 UTC)
- [Mac crash report with App Item ID](https://www.reddit.com/r/ticktick/comments/qcn649/) (Third party; 2021 exact App Store ID, bundle ID, process and full image; GET reviewed 2026-12-29 UTC)
- [TickTick Mac software inventory](https://fleetdm.com/software-catalog/ticktick-darwin) (Third party; app bundle and historical user data paths; GET reviewed 2026-12-29 UTC)
- [Appest publisher directory](https://apptail.io/developer/appest-OXg) (Third party; company date and country; GET reviewed 2026-12-29 UTC)
- [NVD CVE-2026-11319](https://nvd.nist.gov/vuln/detail/CVE-2026-11319) (Third-party vulnerability database; Android scope exclusion; GET reviewed 2026-12-29 UTC)
