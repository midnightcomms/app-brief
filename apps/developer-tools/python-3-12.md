---
title: Python 3.12
slug: python-3-12
category: developer-tools
summary: Python Software Foundation's CPython 3.12 runtime, with this endpoint hunt scoped to its Microsoft Store package.
vendor: Python Software Foundation
website: https://docs.python.org/3.12/using/windows.html
updated: '2026-12-10'
updated_utc: '2026-12-10T13:17:16Z'
supported_os:
- name: Windows
  scope: Python Software Foundation Microsoft Store desktop package 9NCVDN91XZQP requires Windows 10 or later; other installer channels have different paths.
  source: https://docs.python.org/3.12/using/windows.html
  source_party: first-party
- name: macOS
  scope: Upstream CPython 3.12 can be installed on macOS through a separate installer or source build; it is not the Windows Store package.
  source: https://www.python.org/downloads/release/python-31210/
  source_party: first-party
- name: Linux
  scope: Upstream CPython 3.12 can be installed through source or distribution packages; no Linux endpoint indicator is attributed to the Windows Store identity.
  source: https://docs.python.org/3.12/using/unix.html
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: python3.12.exe
    role: Version-specific executable observed inside the exact 3.12 Store package; require package-path guard because this filename can be used elsewhere
    source: https://github.com/Nuitka/Nuitka/issues/3656
    source_party: third-party
  - value: python.exe
    role: Interpreter executable present in the exact Store package; one report found direct execution denied while its version-specific executable ran
    source: https://github.com/Nuitka/Nuitka/issues/3656
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\PythonSoftwareFoundation.Python.3.12_
    role: Versioned Store MSIX package prefix; validate family suffix qbz5n2kfra8p0 and registration
    source: https://github.com/Nuitka/Nuitka/issues/3656
    source_party: third-party
  domains:
  - value: pypi.org
    role: pip's default public package index; context only because other Python installations and mirrors may be used
    detect: false
    source: https://pip.pypa.io/en/stable/cli/pip_install/
    source_party: first-party
  certificates: []
recent_research:
- title: Python 3.12.16 security release
  url: https://www.python.org/downloads/release/python-31216/
  published_utc: '2026-10-25'
  scope_note: Upstream source-only 3.12 release addresses SSL and archive vulnerabilities; it does not prove the Microsoft Store package includes those fixes.
---

# Python 3.12

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Python+3.12). No exact CPE was verified for Store package PythonSoftwareFoundation.Python.3.12; map upstream CPython CVEs by interpreter version, not the MSIX revision.

## Application brief

