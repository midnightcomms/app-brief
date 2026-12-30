---
title: Focus To-Do
slug: focus-to-do
category: productivity
summary: Cross-device task manager with Pomodoro timers, reminders, focus statistics, and optional cloud synchronization.
vendor: Super Element
website: https://www.focustodo.cn/
updated: '2026-12-29'
updated_utc: '2026-12-29T23:52:00Z'
supported_os:
- name: Windows
  scope: Microsoft Store desktop item 9N8GPB2TK8GB; multiple versions of the exact Store package family have sourced FocusToDo.exe paths.
  source: https://displaycatalog.mp.microsoft.com/v7.0/products/9N8GPB2TK8GB?market=US&languages=en-US
  source_party: third-party
- name: macOS
  scope: Publisher advertises a separate Mac edition, but its executable and bundle path were not verified here.
  source: https://www.focustodo.cn/
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: FocusToDo.exe
    role: Windows client image observed under the exact Microsoft Store package family in several versions.
    source: https://processchecker.com/file/FocusToDo.exe.html
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\52299SuperElement.119436511DDC8_
    role: Version-independent prefix derived from observed Store package versions and corroborated by the current catalog package family; require FocusToDo.exe as well.
    source: https://processchecker.com/file/FocusToDo.exe.html
    source_party: third-party
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes: []
    paths: []
recent_research: []
chart_aliases:
- source_type: windows
  source_id: 9N8GPB2TK8GB
  name: Focus To-Do
  identity_source: https://www.microsoft.com/en-us/p/focus-to-do/9n8gpb2tk8gb
  corroboration_source: https://processchecker.com/file/FocusToDo.exe.html
  scope_note: The current Microsoft catalog package family for exact Store item 9N8GPB2TK8GB is 52299SuperElement.119436511DDC8_792yctbvabkar. Third-party process observations list FocusToDo.exe under that same family for versions 6.3.5.0 through 7.0.0.0. The detection combines that package root and executable name; confirm installed version, publisher, signature, and package receipt on the endpoint.
---

# Focus To-Do

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Focus%20To-Do). The reviewed exact-name NVD CPE and CVE keyword searches returned no product records; this does not establish absence of vulnerabilities.

## Application brief

