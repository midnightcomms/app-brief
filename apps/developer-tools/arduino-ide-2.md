---
title: Arduino IDE v2
slug: arduino-ide-2
category: developer-tools
summary: Cross-platform editor, compiler front end, and serial uploader for Arduino sketches and board packages.
vendor: Arduino SA
website: https://www.arduino.cc/en/software
updated: '2026-12-10'
updated_utc: '2026-12-10T14:11:34Z'
supported_os:
- name: Windows
  scope: Vendor IDE 2 desktop installer; the separate Microsoft Store package can have a different path.
  source: https://support.arduino.cc/hc/en-us/articles/360019833020-Download-and-install-Arduino-IDE
  source_party: first-party
- name: macOS
  scope: Vendor IDE 2 application bundle in Applications.
  source: https://support.arduino.cc/hc/en-us/articles/4412943340178-Open-the-Arduino-IDE-installation-folder
  source_party: first-party
- name: Linux
  scope: Reviewed cc.arduino.IDE2 Flathub wrapper of vendor IDE 2.3.11; vendor AppImage and ZIP locations vary.
  source: https://github.com/flathub/cc.arduino.IDE2/blob/master/cc.arduino.IDE2.json
  source_party: third-party
indicators:
  binaries:
  - value: Arduino IDE.exe
    role: Windows IDE 2 direct-install executable, separate from legacy IDE 1
    source: https://forum.arduino.cc/t/ide-hangs-on-startup-dial-tcp-lookup-downloads-arduino-cc-no-such-host/1084721
    source_party: first-party
  paths:
  - value: C:\Program Files\Arduino IDE\
    role: Default all-users IDE 2 installer directory
    source: https://support.arduino.cc/hc/en-us/articles/4412943340178-Open-the-Arduino-IDE-installation-folder
    source_party: first-party
  - value: C:\Users\%USERNAME%\AppData\Local\Programs\Arduino IDE\
    role: Default per-user IDE 2 installer directory; contextual because the username is variable
    source: https://support.arduino.cc/hc/en-us/articles/4412943340178-Open-the-Arduino-IDE-installation-folder
    source_party: first-party
    detect: false
  - value: C:\Program Files\WindowsApps\ArduinoLLC.ArduinoIDE_
    role: Separate Microsoft Store distribution; executable equivalence has not been reviewed
    source: https://support.arduino.cc/hc/en-us/articles/4412943340178-Open-the-Arduino-IDE-installation-folder
    source_party: first-party
    detect: false
  domains: []
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: Arduino IDE
      role: Vendor IDE 2 macOS bundle executable
      source: https://support.arduino.cc/hc/en-us/articles/4412943340178-Open-the-Arduino-IDE-installation-folder
      source_party: first-party
    paths:
    - value: /Applications/Arduino IDE.app/Contents/MacOS/Arduino IDE
      role: Vendor-documented IDE 2 executable path
      source: https://support.arduino.cc/hc/en-us/articles/4412943340178-Open-the-Arduino-IDE-installation-folder
      source_party: first-party
  Linux:
    processes:
    - value: arduino-ide
      role: IDE executable launched by the Flathub wrapper
      source: https://github.com/flathub/cc.arduino.IDE2/blob/master/arduino-ide.sh
      source_party: third-party
    paths:
    - value: /app/arduino-ide/arduino-ide
      role: Exact Flathub packaged IDE binary invoked by the wrapper
      source: https://github.com/flathub/cc.arduino.IDE2/blob/master/arduino-ide.sh
      source_party: third-party
    - value: /app/bin/arduino-ide
      role: Flathub wrapper script, context only because the process runs the bundled binary
      source: https://github.com/flathub/cc.arduino.IDE2/blob/master/cc.arduino.IDE2.json
      source_party: third-party
      detect: false
recent_research: []
---

# Arduino IDE v2

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:arduino:arduino_ide:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Arduino%20IDE). Product family includes historical IDE releases; this brief's Flathub v2 and other channels need version comparison.

## Application brief

