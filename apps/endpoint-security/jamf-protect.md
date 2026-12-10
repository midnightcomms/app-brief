---
title: Jamf Protect macOS Security Agent
slug: jamf-protect
category: endpoint-security
summary: Apple-native endpoint threat prevention, telemetry, and compliance agent for macOS.
vendor: Jamf
website: https://www.jamf.com/products/jamf-protect/
updated: '2026-12-10'
updated_utc: '2026-12-10T15:53:01Z'
supported_os:
- name: macOS
  scope: Native macOS Security agent; the broader Jamf Protect portfolio also has mobile capabilities, which are not this desktop package.
  source: https://learn.jamf.com/r/en-US/jamf-protect-documentation/Installation_Files
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains:
  - value: shared-jamf-jpt-generic-packages.s3.amazonaws.com
    role: Agent update package delivery across all regions; correlate with JamfProtect process or package
    source: https://learn.jamf.com/r/en-US/jamf-protect-documentation/Network_Communication_by_Region
    source_party: first-party
  - value: a3bwx220ks5p1x-ats.iot.us-east-1.amazonaws.com
    role: Virginia-region agent primary communication over TCP 443
    source: https://learn.jamf.com/r/en-US/jamf-protect-documentation/Network_Communication_by_Region
    source_party: first-party
  - value: a3bwx220ks5p1x-ats.iot.us-west-2.amazonaws.com
    role: Oregon-region agent primary communication over TCP 443
    source: https://learn.jamf.com/r/en-US/jamf-protect-documentation/Network_Communication_by_Region
    source_party: first-party
  - value: a3bwx220ks5p1x-ats.iot.eu-central-1.amazonaws.com
    role: Frankfurt-region agent primary communication over TCP 443
    source: https://learn.jamf.com/r/en-US/jamf-protect-documentation/Network_Communication_by_Region
    source_party: first-party
  - value: a3bwx220ks5p1x-ats.iot.eu-west-2.amazonaws.com
    role: London-region agent primary communication over TCP 443
    source: https://learn.jamf.com/r/en-US/jamf-protect-documentation/Network_Communication_by_Region
    source_party: first-party
  - value: a3bwx220ks5p1x-ats.iot.ap-southeast-2.amazonaws.com
    role: Sydney-region agent primary communication over TCP 443
    source: https://learn.jamf.com/r/en-US/jamf-protect-documentation/Network_Communication_by_Region
    source_party: first-party
  - value: a3bwx220ks5p1x-ats.iot.ap-northeast-1.amazonaws.com
    role: Tokyo-region agent primary communication over TCP 443
    source: https://learn.jamf.com/r/en-US/jamf-protect-documentation/Network_Communication_by_Region
    source_party: first-party
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: JamfProtect
      role: Publisher-named root launch daemon executable when system extension cannot run; also the bundled app image
      source: https://learn.jamf.com/r/en-US/jamf-protect-documentation/Jamf_Protect_Launch_Daemon
      source_party: first-party
    - value: com.jamf.protect.security-extension
      role: System extension component; bundle path and approval must be checked, process-name visibility can vary
      source: https://learn.jamf.com/r/en-US/jamf-protect-documentation/Installation_Files
      source_party: first-party
      detect: false
    paths:
    - value: /Applications/JamfProtect.app/Contents/MacOS/JamfProtect
      role: Exact application executable path shown in publisher's tamper-prevention evaluation
      source: https://learn.jamf.com/r/en-US/jamf-protect-evaluation-guide/Testing_Tamper_Prevention
      source_party: first-party
    - value: /Applications/JamfProtect.app/Contents/Library/SystemExtensions/com.jamf.protect.security-extension.systemextension/
      role: Bundled endpoint security extension; context for effective protection
      source: https://learn.jamf.com/r/en-US/jamf-protect-documentation/Installation_Files
      source_party: first-party
      detect: false
    - value: /Library/LaunchDaemons/com.jamf.protect.daemon.plist
      role: Fallback daemon unit installed only when the system extension is not enabled
      source: https://learn.jamf.com/r/en-US/jamf-protect-documentation/Installation_Files
      source_party: first-party
      detect: false
recent_research: []
---

# Jamf Protect macOS Security Agent

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Jamf%20Protect). No exact Jamf Protect macOS endpoint-agent CPE was returned in the reviewed NVD keyword search. Jamf Pro management software is a separate product and its CVEs must not be attributed to the Protect agent.

## Application brief

