---
title: Yandex Browser
slug: yandex-browser
category: browsers
summary: Chromium-based browser with Yandex account sync, search and AI-assisted features.
vendor: Yandex
website: https://browser.yandex.ru/
chart_aliases:
- source_type: linux
  source_id: ru.yandex.Browser
  name: Yandex Browser
  identity_source: https://flathub.org/apps/ru.yandex.Browser
  corroboration_source: https://github.com/flathub/ru.yandex.Browser/blob/master/ru.yandex.Browser.yaml
  scope_note: Exact Flathub ru.yandex.Browser Linux desktop package; no other distribution is implied by these endpoint
    selectors.
updated: '2026-12-28'
updated_utc: '2026-12-28T14:13:08Z'
supported_os:
- name: Linux
  scope: Exact ru.yandex.Browser Flathub desktop Flatpak. Other Linux distribution builds can have different paths.
  source: https://flathub.org/apps/ru.yandex.Browser
  source_party: third-party
- name: Windows
  scope: Upstream desktop build; executable and signer are outside this Linux Flatpak review.
  source: https://browser.yandex.ru/
  source_party: first-party
- name: macOS
  scope: Upstream desktop build; executable and signer are outside this Linux Flatpak review.
  source: https://browser.yandex.ru/
  source_party: first-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: yandex_browser
      role: Native browser image listed in the exact publisher RPM package header
      source: https://repo.yandex.ru/yandex-browser/rpm/flatpak/x86_64/yandex-browser-stable-26.11.1.1111-1.x86_64.rpm
      source_party: first-party
    paths:
    - value: /app/yandex/browser/yandex_browser
      role: Native Chromium-family browser binary in exact RPM header file list
      source: https://repo.yandex.ru/yandex-browser/rpm/flatpak/x86_64/yandex-browser-stable-26.11.1.1111-1.x86_64.rpm
      source_party: first-party
    - value: /app/bin/ru.yandex.Browser-stable
      role: RPM launcher named by the Flatpak command; context only
      source: https://repo.yandex.ru/yandex-browser/rpm/flatpak/x86_64/yandex-browser-stable-26.11.1.1111-1.x86_64.rpm
      source_party: first-party
      detect: false
    - value: ~/.var/app/ru.yandex.Browser/
      role: Flatpak per-user application data root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
recent_research: []
---

# Yandex Browser

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:yandex:yandex_browser:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Yandex+Browser). NVD names Yandex Browser across Android and desktop releases. CVEs need platform and version checks before application to this Linux Flatpak.

## Application brief

