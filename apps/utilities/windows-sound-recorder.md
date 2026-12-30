---
title: Windows Sound Recorder
slug: windows-sound-recorder
category: utilities
summary: Microsoft's built-in Windows application for capturing, playing, marking, and sharing microphone recordings.
vendor: Microsoft Corporation
website: https://support.microsoft.com/en-us/windows/apps/sound-recorder-app-for-windows-faq
updated: '2026-12-29'
updated_utc: '2026-12-29T23:49:49Z'
windows_process_path_guard: true
supported_os:
- name: Windows
  scope: Microsoft Store item 9WZDNCRFHWKN and Microsoft.WindowsSoundRecorder Store family; the sampled SoundRec.exe images are older Windows 10 builds and may not cover the latest Windows 11 application.
  source: https://www.microsoft.com/en-us/p/windows-sound-recorder/9wzdncrfhwkn
  source_party: first-party
indicators:
  binaries:
  - value: SoundRec.exe
    role: Historical Microsoft.WindowsSoundRecorder image observed in two Windows crash reports; require the package-family path.
    source: https://learn.microsoft.com/en-us/answers/questions/4165437/voice-recorder-crashing
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\Microsoft.WindowsSoundRecorder_*__8wekyb3d8bbwe\SoundRec.exe
    role: Version-tolerant selector for the observed recorder image and exact Microsoft Store package family.
    source: https://learn.microsoft.com/en-us/answers/questions/4165437/voice-recorder-crashing
    source_party: third-party
  - value: C:\Program Files\WindowsApps\Microsoft.WindowsSoundRecorder_10.1906.1972.0_x64__8wekyb3d8bbwe\SoundRec.exe
    role: Historical full image from a Windows 10 crash report; version is sample-specific.
    source: https://learn.microsoft.com/en-us/answers/questions/4165437/voice-recorder-crashing
    source_party: third-party
    detect: false
  domains: []
  certificates: []
recent_research:
- title: 'SoundRec.exe on Windows: Fix the Recorder or Check for Confirmed Malware'
  url: https://malwaretips.com/blogs/remove-soundrec-exe/
  published_utc: '2026-12-07'
  scope_note: The article distinguishes Microsoft's older Store image from historical filename-imitating malware; it does not report compromise of the Microsoft application.
---

# Windows Sound Recorder

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Windows+Sound+Recorder). No NVD CPE was verified for Microsoft Store item 9WZDNCRFHWKN and the Microsoft.WindowsSoundRecorder package. Operating-system or unrelated sound-recorder CPEs are not equivalent.

## Application brief

