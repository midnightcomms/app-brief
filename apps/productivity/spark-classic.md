---
title: Spark Classic – Email App
slug: spark-classic
category: productivity
summary: Readdle's legacy native Mac email client with smart inbox, scheduling, snooze, and shared inbox workflows.
vendor: Readdle Technologies Limited
website: https://sparkmailapp.com/
updated: '2026-12-10'
updated_utc: '2026-12-10T14:11:34Z'
supported_os:
- name: macOS
  scope: Exact Mac App Store item 1176895641, legacy Spark Classic; separate from newer Spark Desktop.
  source: https://apps.apple.com/us/app/spark-classic-email-app/id1176895641
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: Spark
      role: Legacy Spark Classic Mac process in crash report identifying App Item ID 1176895641
      source: https://discourse.igniterealtime.org/t/spark-crashing-help/42125
      source_party: third-party
    paths:
    - value: /Applications/Spark.app/Contents/MacOS/Spark
      role: Historical executable path tied to exact App Store ID; confirm current installed bundle
      source: https://discourse.igniterealtime.org/t/spark-crashing-help/42125
      source_party: third-party
recent_research: []
---

# Spark Classic – Email App

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Spark%20Classic%20Readdle). Exact Spark Classic Mac edition CPE not established; newer Spark Desktop and Ignite Realtime Spark excluded.

## Application brief

[Spark Classic](https://apps.apple.com/us/app/spark-classic-email-app/id1176895641) is Readdle's original native macOS email client. It presents a smart inbox, snooze and send-later workflows, team discussion and shared inbox features, and integrations with productivity apps. Apple explicitly says this Mac App Store item is the older edition and new features since 2022 have gone to a **separate** Spark application. The ranked App Store identity is `1176895641`; the newer Spark Desktop client and its bundle must be treated separately.

## Endpoint footprint

An [installed-app crash report](https://discourse.igniterealtime.org/t/spark-crashing-help/42125) contains, in the same record, `Process: Spark`, `/Applications/Spark.app/Contents/MacOS/Spark`, bundle ID `com.readdle.smartemail-Mac`, and **App Item ID 1176895641**. A separate [2018 Mac metadata dump](https://www.alfredforum.com/topic/11026-spotlightalfred-no-longer-finding-apps/) also pairs this App Store ID with `/Applications/Spark.app` and the same bundle ID. These observations are historical; verify the current installed version, path, and bundle ID before treating a hit as exact Classic. [Publisher support](https://support.readdle.com/spark/troubleshooting/how-to-clean-install-spark-for-mac) documents `~/Library/Group Containers/3L68KQB4HG.group.com.readdle.smartemail/` as Spark Classic account data; do not use it as an executable rule. Spark Desktop has a different bundle identity.

## Network telemetry

The client connects to configured email providers and Readdle collaboration/synchronization services; exact destinations depend on tenant and account. No stable Classic-only hostname was verified. Correlate the guarded Mac image with account, provider, OAuth scope, mail flow, and tenant audit records. Mail-provider DNS alone cannot distinguish Classic from other clients.

## Signing certificates

The App Store listing names Readdle Technologies Limited as developer. The observed crash report and metadata identify bundle and App Store receipt, but neither establishes a current Developer ID subject, Team ID, or leaf certificate fingerprint. Verify the installed bundle signature and receipt before signer-based policy.

## Company and iconography

[Readdle's company page](https://readdle.com/about) says it was founded in **2007** in **Ukraine**. It describes a global productivity-software company and lists Spark among its core products. The [Classic App Store page](https://apps.apple.com/us/app/spark-classic-email-app/id1176895641) displays Readdle's Spark icon and names the legal developer. The icon helps visual identification but cannot distinguish installed Classic from a different Spark package without the App Store ID or bundle ID.

## Analyst notes

An image hit does not prove mailbox content was read, retained, or exported. Confirm Mac App Store item ID, bundle ID, email account, team features, local cache, and approved provider. Historical endpoint reports must be checked against the deployed build.

## TPRM intake considerations

**Potential risk.** Spark Classic can access full email content, contacts, attachments, shared inboxes, and delegated team workflows. Readdle features may process metadata or content outside the email provider; exact data flows depend on enabled features. The edition is legacy, so update and support commitments need explicit review.

**Questions and evidence to request.** Confirm edition and lifecycle, mailbox and OAuth scopes, Readdle-hosted processing and subprocessors, residency, encryption, retention, team access controls, audit logs, attachment handling, incident notice, patch cadence, and revocation/offboarding of email tokens and local caches. Require a current installed signature and App Store receipt baseline.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T13:57:00Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific Spark Classic malware or security research article in the reviewed six-month window was verified. Mail phishing received in Spark is not automatically a Spark client vulnerability.

## Sources

- [Classic Mac App Store listing](https://apps.apple.com/us/app/spark-classic-email-app/id1176895641) (Third party; exact ID, legacy edition, publisher)
- [Historical exact-ID crash report](https://discourse.igniterealtime.org/t/spark-crashing-help/42125) (Third party; process, executable, bundle, App Item ID)
- [Mac package metadata report](https://www.alfredforum.com/topic/11026-spotlightalfred-no-longer-finding-apps/) (Third party; App Store ID and bundle)
- [Readdle Classic local-data guide](https://support.readdle.com/spark/troubleshooting/how-to-clean-install-spark-for-mac) (First party; account container)
- [Readdle company history](https://readdle.com/about) (First party; founding year and country)