[The exact Flathub listing](https://flathub.org/apps/ru.yandex.Browser) identifies `ru.yandex.Browser` as a Linux desktop package. [Its package manifest](https://github.com/flathub/ru.yandex.Browser/blob/master/ru.yandex.Browser.yaml) supplies the executable build and launch scope. Yandex Browser is a Chromium-based desktop browser offering Yandex search, account sync, translation, safety features and an Alisa AI assistant. The exact Flatpak unpacks a publisher-built, Flatpak-specific RPM; it should not be treated as identical to a distro RPM or a Windows/macOS installer.

## Operating system support

Verified desktop availability for this product: **Linux**, **Windows**, **macOS**. This card's endpoint selectors cover only the Linux Flathub package `ru.yandex.Browser`. Yandex’s official download page lists Windows and macOS as well as Linux. Their native executable paths and signing subjects are not established by this Flatpak/RPM review.

## Endpoint footprint

The manifest declares `command: ru.yandex.Browser-stable` and unpacks a pinned publisher RPM into the Flatpak build. A bounded, read-only inspection of that exact RPM’s header file list on 2026-12-28 UTC found `/app/bin/ru.yandex.Browser-stable` and the native `/app/yandex/browser/yandex_browser` image. The RPM header was parsed without installing or executing package code. Use the native image plus installed Flatpak ref to distinguish this build from a host RPM or a similarly named Chromium browser.

Reviewed Linux process or launch evidence: `yandex_browser`. Reviewed package paths: `/app/yandex/browser/yandex_browser`, `/app/bin/ru.yandex.Browser-stable`. [Flatpak conventions](https://docs.flatpak.org/en/latest/conventions.html) put per-user state under `~/.var/app/ru.yandex.Browser/`; this is context only and is not a running-process indicator. Verify the installed Flatpak ref, remote, commit, and full command line or executable path before attribution. A detected launch is a presence lead, not proof of an authorized installation.

For macOS, the upstream product offers a separate build, but this review did not verify its package-specific process image, installation path, or current signing subject. The Linux selectors on this page do not identify a Mac installation.

## Network telemetry

Browser browsing destinations are user-chosen. Yandex ID sync, search, translation, AI assistant, update and safety features can add vendor connections, but no single hostname is a package-installation indicator. Correlate native image, profile, account configuration and network event before attribution.

## Signing certificates

No product-specific Linux executable signer subject or leaf-certificate fingerprint was verified for this exact Flatpak. The [manifest](https://github.com/flathub/ru.yandex.Browser/blob/master/ru.yandex.Browser.yaml) establishes package composition and source location, not a code-signing leaf. Verify the installed Flatpak remote and commit separately from any signer claim. Windows or macOS signing from other channels is outside this selector.

## Company and iconography

Yandex publishes the browser and Linux RPM used by the Flathub manifest. The official download site lists Windows, macOS and Linux and shows the red Yandex browser mark; the exact legal contracting and data-processing entity should be confirmed for the organization. The [Flathub listing](https://flathub.org/apps/ru.yandex.Browser) carries the app icon and publisher display used for visual matching; icon similarity alone cannot establish binary identity. A legal founding year and country of origin are not asserted here without a scoped corporate source.

## Analyst notes

The exact Flatpak ID and executable path are the strongest product identity checks. Cross-check package provenance with the process or launch rule, and treat a generic product name, DNS event, or similarly named installer as insufficient on its own.

## TPRM intake considerations

**Potential risk.** Browser profiles can hold credentials, history, downloads and synced tabs. Use of Yandex account and AI/search features can send user content to vendor services, and browser extensions widen the attack surface. Data residency and jurisdiction need review.

**Questions and evidence to request.** Obtain privacy terms, data residency and subprocessors, browser update and extension controls, account sync and AI feature settings, profile retention, enterprise policy support, incident notification and package provenance evidence.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-28 through 2026-12-28 UTC and associated with the mapped CPE family; checked 2026-12-28T14:02:43Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

No date-verified, product-specific security or malware article from the preceding six months was identified during this review. This is a coverage finding, not a claim that the product is safe.

## Sources

- [Exact Flathub desktop listing](https://flathub.org/apps/ru.yandex.Browser) (Third party; package identity, publisher display and icon; reviewed 2026-12-28 UTC)
- [Exact Flatpak manifest](https://github.com/flathub/ru.yandex.Browser/blob/master/ru.yandex.Browser.yaml) (Third party; package ID, command, permissions and build source; reviewed 2026-12-28 UTC)
- [Executable or launch rule](https://repo.yandex.ru/yandex-browser/rpm/flatpak/x86_64/yandex-browser-stable-26.11.1.1111-1.x86_64.rpm) (First party; exact executable name or install location; reviewed 2026-12-28 UTC)
- [Publisher product page](https://browser.yandex.ru/) (First party; product function and branding; reviewed 2026-12-28 UTC)
- [Upstream Windows availability](https://browser.yandex.ru/) (First party; desktop platform availability only; reviewed 2026-12-28 UTC)
- [Upstream macOS availability](https://browser.yandex.ru/) (First party; desktop platform availability only; reviewed 2026-12-28 UTC)
- [Flatpak application conventions](https://docs.flatpak.org/en/latest/conventions.html) (Third party; `/app` prefix and per-app data conventions; reviewed 2026-12-28 UTC)
- [Vendor desktop downloads](https://browser.yandex.ru/) (First party; Windows, macOS and Linux availability; reviewed 2026-12-28 UTC)
- [Vendor Linux Flatpak instructions](https://browser.yandex.ru/help/en/about/install) (First party; exact Flathub package ID and x86-64 scope; reviewed 2026-12-28 UTC)
- [Exact publisher RPM file-list source](https://repo.yandex.ru/yandex-browser/rpm/flatpak/x86_64/yandex-browser-stable-26.11.1.1111-1.x86_64.rpm) (First party; bounded RPM header file-list inspection of native and launcher paths; reviewed 2026-12-28 UTC)