[Focus To-Do](https://www.focustodo.cn/) combines Pomodoro work sessions with task lists, due dates, reminders, subtasks, repeat rules, notes, and time reports. Its publisher advertises Windows and Mac clients alongside mobile and browser editions, with optional synchronization between devices. The [current Microsoft catalog record](https://displaycatalog.mp.microsoft.com/v7.0/products/9N8GPB2TK8GB?market=US&languages=en-US) identifies the ranked Windows Store product as **Focus To-Do** from **Super Element**, package family `52299SuperElement.119436511DDC8_792yctbvabkar`. The [product privacy policy](https://www.focustodo.cn/privacy-policy) distinguishes local use from registered synchronization and describes task content and account data handled for sync.

## Operating system support

The exact chart identity and endpoint detection cover **Windows**. The publisher also lists **macOS** in its download choices; no Mac process or bundle image was verified, so none is used for detection. Android, iPhone, iPad, and browser extensions are separate channels and do not establish desktop endpoint presence.

## Endpoint footprint

A [third-party process inventory](https://processchecker.com/file/FocusToDo.exe.html) records `FocusToDo.exe` under `C:\Program Files\WindowsApps\52299SuperElement.119436511DDC8_` for several package versions, including `..._6.3.5.0_x64__792yctbvabkar\FocusToDo.exe` and `..._7.0.0.0_neutral__792yctbvabkar\FocusToDo\FocusToDo.exe`. The family prefix matches the [current Store catalog](https://displaycatalog.mp.microsoft.com/v7.0/products/9N8GPB2TK8GB?market=US&languages=en-US). The generated Windows process search requires the image name and package-root prefix together, allowing version and subfolder changes while retaining product scope. One older conventional installer sample in the same inventory used a per-user folder; that path is not attributed to the Store package.

The macOS process name, application image path, bundle identifier, and signing identity are a research gap; the publisher’s Mac download statement does not establish a Mac endpoint selector.

## Network telemetry

The [privacy policy](https://www.focustodo.cn/privacy-policy) says local mode can operate without an account, while registered synchronization transfers task and account data to the service. The publisher says collected personal information is stored in the People's Republic of China. No stable application-exclusive hostname or port was verified for the Windows process, so no DNS detector is active. Correlate cloud activity with a guarded process, user account, and the selected sync mode.

## Signing certificates

The Microsoft Store catalog names **Super Element** as publisher for the package family. The reviewed process inventory gives file identity and path but no verified current PE certificate subject, serial, or fingerprint. A separate third-party MSIX download page lists a package signing identifier that is not sufficient to establish the installed PE signer. Collect AppX package and local Authenticode evidence before signer-only hunts.

## Company and iconography

The [product privacy policy](https://www.focustodo.cn/privacy-policy) identifies the service operator as **Shenzhen Tomato Software Technology Co., Ltd.** The [Mac/iOS App Store seller record](https://apps.apple.com/de/app/focus-to-do/id966057213?platform=watch) lists that company in **Shenzhen, China**; the Windows Store publisher is **Super Element**. These appear to be product-related identities, but their exact corporate relationship and legal founding year were not independently established. A [third-party Store history](https://appagg.com/windows/productivity/focus-to-do-31431557.html?hl=en) dates the Windows listing to 2017, which is a product release date rather than a company founding date. The official site and Store card show tomato/timer-themed branding; iconography alone cannot prove an executable is authentic.

## Analyst notes

The package-family prefix and process name give a better Windows presence lead than the process name alone. Check the actual package receipt, version, hash, and signature because the third-party file observations end before the newest catalog version. A process launch is not proof that task contents were synchronized; inspect application settings and network activity when data handling matters.

## TPRM intake considerations

**Potential risk.** Task titles, notes, and project names can reveal confidential plans, personal data, or internal customers. The publisher's privacy policy states that registered sync stores collected information in China; this is material for data residency and transfer assessment. Cross-device sync and leaderboards add account and sharing considerations.

**Questions and evidence to request.** Confirm the contracting entity and relationship between Super Element and Shenzhen Tomato Software Technology, data residence by account region, encryption and key custody, local-only controls, retention and deletion, subprocessors, breach notice, export options, SSO/MFA availability, patch and signature policy, and whether enterprise administrators can disable cloud sync and leaderboards.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-29 through 2026-12-29 UTC; checked 2026-12-29T23:52:00Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No six-month security or malware report was verified as specific to this Windows Store package. Generic productivity-app or Pomodoro stories are not counted as product threat intelligence.

## Sources

- [Focus To-Do official site](https://www.focustodo.cn/) (First party; feature and OS availability; GET reviewed 2026-12-29 UTC)
- [Focus To-Do privacy policy](https://www.focustodo.cn/privacy-policy) (First party; operator, data categories, local and sync modes, data residence; GET reviewed 2026-12-29 UTC)
- [Microsoft catalog record](https://displaycatalog.mp.microsoft.com/v7.0/products/9N8GPB2TK8GB?market=US&languages=en-US) (Third-party platform; exact ranked Store title, publisher, package family, Windows scope; GET reviewed 2026-12-29 UTC)
- [FocusToDo.exe process inventory](https://processchecker.com/file/FocusToDo.exe.html) (Third party; version-scoped observed process images and full paths; GET reviewed 2026-12-29 UTC)
- [Focus To-Do App Store seller record](https://apps.apple.com/de/app/focus-to-do/id966057213?platform=watch) (Third-party platform; related seller and China address; GET reviewed 2026-12-29 UTC)
- [Focus To-Do Windows listing history](https://appagg.com/windows/productivity/focus-to-do-31431557.html?hl=en) (Third party; Windows product release date; GET reviewed 2026-12-29 UTC)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Focus%20To-Do) (Third party; zero exact product CPE results; GET reviewed 2026-12-29 UTC)
- [NVD CVE keyword search](https://services.nvd.nist.gov/rest/json/cves/2.0?keywordSearch=Focus%20To-Do) (Third party; zero keyword matches; GET reviewed 2026-12-29 UTC)