[CPython 3.12](https://docs.python.org/3.12/using/windows.html) is a general-purpose interpreter for scripts, package-based development, automation, and application integration. The Python Software Foundation describes its Microsoft Store edition as suitable for interactive Python, scripts, packages, IDLE, and other development environments. This brief hunts the Store product **9NCVDN91XZQP**, which [Microsoft's package-manifest evidence in a winget investigation](https://github.com/microsoft/winget-cli/issues/4098) maps to `PythonSoftwareFoundation.Python.3.12_qbz5n2kfra8p0`. A conventional installer, virtual environment, or embedded copy of Python 3.12 is a different deployment identity.

## Endpoint footprint

A [Nuitka investigation with an installed Python 3.12 Store package](https://github.com/Nuitka/Nuitka/issues/3656) records `C:\Program Files\WindowsApps\PythonSoftwareFoundation.Python.3.12_3.12.2800.0_x64__qbz5n2kfra8p0\python.exe` and directly runs `python3.12.exe` from the same package directory. The reporter observed that direct execution of the packaged `python.exe` was denied in that environment while `python3.12.exe` worked. Both filenames require the package-root guard; either basename alone is weak evidence. Check the full AppX family, product version, process path, and command line. The per-user WindowsApps app execution alias is a launcher path, not the packaged interpreter location.

The [Python Windows guide](https://docs.python.org/3.12/using/windows.html) explains Store aliases and package-specific filesystem behavior. macOS and Linux support refers to separate upstream deployments; no sourced 3.12-specific macOS or Linux image path is included in detections.

## Operating system support

The [Store edition requires Windows 10 or later](https://docs.python.org/3.12/using/windows.html). Python.org distributed [3.12.10 macOS installers](https://www.python.org/downloads/release/python-31210/) and documents [Unix installation](https://docs.python.org/3.12/using/unix.html). Later 3.12 security releases are source-only, so deployment owners must verify how a given OS distribution receives fixes.

## Network telemetry

Python has no fixed destination: user scripts and imported packages can access arbitrary hosts. `pip` uses [PyPI by default](https://pip.pypa.io/en/stable/cli/pip_install/), but it can use private indexes, mirrors, or local files. `pypi.org` is contextual, excluded from generated presence detection, and cannot attribute traffic to this Store package. Correlate destination with the guarded interpreter path, invoked module, package manager configuration, and parent process.

## Signing certificates

The [PSF installation guide](https://docs.python.org/3.12/using/windows.html) tells users to select the Store listing published by **Python Software Foundation**. That is publisher metadata, not a measured Authenticode certificate for this exact installed package. No signer subject, issuer, serial, or fingerprint has been verified; inspect an installed MSIX and executable before signer-based policy.

## Company and iconography

The [Python Software Foundation](https://www.python.org/psf/press-release/pr200103/) was founded in **2001** in the **United States** as the nonprofit steward of Python. The [Store listing](https://www.microsoft.com/en-us/p/python-312/9ncvdn91xzqp) and [Python.org release page](https://www.python.org/downloads/release/python-31210/) provide product name and Python logo references. The PSF publishes this Store package; Linux distributions and other distributors may build and maintain their own CPython packages.

## Analyst notes

Python is a dual-use runtime. Its presence does not identify a script as malicious. The [Nuitka report](https://github.com/Nuitka/Nuitka/issues/3656) illustrates how Store package execution constraints can affect tooling; it is not a compromise report. Review script provenance, command line, imported modules, child processes, persistence, package installs, and egress. Do not infer that an upstream security release patched the installed Store binary without checking its interpreter version and distribution update.

## TPRM intake considerations

**Potential risk.** A general-purpose interpreter can execute arbitrary code, retrieve packages, store credentials in scripts or environments, and contact arbitrary endpoints. Dependency origin, interpreter version, and update ownership are material controls. The security-only 3.12 release stream introduces an additional distribution gap: upstream source fixes may not appear as a new Store binary.

**Questions and evidence to request.** Confirm whether the team needs the Store edition, the actual installed interpreter and MSIX versions, Store update policy, package-index allowlist, dependency inventory and SBOM, script ownership and review, secrets handling, virtual-environment policy, production use, and network egress. Verify remediation against the installed interpreter build, not an upstream release announcement.

## CVEs published in the past six months

**Verified NVD product mentions: at least 2.** These CVEs were published from 2026-06-10 through 2026-12-10 UTC and mention this product explicitly; checked 2026-12-10T13:17:16Z. No current product CPE is mapped, so this is a minimum observed list, not an exhaustive product CVE count. Check the affected edition, OS, and version for each row.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-19553](https://nvd.nist.gov/vuln/detail/CVE-2026-19553) | 2026-09-30 | Missing server-name validation in SSLContext.wrap_bio; verify the affected CPython 3.12 interpreter build. | Not scored |
| [CVE-2026-19445](https://nvd.nist.gov/vuln/detail/CVE-2026-19445) | 2026-09-30 | Use-after-free in server-side SSLContext replacement; NVD lists CPython 3.12.0 through before 3.12.15. | Not scored |

## Threat intelligence and security research

- [Python 3.12.16 security release](https://www.python.org/downloads/release/python-31216/) (First party, 2026-10-25). Upstream source fixes cover certificate trust and archive handling; Store-binary availability is not established.

## Sources

- [Python 3.12 Windows guide](https://docs.python.org/3.12/using/windows.html) (First party)
- [Python 3.12.10 release with macOS installer](https://www.python.org/downloads/release/python-31210/) (First party)
- [Python Unix installation guide](https://docs.python.org/3.12/using/unix.html) (First party)
- [Python Software Foundation founding announcement](https://www.python.org/psf/press-release/pr200103/) (First party)
- [Python 3.12.16 security release](https://www.python.org/downloads/release/python-31216/) (First party)
- [Python Microsoft Store identity](https://www.microsoft.com/en-us/p/python-312/9ncvdn91xzqp) (Third party; Store metadata)
- [Microsoft winget issue mapping Store ID to package family](https://github.com/microsoft/winget-cli/issues/4098) (Third party)
- [Nuitka report with exact Store path and executable](https://github.com/Nuitka/Nuitka/issues/3656) (Third party)
- [pip install index behavior](https://pip.pypa.io/en/stable/cli/pip_install/) (First party)
- [NVD CVE-2026-19445](https://nvd.nist.gov/vuln/detail/CVE-2026-19445) (Third party)
- [NVD CVE-2026-19553](https://nvd.nist.gov/vuln/detail/CVE-2026-19553) (Third party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Python+3.12) (Third party)