[Jamf Protect](https://www.jamf.com/products/jamf-protect/) uses Apple's Endpoint Security framework and native macOS facilities for malware prevention, behavioral rules, compliance checks, and endpoint telemetry. The [product's 2019 launch](https://www.jamf.com/resources/press-releases/jamf-launches-jamf-protect-enterprise-endpoint-protection-purpose-built-for-mac/) identifies on-device analysis and blocking as core functions. It is distinct from Jamf Pro, the device-management product, though an organization may deploy and configure Protect through Jamf Pro. The current Protect brand includes mobile and internet-content services; this card covers the **macOS Security agent** only.

## Operating system support

The [installed-file inventory](https://learn.jamf.com/r/en-US/jamf-protect-documentation/Installation_Files) documents a macOS app and bundled system extension. No native Windows or Linux Jamf Protect desktop agent was established for this package. The agent's protection and telemetry depend on an approved system extension, management plan, and current [macOS requirements](https://learn.jamf.com/r/en-US/jamf-protect-documentation/General_Requirements). Optional [network telemetry](https://learn.jamf.com/r/en-US/jamf-protect-documentation/Configuring_Network_Telemetry) requires macOS 26 or later, agent 8.14.0 or later, and a separate content-filter profile.

## Endpoint footprint

Jamf's [file inventory](https://learn.jamf.com/r/en-US/jamf-protect-documentation/Installation_Files) lists `/Applications/JamfProtect.app` and the `com.jamf.protect.security-extension` bundle. Its [tamper-prevention evaluation](https://learn.jamf.com/r/en-US/jamf-protect-evaluation-guide/Testing_Tamper_Prevention) displays the exact `/Applications/JamfProtect.app/Contents/MacOS/JamfProtect` image. When the system extension cannot run, a [fallback launch daemon](https://learn.jamf.com/r/en-US/jamf-protect-documentation/Jamf_Protect_Launch_Daemon) uses `JamfProtect` and `/Library/LaunchDaemons/com.jamf.protect.daemon.plist`; the unit is therefore **not** required for a healthy system-extension deployment. The generated path hunt uses the exact app executable. Verify installed package receipt, extension approval, plan assignment, and last Protect cloud check-in.

## Network telemetry

Jamf's [regional network table](https://learn.jamf.com/r/en-US/jamf-protect-documentation/Network_Communication_by_Region) lists distinct AWS IoT hostnames for primary agent communication on TCP 443 in Virginia, Oregon, Frankfurt, London, Sydney, and Tokyo. It also lists `shared-jamf-jpt-generic-packages.s3.amazonaws.com` for agent updates. Select the expected tenant region and tie a matching flow to `JamfProtect`, the device certificate, and the cloud enrollment; an AWS hostname or update download alone is not proof of active protection. The broad `jamf.com` registration domain is intentionally omitted from generated detections because it is also used by browsers and other Jamf products.

## Signing certificates

The [publisher's signing-ID documentation](https://learn.jamf.com/r/en-US/jamf-protect-documentation/Creating_an_Exception_Set) gives Jamf Team ID **483DWKW443** and example app ID `com.jamf.protect.daemon`. That is a first-party Apple developer identity observation, not a leaf certificate fingerprint for every current package. Confirm the deployed app and extension with macOS code-signing tools before creating a signer-only rule. No full certificate with serial, issuer, fingerprint, and expiry was published in the reviewed material.

## Company and iconography

Jamf's [company statement](https://www.jamf.com/resources/press-releases/jamf-named-in-incs-first-annual-best-led-companies-list/) dates its founding to **2002** at the University of Wisconsin–Eau Claire in the United States. The [2019 launch release](https://www.jamf.com/resources/press-releases/jamf-launches-jamf-protect-enterprise-endpoint-protection-purpose-built-for-mac/) dates the Protect product separately. The current [product page](https://www.jamf.com/products/jamf-protect/) shows the Jamf wordmark and Protect artwork; the icon is only visual context and does not establish a package signature or healthy agent state. Request the current legal entity and contracting region in vendor intake.

## Analyst notes

Avoid treating the fallback launch daemon's absence as a missing agent; the approved system extension is the preferred mode. Do not merge Jamf Pro's `/usr/local/jamf/bin/jamfAgent` into this product's detections. Check policy scope, event retention, telemetry destinations, prevention mode, extension permission, and version. A local process or bundle proves presence but does not prove prevention is enabled or alerts are reaching the organization.

## TPRM intake considerations

**Potential risk.** Protect can inspect process and file activity, block execution, quarantine files, and send security telemetry to regional cloud infrastructure or configured integrations. Content filtering and richer network logging require extra profiles and may expose browsing or network metadata. False-positive prevention rules can interrupt macOS workloads.

**Questions and evidence to request.** Confirm licensed modules and macOS version coverage; exact telemetry fields, data region, retention, and subprocessors; cloud authentication and analyst roles; alert and quarantine workflows; prevention-rule testing and rollback; update and extension approval; tenant isolation; vulnerability disclosure and incident notification; assurance reports; and offboarding. Obtain a current signed package, Team ID, system-extension state, and sample policy/alert routing from a managed Mac.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T15:53:01Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No product-specific malware or vulnerability research published in the six-month window was verified as affecting this macOS Protect agent. Research **authored by Jamf** about other macOS threats is not evidence that Jamf Protect itself was compromised or vulnerable. Review current [Protect documentation](https://learn.jamf.com/r/en-US/jamf-protect-documentation/General_Requirements) and security advisories during a live intake.

## Sources

- [Jamf Protect product](https://www.jamf.com/products/jamf-protect/) (First party; functions and iconography)
- [Files installed by Protect](https://learn.jamf.com/r/en-US/jamf-protect-documentation/Installation_Files) (First party; app, extension, conditional daemon)
- [Protect launch daemon](https://learn.jamf.com/r/en-US/jamf-protect-documentation/Jamf_Protect_Launch_Daemon) (First party; fallback process name)
- [Tamper-prevention evaluation](https://learn.jamf.com/r/en-US/jamf-protect-evaluation-guide/Testing_Tamper_Prevention) (First party; exact native image path)
- [Regional agent communication](https://learn.jamf.com/r/en-US/jamf-protect-documentation/Network_Communication_by_Region) (First party; exact regional network hosts)
- [Jamf signing ID guidance](https://learn.jamf.com/r/en-US/jamf-protect-documentation/Creating_an_Exception_Set) (First party; Team ID and app ID)
- [Jamf founding statement](https://www.jamf.com/resources/press-releases/jamf-named-in-incs-first-annual-best-led-companies-list/) (First party; 2002 U.S. origin)
- [Jamf Protect launch](https://www.jamf.com/resources/press-releases/jamf-launches-jamf-protect-enterprise-endpoint-protection-purpose-built-for-mac/) (First party; product launch)
- [NVD Jamf Protect CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Jamf%20Protect) (Third party; no exact CPE at review)
