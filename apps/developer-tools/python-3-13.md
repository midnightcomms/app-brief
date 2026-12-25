---
title: Python 3.13
slug: python-3-13
category: developer-tools
summary: Python Software Foundation's 3.13 CPython interpreter, with the Windows Store package scoped for endpoint hunts.
vendor: Python Software Foundation
website: https://www.python.org/downloads/release/python-31316/
updated: '2026-12-25'
updated_utc: '2026-12-25T16:40:36Z'
supported_os:
- name: Windows
  scope: Python Software Foundation Microsoft Store desktop package 9PNRBTZXMB4Z on Windows 10 and later; conventional installers use different paths.
  source: https://docs.python.org/3.13/using/windows.html
  source_party: first-party
- name: macOS
  scope: CPython 3.13 is available for Mac through a separate Python.org installer; it is not the Windows Store package.
  source: https://www.python.org/downloads/release/python-31316/
  source_party: first-party
- name: Linux
  scope: CPython 3.13 can be built or installed on Unix-like systems through separate distribution channels; no Linux package is attributed to the Store identity.
  source: https://docs.python.org/3.13/using/unix.html
  source_party: first-party
windows_process_path_guard: true
indicators:
  binaries:
  - value: python.exe
    role: CPython interpreter executable observed in the exact Python 3.13 Store MSIX package; generic filename requires package-path guard
    source: https://github.com/wazuh/wazuh/issues/37440
    source_party: third-party
  - value: python3.13.exe
    role: Version-specific Store execution alias; its per-user WindowsApps location is not the packaged interpreter path
    detect: false
    source: https://trustedsec.com/blog/operating-inside-the-interpreted-offensive-python
    source_party: third-party
  paths:
  - value: C:\Program Files\WindowsApps\PythonSoftwareFoundation.Python.3.13_
    role: Versioned Microsoft Store MSIX package root containing python.exe; confirm family qbz5n2kfra8p0
    source: https://github.com/wazuh/wazuh/issues/37440
    source_party: third-party
  domains:
  - value: pypi.org
    role: Default Python Package Index used by pip unless overridden; package traffic does not prove this interpreter is installed
    detect: false
    source: https://pip.pypa.io/en/stable/cli/pip_install/
    source_party: first-party
  certificates: []
recent_research:
- title: Syscollector reports a wrong package name for Microsoft Store packages with multiple sub-applications
  url: https://github.com/wazuh/wazuh/issues/37440
  published_utc: '2026-07-07'
  scope_note: Wazuh investigated missed vulnerability alerts for this exact Store package because its inventory reported a pip sub-app name and MSIX revision instead of Python 3.13 and interpreter version.
---

# Python 3.13

## CPE and vulnerability identity

NVD CPE: **No exact product CPE found**. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Python+3.13). NVD records name upstream CPython 3.13, but no exact CPE-to-version mapping was verified for the PythonSoftwareFoundation.Python.3.13 Microsoft Store MSIX. Match CVEs to interpreter product version, not MSIX revision.

## Application brief

