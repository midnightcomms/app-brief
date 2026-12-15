---
title: Microsoft Edge
slug: microsoft-edge
category: browsers
summary: Microsoft browser with managed profiles, extensions, synchronization, and enterprise policy controls.
vendor: Microsoft
website: https://www.microsoft.com/edge
updated: '2026-12-15'
updated_utc: '2026-12-15T20:19:36Z'
supported_os:
- name: Windows
  scope: Desktop browser; feature and version support follow the linked vendor requirements.
  source: https://learn.microsoft.com/en-us/deployedge/microsoft-edge-supported-operating-systems
- name: macOS
  scope: Desktop browser; feature and version support follow the linked vendor requirements.
  source: https://learn.microsoft.com/en-us/deployedge/microsoft-edge-supported-operating-systems
- name: Linux
  scope: Desktop browser; feature and version support follow the linked vendor requirements.
  source: https://learn.microsoft.com/en-us/deployedge/microsoft-edge-supported-operating-systems
- name: Android
  scope: Mobile browser; feature and version support follow the linked vendor requirements.
  source: https://learn.microsoft.com/en-us/deployedge/microsoft-edge-supported-operating-systems
- name: iOS
  scope: Mobile browser; feature and version support follow the linked vendor requirements.
  source: https://learn.microsoft.com/en-us/deployedge/microsoft-edge-supported-operating-systems
indicators:
  binaries:
  - value: msedge.exe
    role: Windows application process
    source: https://learn.microsoft.com/en-us/troubleshoot/microsoft-edge/performance/edge-crashes-fails-to-launch
  paths:
  - value: C:\Program Files (x86)\Microsoft\Edge\Application\
    role: Documented Windows application directory
    source: https://learn.microsoft.com/en-us/troubleshoot/microsoft-edge/performance/edge-crashes-fails-to-launch
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: Microsoft Edge
      role: Stable-channel Edge browser executable on macOS
      source: https://learn.microsoft.com/en-us/microsoft-edge/devtools/overview
      source_party: first-party
    paths:
    - value: /Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge
      role: Documented stable-channel macOS executable; Beta, Dev, and Canary use different names
      source: https://learn.microsoft.com/en-us/microsoft-edge/devtools/overview
      source_party: first-party
  Linux:
    processes:
    - value: msedge
      role: Edge executable observed in the Flathub package
      source: https://github.com/flatpak/flatpak/issues/5443
      source_party: third-party
    paths:
    - value: /app/extra/msedge
      role: Edge executable path observed for the Flathub package
      source: https://github.com/flatpak/flatpak/issues/5443
      source_party: third-party
recent_research:
- title: 'Chromium CVE-2026-113271: Use after free'
  url: https://msrc.microsoft.com/en-US/security-guidance/advisory/CVE-2026-113271
  published_utc: '2026-10-23'
  scope_note: Microsoft documents a Chromium vulnerability consumed by Edge and says Edge 156.0.4314.42 is no longer vulnerable.
---

# Microsoft Edge

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:microsoft:edge_chromium:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Microsoft+Edge). The Edge Chromium family reflects the current browser; legacy Edge and Edge Update are excluded.

## Application brief