[Windows Sound Recorder](https://support.microsoft.com/en-us/windows/apps/sound-recorder-app-for-windows-faq) records microphone audio for up to three hours per file and supports playback, organization, and sharing. Microsoft's [Windows guidance](https://www.microsoft.com/en-us/windows/learning-center/voice-recorder-pc) describes its role in recording meetings, notes, and spoken work. The ranked [Store item 9WZDNCRFHWKN](https://www.microsoft.com/en-us/p/windows-sound-recorder/9wzdncrfhwkn) is a Microsoft-supplied Windows application. It was called **Voice Recorder** in Windows 10 and **Sound Recorder** in Windows 11, but package version and image names require endpoint verification.

## Operating system support

The reviewed item targets **Windows**. The sampled `SoundRec.exe` image is a Windows 10 Store build; Microsoft has redesigned the Windows 11 app. The generated process hunt is therefore a positive historical signature, not proof that every current Windows 11 installation will match.

## Endpoint footprint

A [Microsoft Q&A user crash report](https://learn.microsoft.com/en-us/answers/questions/4165437/voice-recorder-crashing) records `SoundRec.exe` at `C:\Program Files\WindowsApps\Microsoft.WindowsSoundRecorder_10.1906.1972.0_x64__8wekyb3d8bbwe\SoundRec.exe`; a [second report](https://learn.microsoft.com/en-us/answers/questions/3749886/faulting-module-name-kernelbase-dll-version-10-0-1) records version 10.2103.28.0 in the same package family. The active hunt requires both image name and family path. Store inventory, package version, and current image metadata are needed to assess newer builds; the absence of this process is not evidence the app is absent.

## Network telemetry

Core recording is local, and no product-specific service hostname was verified for the Store client. Sharing a recording invokes the selected destination and may create network traffic under that other app's identity. Generic Microsoft Store or account connections do not establish Sound Recorder use; correlate microphone permission, package inventory, and recordings with approved user activity.

## Signing certificates

Microsoft is the [Store-listed publisher](https://www.microsoft.com/en-us/p/windows-sound-recorder/9wzdncrfhwkn). The public crash reports do not provide a current Authenticode leaf subject, issuer, serial, or fingerprint. Measure the installed package signature and executable chain before a signer-specific detection.

## Company and iconography

[Microsoft's company facts](https://news.microsoft.com/facts-about-microsoft/) place its founding in **1975** in the **United States**. The Store card uses a microphone and waveform style mark, which helps distinguish it from similarly named third-party recorders in the user interface but is not an endpoint identity control.

## Analyst notes

This app can be normal on managed Windows hosts. Determine whether a recorded file contains meetings, credentials, regulated speech, or confidential discussions before setting retention and sharing policy. A December 2026 [malware review](https://malwaretips.com/blogs/remove-soundrec-exe/) describes older `SoundRec.exe` filename impersonation outside the WindowsApps package. The path guard helps separate that historical malware from the sampled Microsoft app; a lookalike name alone cannot prove either case.

## TPRM intake considerations

**Potential risk.** Microphone capture and sharing can create sensitive audio records without a centrally managed retention path. A local file may be copied into email, chat, or cloud drives, and microphone access may be broader than intended on shared endpoints.

**Questions and evidence to request.** Confirm microphone permission policy, user notice and consent, storage location, encryption and backup, recording retention, allowed sharing destinations, deletion and discovery procedures, update cadence, and whether accessibility features or meeting tools require the app. Ask which Windows 10 and 11 package versions and process images are deployed.

## CVEs published in the past six months

**NVD count: not established.** No exact product CPE was found for a reliable product-specific count. The review window was 2026-06-29 through 2026-12-29 UTC; checked 2026-12-29T23:42:06Z. This is not a claim of zero vulnerabilities.

## Threat intelligence and security research

- [SoundRec.exe on Windows: Fix the Recorder or Check for Confirmed Malware](https://malwaretips.com/blogs/remove-soundrec-exe/) (2026-12-07). The article distinguishes a historical filename-imitating miner from the genuine Microsoft Store package; it does not identify a vulnerability in Sound Recorder.

## Sources

- [Microsoft Store Windows Sound Recorder](https://www.microsoft.com/en-us/p/windows-sound-recorder/9wzdncrfhwkn) (First party; ranked item and publisher; GET reviewed 2026-12-29 UTC)
- [Microsoft Sound Recorder FAQ](https://support.microsoft.com/en-us/windows/apps/sound-recorder-app-for-windows-faq) (First party; recording, permissions, and sharing; GET reviewed 2026-12-29 UTC)
- [Microsoft Windows recording guidance](https://www.microsoft.com/en-us/windows/learning-center/voice-recorder-pc) (First party; product use; GET reviewed 2026-12-29 UTC)
- [Voice Recorder crash report](https://learn.microsoft.com/en-us/answers/questions/4165437/voice-recorder-crashing) (Third-party user report on Microsoft platform; sampled process and full WindowsApps path; GET reviewed 2026-12-29 UTC)
- [Second SoundRec crash report](https://learn.microsoft.com/en-us/answers/questions/3749886/faulting-module-name-kernelbase-dll-version-10-0-1) (Third-party user report on Microsoft platform; corroborates package family; GET reviewed 2026-12-29 UTC)
- [SoundRec.exe malware review](https://malwaretips.com/blogs/remove-soundrec-exe/) (Third party; historical name impersonation, not a product CVE; GET reviewed 2026-12-29 UTC)
- [Microsoft company facts](https://news.microsoft.com/facts-about-microsoft/) (First party; organization date and origin; GET reviewed 2026-12-29 UTC)