[Python 3.13](https://www.python.org/downloads/release/python-31316/) is a general-purpose CPython runtime used for scripts, development tools, local automation, and embedded application workflows. The [Python Software Foundation's Windows guide](https://docs.python.org/3.13/using/windows.html) describes its Microsoft Store package as a user-installable interpreter that exposes `python`, `pip`, and IDLE commands, including version-suffixed aliases. The Store install is a specific distribution channel with MSIX registration and private app data. A `python.exe` process could instead be a conventional Python.org install, a virtual environment, another vendor bundle, or a different version; version and package path are necessary to attribute it here.

## Endpoint footprint

A [July 2026 Wazuh issue with a customer inventory sample](https://github.com/wazuh/wazuh/issues/37440) records the Store root `C:\Program Files\WindowsApps\PythonSoftwareFoundation.Python.3.13_3.13.3824.0_x64__qbz5n2kfra8p0` and identifies the packaged `python.exe` as the source of the interpreter product version. The MSIX includes `Pip`, `Python`, and `PythonW` sub-applications. The generated Windows process hunt pairs `python.exe` with the package prefix; verify the full family suffix, AppX registration, and executable product version. This Wazuh sample is exact package evidence, not proof that every Store version has the same internal directory layout.

The [Python Windows guide](https://docs.python.org/3.13/using/windows.html) warns that app execution aliases can point to different Python installations and that Store app writes may be redirected into per-user package storage. A [TrustedSec analysis](https://trustedsec.com/blog/operating-inside-the-interpreted-offensive-python) shows a `python3.13.exe` alias under `AppData\Local\Microsoft\WindowsApps\PythonSoftwareFoundation.Python.3.13_qbz5n2kfra8p0`; that alias is context only and not the package's `python.exe` file. macOS and Linux distributions of CPython 3.13 have separate installation paths; no package-specific process/path claim for those OSes is made here.

## Operating system support

The exact Store package targets [Windows 10 and later](https://docs.python.org/3.13/using/windows.html). Python.org also provides [macOS releases](https://www.python.org/downloads/release/python-31316/) and [Unix installation guidance](https://docs.python.org/3.13/using/unix.html) for the 3.13 runtime. A macOS or Linux `python3.13` executable is an upstream-version observation, not evidence that Store ID 9PNRBTZXMB4Z is installed.

## Network telemetry

The interpreter has no fixed application destination: scripts and libraries can contact arbitrary hosts. `pip` uses [PyPI by default](https://pip.pypa.io/en/stable/cli/pip_install/), but users can configure a different index, a mirror, or an offline wheelhouse. Traffic to `pypi.org` is context only and may originate from another interpreter. Investigate Python process image path, command line, script or module, parent process, package-index configuration, and destination together.

## Signing certificates

The [Python Windows documentation](https://docs.python.org/3.13/using/windows.html) instructs users to choose the Store listing published by **Python Software Foundation**. That is publisher metadata, not a measured Authenticode signer for this packaged `python.exe`. The [TrustedSec article](https://trustedsec.com/blog/operating-inside-the-interpreted-offensive-python) discusses signatures on a Python executable but does not bind a certificate fingerprint to this exact Store package. Signer subject, issuer, serial, and fingerprint remain unverified; inspect an installed MSIX and executable before allowlisting.

## Company and iconography

The [Python Software Foundation](https://www.python.org/psf/press-release/pr200103/) was founded in 2001 in the United States as the nonprofit steward of Python. The [Microsoft Store identity](https://www.microsoft.com/en-us/p/python-313/9pnrbtzxmb4z) and [Python.org release page](https://www.python.org/downloads/release/python-31316/) are icon and branding references. The Store package is published by the PSF, while community packages, virtual environments, and embedded Python copies may have different distributors and maintenance owners.

## Analyst notes

Python is a dual-use runtime. Presence of the Store interpreter does not identify a script as malicious, and use of Python by an adversary does not prove this package was installed. [TrustedSec's offensive-use discussion](https://trustedsec.com/blog/operating-inside-the-interpreted-offensive-python) is historical context, not a current threat report about the Store package. Review the child process tree, command line, script provenance, imported modules, package installs, persistence, and network destinations. [Wazuh's 2026 inventory issue](https://github.com/wazuh/wazuh/issues/37440) is especially relevant: a scanner may report the MSIX as `pip (Python 3.13)` and mistake `3.13.3824.0` for interpreter version `3.13.14`, suppressing correct vulnerability matching.

## TPRM intake considerations

**Potential risk.** A general-purpose interpreter can execute arbitrary user or downloaded code, install packages, open network connections, and store credentials in development environments. Store packaging changes file and registry virtualization, but does not confine all Python scripts to harmless behavior. Supply-chain exposure depends on selected package indexes, dependencies, scripts, and update ownership.

**Questions and evidence to request.** Identify the approved install channel, actual `python.exe` product version, Store auto-update policy, interpreter owner, package-index allowlist, dependency review and SBOM, virtual-environment policy, script-signing or repository controls, secrets handling, network egress, extension modules, and whether execution is needed on production endpoints. Validate security inventory by interpreter version rather than MSIX revision, and map PSF fixes to the installed build before concluding a CVE is remediated.

## CVEs published in the past six months

**Verified NVD product mentions: at least 2.** These CVEs were published from 2026-06-25 through 2026-12-25 UTC and mention this product explicitly; checked 2026-12-25T16:29:28Z. No current product CPE is mapped, so this is a minimum observed list, not an exhaustive product CVE count. Check the affected edition, OS, and version for each row.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-19553](https://nvd.nist.gov/vuln/detail/CVE-2026-19553) | 2026-09-30 | CPython ssl context handling could skip hostname verification when a TLS server name was missing; NVD lists 3.13.0 through before 3.13.16. | 7.6 (v4.0, HIGH) |
| [CVE-2026-19445](https://nvd.nist.gov/vuln/detail/CVE-2026-19445) | 2026-09-30 | A TLS server using a replacement SSLContext in sni_callback could crash or use freed memory; NVD lists CPython 3.13.0 through before 3.13.16. | 9.2 (v4.0, CRITICAL) |

## Threat intelligence and security research

- [Syscollector reports a wrong package name for Microsoft Store packages with multiple sub-applications](https://github.com/wazuh/wazuh/issues/37440) (Third party, 2026-07-07). The exact Python 3.13 MSIX was misnamed and misversioned by a vulnerability-inventory collector, preventing correct alerts. This is a detection and asset-inventory failure report, not a compromise of the PSF Store release.

## Sources

- [Python 3.13 Windows Store documentation](https://docs.python.org/3.13/using/windows.html) (First party)
- [Python 3.13 release](https://www.python.org/downloads/release/python-31316/) (First party)
- [Python Unix installation guidance](https://docs.python.org/3.13/using/unix.html) (First party)
- [Python Software Foundation founding announcement](https://www.python.org/psf/press-release/pr200103/) (First party)
- [Microsoft Store identity](https://www.microsoft.com/en-us/p/python-313/9pnrbtzxmb4z) (Third party; Store metadata)
- [Exact Store package and inventory-error investigation](https://github.com/wazuh/wazuh/issues/37440) (Third party)
- [Version-specific Store execution alias analysis](https://trustedsec.com/blog/operating-inside-the-interpreted-offensive-python) (Third party; historical)
- [pip package-index behavior](https://pip.pypa.io/en/stable/cli/pip_install/) (First party)
- [NVD CVE-2026-19445](https://nvd.nist.gov/vuln/detail/CVE-2026-19445) (Third party)
- [NVD CVE-2026-19553](https://nvd.nist.gov/vuln/detail/CVE-2026-19553) (Third party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Python+3.13) (Third party)