[Microsoft Edge](https://www.microsoft.com/edge) is microsoft browser with managed profiles, extensions, synchronization, and enterprise policy controls. It can integrate with Microsoft accounts and Microsoft 365 while handling authentication and web content in the endpoint process. Features and OS support can vary by package and plan; see the support table below.

## Endpoint footprint

The linked technical source identifies `msedge.exe` on Windows. [Review the source](https://learn.microsoft.com/en-us/troubleshoot/microsoft-edge/performance/edge-crashes-fails-to-launch) alongside the observed file hash and signer. The documented Windows directory is `C:\Program Files (x86)\Microsoft\Edge\Application\`. A custom or versioned installation may differ. The generated searches are presence leads; a filename can be copied or renamed.

On macOS, [Microsoft's Edge DevTools guide](https://learn.microsoft.com/en-us/microsoft-edge/devtools/overview) launches the stable browser at `/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge`, so the scoped process image is `Microsoft Edge`. Preview channels have separate app and executable names; do not attribute them from the stable-channel path.

The [stable Flathub manifest](https://github.com/flathub/com.microsoft.Edge/blob/dac189abaa355c99b7acb6d81574b529933dfad0/com.microsoft.Edge.yaml) (Third party) identifies the `com.microsoft.Edge` package and `edge` launcher; its [extra-data script](https://github.com/flathub/com.microsoft.Edge/blob/dac189abaa355c99b7acb6d81574b529933dfad0/apply_extra.sh) extracts the Edge DEB into the sandbox. A [Flatpak user report](https://github.com/flatpak/flatpak/issues/5443) observes `msedge` at `/app/extra/msedge`. Distinguish the launcher from the executable and confirm the app ID and version.

## Network telemetry

No stable, process-specific service destination was established in the reviewed sources for this profile. The catalog does not turn a homepage or broad vendor domain into an endpoint network indicator. For an investigation, correlate `DeviceNetworkEvents` with the observed process, tenant configuration, proxy logs, and the vendor's current network requirements.

## Signing certificates

No current certificate subject, serial, and fingerprint were verified for the Windows binary from the selected sources. The signing KQL joins observed process hashes to Defender's certificate table; validate the actual signature and trust chain before using it for policy.

## Company and iconography

The product is published under the **Microsoft** brand. The [official product site](https://www.microsoft.com/edge) is the reference for current company and product iconography. Confirm the contracting legal entity, subsidiaries, and any reseller relationship during intake; this catalog does not redistribute the logo.

## Analyst notes

Confirm the installation owner, package version, path, signer, user, and deployment date. Process-name presence alone does not establish unauthorized use or prove the connected account belongs to the organization.

## TPRM intake considerations

**Potential risk.** Uncontrolled extensions or profile synchronization can expose work sessions and browsing data. Assess the actual configuration and access scope before assigning a control rating.

**Questions and evidence to request.**

- Identify the purchased edition, deployment method, administrator or operator roles, devices in scope, and any third-party access. Obtain configuration evidence for SSO, MFA, least privilege, and audit logging where the product supports them.
- Map the data processed: Browser profile data, account tokens, passwords, history, and extensions. Specify region, retention, deletion, cross-border transfers, and subprocessors; review the DPA if the service is externally hosted.
- Confirm update channel, patch cadence, application or plugin controls, vulnerability disclosure, incident notification, and recovery commitments applicable to this product.
- Test log export and endpoint removal. Define offboarding for accounts, tokens, local software, cached data, and externally stored content.

## CVEs published in the past six months

**NVD count for mapped CPE: 101.** CVEs published from 2026-06-15 through 2026-12-15 UTC and associated with the mapped CPE family; checked 2026-12-15T20:09:59Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-122518](https://nvd.nist.gov/vuln/detail/CVE-2026-122518) | 2026-11-10 | Out-of-bounds read in Microsoft Edge (Chromium-based) allows an unauthorized attacker to disclose information over a network. | 6.5 (v3.1, MEDIUM) |
| [CVE-2026-69446](https://nvd.nist.gov/vuln/detail/CVE-2026-69446) | 2026-10-30 | Incorrect authorization in Microsoft Edge (Chromium-based) allows an authorized attacker to elevate privileges locally. | 4.4 (v3.1, MEDIUM) |
| [CVE-2026-96203](https://nvd.nist.gov/vuln/detail/CVE-2026-96203) | 2026-10-29 | Use after free in Microsoft Edge (Chromium-based) allows an unauthorized attacker to elevate privileges over a network. | 8.8 (v3.1, HIGH) |
| [CVE-2026-96199](https://nvd.nist.gov/vuln/detail/CVE-2026-96199) | 2026-10-29 | Heap-based buffer overflow in Microsoft Edge (Chromium-based) allows an unauthorized attacker to execute code over a network. | 8.8 (v3.1, HIGH) |
| [CVE-2026-96198](https://nvd.nist.gov/vuln/detail/CVE-2026-96198) | 2026-10-29 | Heap-based buffer overflow in Microsoft Edge (Chromium-based) allows an unauthorized attacker to execute code over a network. | 8.8 (v3.1, HIGH) |
| [CVE-2026-96196](https://nvd.nist.gov/vuln/detail/CVE-2026-96196) | 2026-10-29 | Incomplete list of disallowed inputs in Microsoft Edge (Chromium-based) allows an unauthorized attacker to bypass a security feature over a network. | 8.8 (v3.1, HIGH) |
| [CVE-2026-96187](https://nvd.nist.gov/vuln/detail/CVE-2026-96187) | 2026-10-29 | Access of resource using incompatible type ('type confusion') in Microsoft Edge (Chromium-based) allows an unauthorized attacker to disclose information over a network. | 7.4 (v3.1, HIGH) |
| [CVE-2026-88090](https://nvd.nist.gov/vuln/detail/CVE-2026-88090) | 2026-10-29 | Access of resource using incompatible type ('type confusion') in Microsoft Edge (Chromium-based) allows an unauthorized attacker to elevate privileges over a network. | 5.4 (v3.1, MEDIUM) |
| [CVE-2026-88078](https://nvd.nist.gov/vuln/detail/CVE-2026-88078) | 2026-10-29 | Improper verification of cryptographic signature in Microsoft Edge (Chromium-based) allows an unauthorized attacker to perform spoofing over a network. | 4.3 (v3.1, MEDIUM) |
| [CVE-2026-88077](https://nvd.nist.gov/vuln/detail/CVE-2026-88077) | 2026-10-29 | Integer overflow or wraparound in Microsoft Edge (Chromium-based) allows an unauthorized attacker to elevate privileges over a network. | 8.8 (v3.1, HIGH) |
| [CVE-2026-85899](https://nvd.nist.gov/vuln/detail/CVE-2026-85899) | 2026-10-29 | Use after free in Microsoft Edge (Chromium-based) allows an authorized attacker to elevate privileges over a network. | 8.1 (v3.1, HIGH) |
| [CVE-2026-85897](https://nvd.nist.gov/vuln/detail/CVE-2026-85897) | 2026-10-29 | Heap-based buffer overflow in Microsoft Edge (Chromium-based) allows an unauthorized attacker to execute code over a network. | 8.8 (v3.1, HIGH) |
| [CVE-2026-85890](https://nvd.nist.gov/vuln/detail/CVE-2026-85890) | 2026-10-29 | Double free in Microsoft Edge (Chromium-based) allows an unauthorized attacker to execute code over a network. | 8.8 (v3.1, HIGH) |
| [CVE-2026-20942](https://nvd.nist.gov/vuln/detail/CVE-2026-20942) | 2026-10-29 | Improper restriction of rendered ui layers or frames in Microsoft Edge (Chromium-based) allows an unauthorized attacker to perform spoofing over a network. | 4.3 (v3.1, MEDIUM) |
| [CVE-2026-85898](https://nvd.nist.gov/vuln/detail/CVE-2026-85898) | 2026-10-27 | Access of resource using incompatible type ('type confusion') in Microsoft Edge (Chromium-based) allows an unauthorized attacker to execute code over a network. | 8.8 (v3.1, HIGH) |
| [CVE-2026-83831](https://nvd.nist.gov/vuln/detail/CVE-2026-83831) | 2026-10-27 | Double free in Microsoft Edge (Chromium-based) allows an unauthorized attacker to execute code over a network. | 8.8 (v3.1, HIGH) |
| [CVE-2026-62765](https://nvd.nist.gov/vuln/detail/CVE-2026-62765) | 2026-10-27 | Access of resource using incompatible type ('type confusion') in Microsoft Edge (Chromium-based) allows an unauthorized attacker to execute code over a network. | 8.1 (v3.1, HIGH) |
| [CVE-2026-96202](https://nvd.nist.gov/vuln/detail/CVE-2026-96202) | 2026-10-13 | Heap-based buffer overflow in Windows Raw Image Extension allows an unauthorized attacker to execute code over a network. | 8.8 (v3.1, HIGH) |
| [CVE-2026-88094](https://nvd.nist.gov/vuln/detail/CVE-2026-88094) | 2026-10-13 | Improper neutralization of special elements in output used by a downstream component ('injection') in Azure Storage Library allows an authorized attacker to elevate privileges over a network. | 8.1 (v3.1, HIGH) |
| [CVE-2026-88097](https://nvd.nist.gov/vuln/detail/CVE-2026-88097) | 2026-09-18 | Use after free in Microsoft Edge (Chromium-based) allows an unauthorized attacker to elevate privileges locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-85893](https://nvd.nist.gov/vuln/detail/CVE-2026-85893) | 2026-09-15 | Use after free in Microsoft Edge (Chromium-based) allows an unauthorized attacker to elevate privileges over a network. | 8.8 (v3.1, HIGH) |
| [CVE-2026-69486](https://nvd.nist.gov/vuln/detail/CVE-2026-69486) | 2026-09-15 | Heap-based buffer overflow in Microsoft Edge (Chromium-based) allows an unauthorized attacker to execute code over a network. | 8.8 (v3.1, HIGH) |
| [CVE-2026-85892](https://nvd.nist.gov/vuln/detail/CVE-2026-85892) | 2026-09-14 | Concurrent execution using shared resource with improper synchronization ('race condition') in Microsoft Edge (Chromium-based) allows an authorized attacker to elevate privileges locally. | 7.8 (v3.1, HIGH) |
| [CVE-2026-77490](https://nvd.nist.gov/vuln/detail/CVE-2026-77490) | 2026-09-11 | Improper neutralization of input during web page generation ('cross-site scripting') in Microsoft Edge (Chromium-based) allows an unauthorized attacker to perform spoofing over a network. | 6.1 (v3.1, MEDIUM) |
| [CVE-2026-70341](https://nvd.nist.gov/vuln/detail/CVE-2026-70341) | 2026-09-11 | Use after free in Microsoft Edge (Chromium-based) allows an authorized attacker to execute code over a network. | 8.8 (v3.1, HIGH) |
| [CVE-2026-72984](https://nvd.nist.gov/vuln/detail/CVE-2026-72984) | 2026-08-28 | Access of resource using incompatible type ('type confusion') in Microsoft Edge (Chromium-based) allows an unauthorized attacker to execute code over a network. | 8.8 (v3.1, HIGH) |
| [CVE-2026-70331](https://nvd.nist.gov/vuln/detail/CVE-2026-70331) | 2026-08-28 | Improper neutralization of input used for llm prompting in Microsoft Edge for iOS allows an unauthorized attacker to perform spoofing over a network. | 5.4 (v3.1, MEDIUM) |
| [CVE-2026-70309](https://nvd.nist.gov/vuln/detail/CVE-2026-70309) | 2026-08-28 | Origin validation error in Microsoft Edge (Chromium-based) allows an unauthorized attacker to bypass a security feature over a network. | 5.4 (v3.1, MEDIUM) |
| [CVE-2026-66798](https://nvd.nist.gov/vuln/detail/CVE-2026-66798) | 2026-08-28 | Use after free in Microsoft Edge (Chromium-based) allows an unauthorized attacker to execute code over a network. | 4.3 (v3.1, MEDIUM) |
| [CVE-2026-66324](https://nvd.nist.gov/vuln/detail/CVE-2026-66324) | 2026-08-28 | External control of file name or path in Microsoft Edge (Chromium-based) allows an unauthorized attacker to perform spoofing over a network. | 6.5 (v3.1, MEDIUM) |
| [CVE-2026-66323](https://nvd.nist.gov/vuln/detail/CVE-2026-66323) | 2026-08-28 | Improper neutralization of parameter/argument delimiters in Microsoft Edge (Chromium-based) allows an unauthorized attacker to execute code over a network. | 5.4 (v3.1, MEDIUM) |
| [CVE-2026-62904](https://nvd.nist.gov/vuln/detail/CVE-2026-62904) | 2026-08-28 | Incorrect authorization in Microsoft Edge (Chromium-based) allows an unauthorized attacker to disclose information over a network. | 5.4 (v3.1, MEDIUM) |
| [CVE-2026-58616](https://nvd.nist.gov/vuln/detail/CVE-2026-58616) | 2026-08-28 | Concurrent execution using shared resource with improper synchronization ('race condition') in Copilot Chat (Microsoft Edge) allows an authorized attacker to disclose information over a network. | 3.0 (v3.1, LOW) |
| [CVE-2026-72970](https://nvd.nist.gov/vuln/detail/CVE-2026-72970) | 2026-08-14 | Heap-based buffer overflow in Microsoft Edge (Chromium-based) allows an unauthorized attacker to execute code over a network. | 8.3 (v3.1, HIGH) |
| [CVE-2026-70339](https://nvd.nist.gov/vuln/detail/CVE-2026-70339) | 2026-08-11 | Access of resource using incompatible type ('type confusion') in Microsoft Edge (Chromium-based) allows an unauthorized attacker to execute code over a network. | 5.4 (v3.1, MEDIUM) |
| [CVE-2026-66326](https://nvd.nist.gov/vuln/detail/CVE-2026-66326) | 2026-08-04 | Missing authorization in Microsoft Edge (Chromium-based) allows an unauthorized attacker to execute code over a network. | 8.8 (v3.1, HIGH) |
| [CVE-2026-66325](https://nvd.nist.gov/vuln/detail/CVE-2026-66325) | 2026-08-04 | Server-side request forgery (ssrf) in Microsoft Edge (Chromium-based) allows an unauthorized attacker to perform spoofing over a network. | 6.1 (v3.1, MEDIUM) |
| [CVE-2026-66322](https://nvd.nist.gov/vuln/detail/CVE-2026-66322) | 2026-08-04 | Origin validation error in Microsoft Edge (Chromium-based) allows an unauthorized attacker to perform spoofing over a network. | 5.4 (v3.1, MEDIUM) |
| [CVE-2026-66321](https://nvd.nist.gov/vuln/detail/CVE-2026-66321) | 2026-08-04 | Access of resource using incompatible type ('type confusion') in Microsoft Edge (Chromium-based) allows an unauthorized attacker to execute code over a network. | 9.6 (v3.1, CRITICAL) |
| [CVE-2026-66318](https://nvd.nist.gov/vuln/detail/CVE-2026-66318) | 2026-08-04 | Origin validation error in Microsoft Edge (Chromium-based) allows an unauthorized attacker to disclose information over a network. | 8.1 (v3.1, HIGH) |
| [CVE-2026-66317](https://nvd.nist.gov/vuln/detail/CVE-2026-66317) | 2026-08-04 | Origin validation error in Microsoft Edge (Chromium-based) allows an unauthorized attacker to perform tampering over a network. | 5.4 (v3.1, MEDIUM) |
| [CVE-2026-66316](https://nvd.nist.gov/vuln/detail/CVE-2026-66316) | 2026-08-04 | Origin validation error in Microsoft Edge (Chromium-based) allows an unauthorized attacker to perform spoofing over a network. | 5.4 (v3.1, MEDIUM) |
| [CVE-2026-66315](https://nvd.nist.gov/vuln/detail/CVE-2026-66315) | 2026-08-04 | Use after free in Microsoft Edge (Chromium-based) allows an unauthorized attacker to execute code over a network. | 7.5 (v3.1, HIGH) |
| [CVE-2026-66314](https://nvd.nist.gov/vuln/detail/CVE-2026-66314) | 2026-08-04 | Time-of-check time-of-use (toctou) race condition in Microsoft Edge (Chromium-based) allows an unauthorized attacker to disclose information over a network. | 5.3 (v3.1, MEDIUM) |
| [CVE-2026-66313](https://nvd.nist.gov/vuln/detail/CVE-2026-66313) | 2026-08-04 | Origin validation error in Microsoft Edge (Chromium-based) allows an unauthorized attacker to perform tampering locally. | 6.8 (v3.1, MEDIUM) |
| [CVE-2026-66312](https://nvd.nist.gov/vuln/detail/CVE-2026-66312) | 2026-08-04 | Buffer over-read in Microsoft Edge (Chromium-based) allows an authorized attacker to execute code over a network. | 8.8 (v3.1, HIGH) |
| [CVE-2026-66311](https://nvd.nist.gov/vuln/detail/CVE-2026-66311) | 2026-08-04 | Missing authorization in Microsoft Edge (Chromium-based) allows an unauthorized attacker to perform tampering locally. | 6.2 (v3.1, MEDIUM) |
| [CVE-2026-65804](https://nvd.nist.gov/vuln/detail/CVE-2026-65804) | 2026-08-04 | Improper control of generation of code ('code injection') in Microsoft Edge (Chromium-based) allows an unauthorized attacker to perform spoofing over a network. | 6.1 (v3.1, MEDIUM) |
| [CVE-2026-65802](https://nvd.nist.gov/vuln/detail/CVE-2026-65802) | 2026-08-04 | External control of file name or path in Microsoft Edge for Android allows an unauthorized attacker to disclose information over a network. | 7.4 (v3.1, HIGH) |
| [CVE-2026-57990](https://nvd.nist.gov/vuln/detail/CVE-2026-57990) | 2026-07-26 | Files or directories accessible to external parties in Microsoft Edge (Chromium-based) allows an unauthorized attacker to disclose information over a network. | 7.4 (v3.1, HIGH) |
| [CVE-2026-57989](https://nvd.nist.gov/vuln/detail/CVE-2026-57989) | 2026-07-26 | Origin validation error in Microsoft Edge (Chromium-based) allows an unauthorized attacker to disclose information over a network. | 7.4 (v3.1, HIGH) |
| [CVE-2026-57978](https://nvd.nist.gov/vuln/detail/CVE-2026-57978) | 2026-07-26 | Origin validation error in Microsoft Edge (Chromium-based) allows an unauthorized attacker to perform spoofing over a network. | 5.4 (v3.1, MEDIUM) |
| [CVE-2026-57980](https://nvd.nist.gov/vuln/detail/CVE-2026-57980) | 2026-07-17 | Authentication bypass using an alternate path or channel in Microsoft Edge (Chromium-based) allows an unauthorized attacker to perform tampering over a network. | 5.4 (v3.1, MEDIUM) |
| [CVE-2026-58596](https://nvd.nist.gov/vuln/detail/CVE-2026-58596) | 2026-07-12 | Untrusted pointer dereference in Microsoft Edge (Chromium-based) allows an unauthorized attacker to elevate privileges over a network. | 8.3 (v3.1, HIGH) |
| [CVE-2026-58281](https://nvd.nist.gov/vuln/detail/CVE-2026-58281) | 2026-07-11 | Deserialization of untrusted data in Microsoft Edge (Chromium-based) allows an unauthorized attacker to execute code over a network. | 8.3 (v3.1, HIGH) |
| [CVE-2026-58525](https://nvd.nist.gov/vuln/detail/CVE-2026-58525) | 2026-07-08 | Improper access control in Microsoft Edge (Chromium-based) allows an unauthorized attacker to bypass a security feature over a network. | 8.2 (v3.1, HIGH) |
| [CVE-2026-58597](https://nvd.nist.gov/vuln/detail/CVE-2026-58597) | 2026-07-03 | Insufficient ui warning of dangerous operations in Microsoft Edge (Chromium-based) allows an unauthorized attacker to perform spoofing over a network. | 4.3 (v3.1, MEDIUM) |
| [CVE-2026-58524](https://nvd.nist.gov/vuln/detail/CVE-2026-58524) | 2026-07-03 | Improper neutralization of input during web page generation ('cross-site scripting') in Microsoft Edge (Chromium-based) allows an unauthorized attacker to perform spoofing over a network. | 6.1 (v3.1, MEDIUM) |
| [CVE-2026-58523](https://nvd.nist.gov/vuln/detail/CVE-2026-58523) | 2026-07-03 | Improper access control in Microsoft Edge for Android allows an unauthorized attacker to bypass a security feature over a network. | 6.5 (v3.1, MEDIUM) |
| [CVE-2026-58522](https://nvd.nist.gov/vuln/detail/CVE-2026-58522) | 2026-07-03 | Relative path traversal in Microsoft Edge for Android allows an unauthorized attacker to disclose information locally. | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-58300](https://nvd.nist.gov/vuln/detail/CVE-2026-58300) | 2026-07-03 | Absolute path traversal in Microsoft Edge for Android allows an unauthorized attacker to disclose information locally. | 5.5 (v3.1, MEDIUM) |
| [CVE-2026-58299](https://nvd.nist.gov/vuln/detail/CVE-2026-58299) | 2026-07-03 | Time-of-check time-of-use (toctou) race condition in Microsoft Edge for Android allows an unauthorized attacker to execute code over a network. | 7.5 (v3.1, HIGH) |
| [CVE-2026-58298](https://nvd.nist.gov/vuln/detail/CVE-2026-58298) | 2026-07-03 | Improper neutralization of input during web page generation ('cross-site scripting') in Microsoft Edge (Chromium-based) allows an unauthorized attacker to perform spoofing over a network. | 6.1 (v3.1, MEDIUM) |
| [CVE-2026-58297](https://nvd.nist.gov/vuln/detail/CVE-2026-58297) | 2026-07-03 | Exposure of private personal information to an unauthorized actor in Microsoft Edge for Android allows an unauthorized attacker to disclose information over a network. | 7.1 (v3.1, HIGH) |
| [CVE-2026-58296](https://nvd.nist.gov/vuln/detail/CVE-2026-58296) | 2026-07-03 | Exposure of private personal information to an unauthorized actor in Microsoft Edge for Android allows an unauthorized attacker to disclose information over a network. | 7.1 (v3.1, HIGH) |
| [CVE-2026-58295](https://nvd.nist.gov/vuln/detail/CVE-2026-58295) | 2026-07-03 | Access of resource using incompatible type ('type confusion') in Microsoft Edge (Chromium-based) allows an unauthorized attacker to bypass a security feature over a network. | 8.3 (v3.1, HIGH) |
| [CVE-2026-58294](https://nvd.nist.gov/vuln/detail/CVE-2026-58294) | 2026-07-03 | Use after free in Microsoft Edge (Chromium-based) allows an unauthorized attacker to execute code over a network. | 7.5 (v3.1, HIGH) |
| [CVE-2026-58293](https://nvd.nist.gov/vuln/detail/CVE-2026-58293) | 2026-07-03 | External control of file name or path in Microsoft Edge (Chromium-based) allows an unauthorized attacker to execute code over a network. | 7.5 (v3.1, HIGH) |
| [CVE-2026-58292](https://nvd.nist.gov/vuln/detail/CVE-2026-58292) | 2026-07-03 | Improper input validation in Microsoft Edge (Chromium-based) allows an unauthorized attacker to execute code over a network. | 7.5 (v3.1, HIGH) |
| [CVE-2026-58291](https://nvd.nist.gov/vuln/detail/CVE-2026-58291) | 2026-07-03 | Operation on a resource after expiration or release in Microsoft Edge (Chromium-based) allows an unauthorized attacker to disclose information over a network. | 6.1 (v3.1, MEDIUM) |
| [CVE-2026-58290](https://nvd.nist.gov/vuln/detail/CVE-2026-58290) | 2026-07-03 | Access of resource using incompatible type ('type confusion') in Microsoft Edge (Chromium-based) allows an unauthorized attacker to execute code over a network. | 7.5 (v3.1, HIGH) |
| [CVE-2026-58289](https://nvd.nist.gov/vuln/detail/CVE-2026-58289) | 2026-07-03 | Access of resource using incompatible type ('type confusion') in Microsoft Edge (Chromium-based) allows an unauthorized attacker to execute code over a network. | 8.3 (v3.1, HIGH) |
| [CVE-2026-58288](https://nvd.nist.gov/vuln/detail/CVE-2026-58288) | 2026-07-03 | Use after free in Microsoft Edge (Chromium-based) allows an unauthorized attacker to execute code over a network. | 8.3 (v3.1, HIGH) |
| [CVE-2026-58287](https://nvd.nist.gov/vuln/detail/CVE-2026-58287) | 2026-07-03 | Use after free in Microsoft Edge (Chromium-based) allows an unauthorized attacker to execute code over a network. | 8.3 (v3.1, HIGH) |
| [CVE-2026-58286](https://nvd.nist.gov/vuln/detail/CVE-2026-58286) | 2026-07-03 | Improper access control in Microsoft Edge (Chromium-based) allows an unauthorized attacker to perform spoofing over a network. | 6.9 (v3.1, MEDIUM) |
| [CVE-2026-58285](https://nvd.nist.gov/vuln/detail/CVE-2026-58285) | 2026-07-03 | Access of resource using incompatible type ('type confusion') in Microsoft Edge (Chromium-based) allows an unauthorized attacker to execute code over a network. | 8.3 (v3.1, HIGH) |
| [CVE-2026-58284](https://nvd.nist.gov/vuln/detail/CVE-2026-58284) | 2026-07-03 | Improper authorization in Microsoft Edge (Chromium-based) allows an unauthorized attacker to execute code over a network. | 8.3 (v3.1, HIGH) |
| [CVE-2026-58283](https://nvd.nist.gov/vuln/detail/CVE-2026-58283) | 2026-07-03 | Access of resource using incompatible type ('type confusion') in Microsoft Edge (Chromium-based) allows an unauthorized attacker to perform spoofing over a network. | 6.9 (v3.1, MEDIUM) |
| [CVE-2026-58282](https://nvd.nist.gov/vuln/detail/CVE-2026-58282) | 2026-07-03 | Improper access control in Microsoft Edge (Chromium-based) allows an unauthorized attacker to perform spoofing over a network. | 6.9 (v3.1, MEDIUM) |
| [CVE-2026-58278](https://nvd.nist.gov/vuln/detail/CVE-2026-58278) | 2026-07-03 | Server-side request forgery (ssrf) in Microsoft Edge (Chromium-based) allows an unauthorized attacker to perform spoofing over a network. | 5.4 (v3.1, MEDIUM) |
| [CVE-2026-58276](https://nvd.nist.gov/vuln/detail/CVE-2026-58276) | 2026-07-03 | Use after free in Microsoft Edge (Chromium-based) allows an unauthorized attacker to execute code over a network. | 7.5 (v3.1, HIGH) |
| [CVE-2026-57993](https://nvd.nist.gov/vuln/detail/CVE-2026-57993) | 2026-07-03 | Server-side request forgery (ssrf) in Microsoft Edge (Chromium-based) allows an unauthorized attacker to perform spoofing over a network. | 7.4 (v3.1, HIGH) |
| [CVE-2026-57992](https://nvd.nist.gov/vuln/detail/CVE-2026-57992) | 2026-07-03 | Use after free in Microsoft Edge (Chromium-based) allows an unauthorized attacker to execute code over a network. | 7.5 (v3.1, HIGH) |
| [CVE-2026-57991](https://nvd.nist.gov/vuln/detail/CVE-2026-57991) | 2026-07-03 | Improper link resolution before file access ('link following') in Microsoft Edge (Chromium-based) allows an unauthorized attacker to disclose information over a network. | 7.4 (v3.1, HIGH) |
| [CVE-2026-57988](https://nvd.nist.gov/vuln/detail/CVE-2026-57988) | 2026-07-03 | Relative path traversal in Microsoft Edge (Chromium-based) allows an unauthorized attacker to execute code over a network. | 7.1 (v3.1, HIGH) |
| [CVE-2026-57987](https://nvd.nist.gov/vuln/detail/CVE-2026-57987) | 2026-07-03 | Server-side request forgery (ssrf) in Microsoft Edge (Chromium-based) allows an unauthorized attacker to perform spoofing over a network. | 6.5 (v3.1, MEDIUM) |
| [CVE-2026-57986](https://nvd.nist.gov/vuln/detail/CVE-2026-57986) | 2026-07-03 | Use after free in Microsoft Edge (Chromium-based) allows an unauthorized attacker to execute code over a network. | 7.5 (v3.1, HIGH) |
| [CVE-2026-57985](https://nvd.nist.gov/vuln/detail/CVE-2026-57985) | 2026-07-03 | Improper input validation in Microsoft Edge (Chromium-based) allows an unauthorized attacker to execute code over a network. | 8.8 (v3.1, HIGH) |
| [CVE-2026-57984](https://nvd.nist.gov/vuln/detail/CVE-2026-57984) | 2026-07-03 | Use after free in Microsoft Edge (Chromium-based) allows an unauthorized attacker to execute code over a network. | 7.5 (v3.1, HIGH) |
| [CVE-2026-57983](https://nvd.nist.gov/vuln/detail/CVE-2026-57983) | 2026-07-03 | Improper authorization in Microsoft Edge (Chromium-based) allows an unauthorized attacker to bypass a security feature over a network. | 10.0 (v3.1, CRITICAL) |
| [CVE-2026-57981](https://nvd.nist.gov/vuln/detail/CVE-2026-57981) | 2026-07-03 | Use after free in Microsoft Edge (Chromium-based) allows an unauthorized attacker to execute code over a network. | 8.8 (v3.1, HIGH) |
| [CVE-2026-57977](https://nvd.nist.gov/vuln/detail/CVE-2026-57977) | 2026-07-03 | Improper neutralization of input during web page generation ('cross-site scripting') in Microsoft Edge (Chromium-based) allows an unauthorized attacker to perform spoofing over a network. | 7.1 (v3.1, HIGH) |
| [CVE-2026-57975](https://nvd.nist.gov/vuln/detail/CVE-2026-57975) | 2026-07-03 | Access of resource using incompatible type ('type confusion') in Microsoft Edge (Chromium-based) allows an unauthorized attacker to execute code over a network. | 7.5 (v3.1, HIGH) |
| [CVE-2026-57974](https://nvd.nist.gov/vuln/detail/CVE-2026-57974) | 2026-07-03 | Integer overflow or wraparound in Microsoft Edge (Chromium-based) allows an unauthorized attacker to execute code over a network. | 8.8 (v3.1, HIGH) |
| [CVE-2026-56646](https://nvd.nist.gov/vuln/detail/CVE-2026-56646) | 2026-07-03 | Exposure of sensitive information to an unauthorized actor in Microsoft Edge (Chromium-based) allows an unauthorized attacker to perform spoofing over a network. | 6.5 (v3.1, MEDIUM) |
| [CVE-2026-56645](https://nvd.nist.gov/vuln/detail/CVE-2026-56645) | 2026-07-03 | Heap-based buffer overflow in Microsoft Edge (Chromium-based) allows an unauthorized attacker to execute code over a network. | 8.8 (v3.1, HIGH) |
| [CVE-2026-55945](https://nvd.nist.gov/vuln/detail/CVE-2026-55945) | 2026-07-03 | Concurrent execution using shared resource with improper synchronization ('race condition') in Microsoft Edge (Chromium-based) allows an authorized attacker to disclose information locally. | 4.2 (v3.1, MEDIUM) |
| [CVE-2026-45489](https://nvd.nist.gov/vuln/detail/CVE-2026-45489) | 2026-07-03 | Exposed dangerous method or function in Microsoft Edge (Chromium-based) allows an unauthorized attacker to perform spoofing over a network. | 6.5 (v3.1, MEDIUM) |
| [CVE-2026-45488](https://nvd.nist.gov/vuln/detail/CVE-2026-45488) | 2026-07-03 | User interface (ui) misrepresentation of critical information in Microsoft Edge (Chromium-based) allows an unauthorized attacker to perform spoofing over a network. | 5.9 (v3.1, MEDIUM) |
| [CVE-2026-50521](https://nvd.nist.gov/vuln/detail/CVE-2026-50521) | 2026-07-01 | Use after free in Microsoft Edge (Chromium-based) allows an authorized attacker to execute code over a network. | 8.3 (v3.1, HIGH) |
| [CVE-2026-32208](https://nvd.nist.gov/vuln/detail/CVE-2026-32208) | 2026-06-19 | Improper neutralization of input during web page generation ('cross-site scripting') in Microsoft Entra ID allows an authorized attacker to perform spoofing over a network. | 5.4 (v3.1, MEDIUM) |

## Threat intelligence and security research

Reviewed research published in the past six calendar months as of 2026-12-05:

- [Chromium CVE-2026-113271: Use after free](https://msrc.microsoft.com/en-US/security-guidance/advisory/CVE-2026-113271) — 2026-10-23 UTC. Microsoft documents a Chromium vulnerability consumed by Edge and says Edge 156.0.4314.42 is no longer vulnerable.
