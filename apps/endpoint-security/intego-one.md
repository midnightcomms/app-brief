---
title: Intego ONE
slug: intego-one
category: endpoint-security
summary: Mac-native security application family with antivirus and firewall; Advanced and Complete plans add cleaning and
  VPN.
vendor: Intego
website: https://www.intego.com/
updated: '2026-12-10'
updated_utc: '2026-12-10T16:03:37Z'
supported_os:
- name: macOS
  scope: Intego ONE 1.x Mac agent across Essential, Advanced and Complete subscriptions.
  source: https://integosupport.zendesk.com/hc/en-us/articles/53755786209563-Is-my-Intego-software-compatible-with-my-operating-system
  source_party: first-party
- name: iOS
  scope: Complete plan includes a separate iPhone VPN and security-check app; not a Mac antivirus daemon.
  source: https://integosupport.zendesk.com/hc/en-us/articles/54111250707483-What-s-the-Difference-Between-the-Intego-ONE-Plans
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
windows_process_path_guard: false
recent_research:
- title: AV-Comparatives Mac Security Test and Review 2026 includes Intego ONE Complete
  url: https://av-comparatives.org/tests/mac-security-test-review-2026/
  published_utc: '2026-06-17'
  scope_note: Independent Mac test covered the Complete plan; the antivirus daemon also exists in other ONE plans.
platform_indicators:
  macOS:
    processes:
    - value: com.intego.antimalware.engine
      role: Intego ONE resident antivirus daemon; first-party Activity Monitor guidance.
      source: https://integosupport.zendesk.com/hc/en-us/articles/53711752842139-What-is-a-Daemon
      source_party: first-party
      detect: true
    - value: com.intego.general.engine
      role: Intego ONE general daemon; secondary family context.
      source: https://integosupport.zendesk.com/hc/en-us/articles/53711752842139-What-is-a-Daemon
      source_party: first-party
      detect: true
    paths: []
---

# Intego ONE

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Intego%20ONE). Intego ONE is a newer Mac application family; no exact current ONE CPE was confirmed. Historical VirusBarrier X9 entries refer to a different agent.

## Application brief

[Intego’s current plan matrix](https://integosupport.zendesk.com/hc/en-us/articles/54111250707483-What-s-the-Difference-Between-the-Intego-ONE-Plans) shows a single Intego ONE Mac application with Essential, Advanced and Complete entitlements. Antivirus and firewall are in every plan; SmartClean appears in Advanced and Complete, and VPN/iPhone features in Complete. These are subscription tiers, not separate endpoint agents. AV-Comparatives tested ONE Complete on macOS in 2026.

## Endpoint footprint

[Intego’s October 2026 daemon guide](https://integosupport.zendesk.com/hc/en-us/articles/53711752842139-What-is-a-Daemon) tells administrators to inspect com.intego.antimalware.engine and com.intego.general.engine in Activity Monitor. It separately lists com.intego.cleaning.engine and com.intego.vpn.engine only when plan features are enabled. The generated Mac hunt targets the antivirus/general daemon pair. The same guide distinguishes old Intego X9 daemon integod; that name must not be substituted for Intego ONE. An exact ONE executable path was not established.

## Operating system support

[Current compatibility guidance](https://integosupport.zendesk.com/hc/en-us/articles/53755786209563-Is-my-Intego-software-compatible-with-my-operating-system) supports Intego ONE on macOS 12.4 and later; the Complete plan includes a separate iPhone app. It explicitly says ONE is unavailable for Windows. Intego Antivirus for Windows and Intego X9 are separate products; no Linux ONE agent was verified.

## Network telemetry

Intego ONE can communicate for definitions, cloud security and account licensing; its firewall may observe per-app traffic. Complete adds a VPN that changes egress paths. No hostname was verified as exclusive to the Mac antivirus daemon. Join process network events to the exact daemon identity and plan-enabled feature before interpreting flows.

## Signing certificates

The publisher’s current daemon guide does not provide a Team ID, Developer ID subject, certificate serial or fingerprint. The Intego corporate name is not a verified signer of the observed ONE daemon. Capture codesign details from the installed macOS bundle during local validation.

## Company and iconography

[Intego’s corporate history](https://www.intego.com/about-us) dates the Mac security company to 1997; [publisher career material](https://origin.intego.com/fr/node/6004) identifies its Paris office and French origin. Its current ONE identity uses the Intego wordmark and a colorful circular ONE motif. Verify present legal entity and any VPN operator/subprocessor for the contracted plan.

## Analyst notes

The antimalware daemon is evidence of Intego ONE protection, not Complete entitlement. To identify Complete, check subscription/account state and optional VPN daemon. Do not mix X9 VirusBarrier processes into ONE or turn iPhone subscription support into macOS endpoint evidence.

## TPRM intake considerations

Potential risk includes Full Disk Access, file scanning, firewall enforcement, optional cleanup/deletion and VPN routing. Request Mac system extension and permission list, malware sample policy, firewall and VPN logging, VPN jurisdiction, subscription roles/MFA, update signing, daemon tamper controls, data retention, incident notification and coexistence with corporate Mac EDR.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-10 through 2026-12-10 UTC; checked 2026-12-10T16:03:37Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [AV-Comparatives Mac Security Test and Review 2026 includes Intego ONE Complete](https://av-comparatives.org/tests/mac-security-test-review-2026/) — 2026-06-17; Independent Mac test covered the Complete plan; the antivirus daemon also exists in other ONE plans.

## Sources

- [Intego ONE plan matrix](https://integosupport.zendesk.com/hc/en-us/articles/54111250707483-What-s-the-Difference-Between-the-Intego-ONE-Plans) (First Party)
- [Intego ONE daemon names](https://integosupport.zendesk.com/hc/en-us/articles/53711752842139-What-is-a-Daemon) (First Party)
- [Intego ONE platform compatibility](https://integosupport.zendesk.com/hc/en-us/articles/53755786209563-Is-my-Intego-software-compatible-with-my-operating-system) (First Party)
- [Intego company history](https://www.intego.com/about-us) (First Party)
- [AV-Comparatives 2026 Mac test](https://av-comparatives.org/tests/mac-security-test-review-2026/) (Third Party)