[Arduino IDE 2](https://www.arduino.cc/en/software) edits sketches, manages board cores and libraries, builds code, monitors serial output, debugs supported targets, and uploads firmware through attached boards. The editor is an Electron application with an `arduino-cli` backend. Its code, installed cores, libraries, and sketches live in different locations, so one binary hit does not prove which hardware or third-party packages were used. The reviewed chart identity is the community-maintained [Flathub `cc.arduino.IDE2`](https://flathub.org/apps/cc.arduino.IDE2), which packages vendor IDE 2.3.11 and is not an Arduino-operated Store channel.

## Operating system support

Arduino [documents IDE 2](https://support.arduino.cc/hc/en-us/articles/360019833020-Download-and-install-Arduino-IDE) for Windows 10 or newer, macOS 10.15 or newer, and 64-bit Linux. This card supplies OS-specific endpoint evidence for the Windows direct installer, macOS vendor bundle, and Linux Flathub package. The Windows Microsoft Store package and Linux vendor AppImage have different file locations and are context only here.

## Endpoint footprint

The [vendor installation guide](https://support.arduino.cc/hc/en-us/articles/4412943340178-Open-the-Arduino-IDE-installation-folder) locates the Windows all-users IDE under `C:\Program Files\Arduino IDE\` and the macOS executable at `/Applications/Arduino IDE.app/Contents/MacOS/Arduino IDE`. A [vendor forum endpoint report](https://forum.arduino.cc/t/ide-hangs-on-startup-dial-tcp-lookup-downloads-arduino-cc-no-such-host/1084721) identifies `Arduino IDE.exe` for the Windows installer. The [Flathub manifest](https://github.com/flathub/cc.arduino.IDE2/blob/master/cc.arduino.IDE2.json) installs `/app/bin/arduino-ide` as a wrapper, whose [script](https://github.com/flathub/cc.arduino.IDE2/blob/master/arduino-ide.sh) launches `/app/arduino-ide/arduino-ide`. Arduino's [file-location guide](https://support.arduino.cc/hc/en-us/articles/4415103213714-Find-sketches-libraries-board-cores-and-other-files-on-your-computer) lists `.arduinoIDE`, Arduino15 board packages, and sketchbooks; these are investigative context rather than detection paths.

## Network telemetry

The IDE can retrieve board indexes, cores, libraries, updates, and user-configured additional package URLs. A [vendor forum diagnostic](https://forum.arduino.cc/t/ide-hangs-on-startup-dial-tcp-lookup-downloads-arduino-cc-no-such-host/1084721) observed a failed `downloads.arduino.cc` lookup, but that host is shared with Arduino downloads and does not uniquely prove an installed IDE. Correlate a network event with the guarded IDE process, package-manager action, user, and requested URL. No broad domain-only detector is emitted.

## Signing certificates

Arduino SA is the Flathub display publisher; that is not a cryptographic signer. No current Windows Authenticode or macOS Developer ID leaf subject, serial, or fingerprint was verified for the reviewed builds. Confirm the installed image signature before signing-based enforcement; Flatpak remote and commit signatures are a separate trust layer.

## Company and iconography

The Arduino project began in **2005 in Italy**, corroborated by [European Parliament research](https://www.europarl.europa.eu/RegData/etudes/STUD/2019/634440/EPRS_STU%282019%29634440_EN.pdf) and the [Arduino team history](https://www.arduino.cc/en/about). The Flathub listing names **Arduino SA** as developer, while the Flatpak wrapper is community-maintained. Its teal infinity-shaped plus/minus symbol is visible on the [official software page](https://www.arduino.cc/en/software); it is useful visually but not an authentication indicator. Verify the contracting legal entity and current ownership for procurement.

## Analyst notes

Treat the Flathub ID and `/app/arduino-ide/arduino-ide` together when attributing a Linux process. On Windows, `Arduino IDE.exe` in the vendor installation folder is stronger than the generic basename. A firmware upload may involve `arduino-cli`, USB or serial devices, and board-specific tools; those helpers should not be treated as exclusive Arduino IDE indicators.

## TPRM intake considerations

**Potential risk.** IDE extensions, board cores, libraries, and sketches may include executable build steps. USB or serial access can alter connected hardware firmware. A compromised package URL or library can affect a developer endpoint and the firmware supply chain.

**Questions and evidence to request.** Record approved installers and Flathub remote, IDE/core/library versions, additional board-manager URLs, library provenance, proxy settings, device access policy, update ownership, code-signing verification, source and sketch retention, firmware review, telemetry posture, and incident notification for the specific Arduino entity and package channel.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-10 through 2026-12-10 UTC and associated with the mapped CPE family; checked 2026-12-10T13:54:00Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

No product-specific Arduino IDE 2 security or malware story published in this six-month window was verified. The [Arduino security overview](https://github.com/arduino/arduino-ide/security) remains the product-specific source for advisories; its visible IDE advisory predates this window.

## Sources

- [Arduino software and product icon](https://www.arduino.cc/en/software) (First party; reviewed 2026-12-10 UTC)
- [IDE 2 OS support](https://support.arduino.cc/hc/en-us/articles/360019833020-Download-and-install-Arduino-IDE) (First party; reviewed 2026-12-10 UTC)
- [Vendor executable and installation paths](https://support.arduino.cc/hc/en-us/articles/4412943340178-Open-the-Arduino-IDE-installation-folder) (First party; reviewed 2026-12-10 UTC)
- [Exact Flathub manifest and launcher](https://github.com/flathub/cc.arduino.IDE2/blob/master/cc.arduino.IDE2.json) (Third party; reviewed 2026-12-10 UTC)
- [NVD Arduino IDE CPE dictionary](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Arduino%20IDE) (Third party; reviewed 2026-12-10 UTC)
