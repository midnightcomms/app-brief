---
title: Arduino IDE
slug: arduino-ide
category: developer-tools
summary: Arduino IDE 1.x desktop editor, build tool, library manager, and USB sketch uploader; this brief covers the distinct Windows Store package.
vendor: Arduino SA
website: https://www.arduino.cc/en/software
updated: '2026-12-29'
updated_utc: '2026-12-29T23:50:32Z'
supported_os:
- name: Windows
  scope: Microsoft Store Arduino IDE 1.x item 9NBLGGH4RSD8; the catalog lists an x86 ArduinoLLC.ArduinoIDE package. Arduino IDE 2 is a separate product and package.
  source: https://displaycatalog.mp.microsoft.com/v7.0/products/9NBLGGH4RSD8?market=US&languages=en-US
  source_party: third-party
- name: macOS
  scope: Arduino IDE 1.x also has a macOS distribution, but its executable path has not been reviewed for this Store-focused brief.
  source: https://docs.arduino.cc/software/ide-v1/tutorials/macOS
  source_party: first-party
- name: Linux
  scope: Arduino IDE 1.x also has a Linux distribution; the Windows Store process and path below do not apply to it.
  source: https://docs.arduino.cc/software/ide-v1/tutorials/Linux
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: arduino.exe
    role: IDE 1.x GUI executable observed inside the exact Microsoft Store package family
    source: https://forum.arduino.cc/t/arduino-ide-version-1-8-11-hangs-upon-adding-a-zip-library/634270
    source_party: third-party
  - value: arduino_debug.exe
    role: IDE 1.x debug launcher observed inside the exact Microsoft Store package family
    source: https://forum.arduino.cc/t/arduino-ide-version-1-8-11-hangs-upon-adding-a-zip-library/634270
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\ArduinoLLC.ArduinoIDE_
    role: Version-independent prefix of the ranked Store package observed with both executables; confirm the package identity and version on the device
    source: https://forum.arduino.cc/t/arduino-ide-version-1-8-11-hangs-upon-adding-a-zip-library/634270
    source_party: third-party
  domains: []
  certificates: []
recent_research: []
---

# Arduino IDE

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Arduino%20IDE). The live NVD Arduino IDE keyword search returned CPEs for IDE 2.x, but no exact CPE for this charted IDE 1.x Microsoft Store package. Do not transfer IDE 2.x findings.

## Application brief

[Arduino IDE 1](https://docs.arduino.cc/software/ide-v1/tutorials/Environment) is the classic desktop environment for writing Arduino sketches, compiling them against installed board cores, managing libraries, and uploading the resulting program to a connected board over USB or another configured transport. The ranked [Microsoft Store item 9NBLGGH4RSD8](https://www.microsoft.com/en-us/p/arduino-ide/9nblggh4rsd8) is an IDE **1.x** package: Microsoft's product catalog names package identity `ArduinoLLC.ArduinoIDE` and an x86 Store build. It must not be merged with the separate [Arduino IDE 2](../arduino-ide-2.md) brief, whose Electron executable, build system, and installation paths differ.

## Endpoint footprint

An [Arduino community support thread](https://forum.arduino.cc/t/arduino-ide-version-1-8-11-hangs-upon-adding-a-zip-library/634270) explicitly records the Windows Store IDE 1.8.28 package path `C:\Program Files\WindowsApps\ArduinoLLC.ArduinoIDE_1.8.28.0_x86__mdqgnx93n4wtt` and launches both `arduino.exe` and `arduino_debug.exe` from it. The [current Store catalog record](https://displaycatalog.mp.microsoft.com/v7.0/products/9NBLGGH4RSD8?market=US&languages=en-US) independently identifies the same package family for the ranked product. The generated process hunts require that version-independent package prefix; they do not attribute a loose `arduino.exe` to the Store edition. The cited executable observation is historical, so verify the current package contents, version, signer, and parent process before making an installation claim.

The [vendor documents](https://docs.arduino.cc/software/ide-v1/tutorials/macOS) IDE 1 for macOS and [Linux](https://docs.arduino.cc/software/ide-v1/tutorials/Linux), but this brief has no reviewed native process and executable path for those distribution channels. No macOS or Linux detector is generated from the Windows Store observation.

## Network telemetry

Board-core and library installation can retrieve external packages; Arduino's [library manager support discussion](https://forum.arduino.cc/t/library-manager-wont-download/671852) shows `downloads.arduino.cc` in a diagnostic log. That hostname is not exclusive to this Store client, and proxy or mirror configuration can change destinations. No domain-only presence detection is asserted. For use investigations, correlate process lineage, selected board, USB device, sketch path, and package installation events.

## Signing certificates

The Microsoft Store lists **Arduino LLC** as publisher, while the cataloged package identity and public observation do not provide a current Authenticode leaf certificate, serial, or fingerprint. Confirm the signature on the installed image and the package publisher in device telemetry. No signer query is emitted without a reviewed signer observation.

## Company and iconography

Arduino publishes the [IDE software and product documentation](https://www.arduino.cc/en/software) under the Arduino brand. The Store record names Arduino LLC for this package; the broader Arduino organization and its founding facts are recorded in the catalog's linked publisher review. The official infinity-shaped Arduino mark and blue colorway can help an analyst navigate a user interface, but icons can be copied and are not endpoint identity evidence.

## Analyst notes

Distinguish IDE 1.x from IDE 2 and from portable ZIP installations. A process path under `ArduinoLLC.ArduinoIDE_` is specific to the Store package, whereas sketches, board packages, and serial drivers can persist after the editor closes. A presence hit does not prove that code was uploaded to hardware.

## TPRM intake considerations

**Potential risk.** The IDE can compile and upload arbitrary sketches to connected devices. Library and board-core downloads add supply-chain exposure, and sketches or serial output may contain credentials or operational data.

**Questions and evidence to request.** Confirm approved boards, USB policies, permitted library and board-core sources, version and update ownership, code review for sketches, storage of secrets, proxy controls, serial-log retention, signed package verification, and removal of cached packages on offboarding. Determine whether classroom, lab, or production devices are in scope.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-29 through 2026-12-29 UTC; checked 2026-12-29T23:46:00Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

No reviewed security or malware research story from the past six months was established for this exact Arduino IDE 1.x Store package. Reports about Arduino boards, libraries, or IDE 2 are separate scopes.

## Sources

- [Microsoft Store catalog record for item 9NBLGGH4RSD8](https://displaycatalog.mp.microsoft.com/v7.0/products/9NBLGGH4RSD8?market=US&languages=en-US) (Third party; exact chart package identity)
- [Arduino support thread with Store package path and executable names](https://forum.arduino.cc/t/arduino-ide-version-1-8-11-hangs-upon-adding-a-zip-library/634270) (Third party; historical installed observation)
- [Arduino IDE 1 environment guide](https://docs.arduino.cc/software/ide-v1/tutorials/Environment) (First party)
- [Arduino IDE 1 macOS guide](https://docs.arduino.cc/software/ide-v1/tutorials/macOS) (First party)
- [Arduino IDE 1 Linux guide](https://docs.arduino.cc/software/ide-v1/tutorials/Linux) (First party)
