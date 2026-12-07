---
title: Python Install Manager
slug: python-install-manager
category: developer-tools
summary: Python Software Foundation's Windows MSIX for installing, updating, and launching per-user Python runtimes.
vendor: Python Software Foundation
website: https://docs.python.org/3/using/windows.html
updated: '2026-12-07'
updated_utc: '2026-12-07T01:03:00Z'
supported_os:
- name: Windows
  scope: Windows desktop MSIX, including Microsoft Store product 9NQ7512CXL7T; Python.org MSIX and MSI distributions have different package and alias layouts.
  source: https://docs.python.org/3/using/windows.html
  source_party: first-party
indicators:
  binaries:
  - value: pymanager.exe
    role: Manager CLI executable observed in the Store package and its app-execution alias directory
    source: https://github.com/python/pymanager/issues/371
    source_party: third-party
  - value: py.exe
    role: Command alias used by the manager but also by the legacy Python launcher; context only
    detect: false
    source: https://docs.python.org/3/using/windows.html
    source_party: first-party
  paths:
  - value: C:\Program Files\WindowsApps\PythonSoftwareFoundation.PythonManager_
    role: Versioned manager MSIX package root observed on a Store install; confirm the qbz5n2kfra8p0 Store family
    source: https://github.com/python/pymanager/issues/371
    source_party: third-party
  domains:
  - value: www.python.org
    role: Official runtime index and download host used by the manager, shared with other Python activity; context only
    detect: false
    source: https://docs.python.org/3/using/windows.html
    source_party: first-party
  certificates: []
recent_research: []
---

# Python Install Manager

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:python:pymanager:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=pymanager). The python:pymanager application family matches the Python Install Manager. NVD's CVE-2026-5271 configuration includes version 26.0; that April 2026 publication is outside the current six-month window. CPython runtimes and pip packages are separate products. Recheck the CPE API before publication.

## Application brief

The [Python Install Manager](https://docs.python.org/3/using/windows.html) installs, updates, selects, and launches per-user Python runtimes on Windows. Its command aliases include `py`, `python`, and `pymanager`; `py install` can download a runtime and `py list` can enumerate available installs. The manager can create global script aliases for installed Python packages. The [official documentation](https://docs.python.org/3/using/windows.html) maps the Microsoft Store product ID `9NQ7512CXL7T` to its MSIX distribution and distinguishes the Store package family from a Python.org MSIX. Installing the manager does not prove that a runtime, development tool, or package was installed later.

## Endpoint footprint

A [user-provided diagnostic on the Python project's issue tracker](https://github.com/python/pymanager/issues/371) (Third party) shows `pymanager.exe` under the Store alias folder `C:\Users\adria\AppData\Local\Microsoft\WindowsApps\PythonSoftwareFoundation.PythonManager_qbz5n2kfra8p0\` and a package configuration under `C:\Program Files\WindowsApps\PythonSoftwareFoundation.PythonManager_26.2.240.0_x64__qbz5n2kfra8p0\`. The detector uses the version-independent Program Files package-name prefix, which can also cover the Python.org MSIX family; verify the full AppX package family suffix to attribute a hit to the Store chart ID.

The [Python documentation](https://docs.python.org/3/using/windows.html) independently identifies the Store alias family `PythonSoftwareFoundation.PythonManager_qbz5n2kfra8p0`, versus `PythonSoftwareFoundation.PythonManager_3847v3x7pw1km` for Python.org. `py.exe` and `python.exe` can resolve to a manager alias, a legacy launcher, or an installed runtime depending on PATH and app-execution-alias state, so they are not standalone presence rules. Per-user runtimes may reside under `%LOCALAPPDATA%\Python\`; that folder is a managed-runtime footprint, not the MSIX process path.

## Operating system support

This profile covers the [Windows manager](https://docs.python.org/3/using/windows.html) and the exact Store desktop package. Python itself is cross-platform, but the Windows Install Manager MSIX does not imply a manager binary on macOS or Linux. The official docs note a separate MSI route for environments where MSIX cannot be deployed; that route is outside this Store chart identity.

## Network telemetry

The manager can obtain an index and runtime packages from [Python.org URLs documented by the Python project](https://docs.python.org/3/using/windows.html), including `www.python.org/ftp/python/index-windows.json`. The host is shared by documentation, downloads, browsers, and other Python tools, so it is context only. A process-bound network hunt can show destinations contacted by `pymanager.exe`, but no domain-only rule is issued for installation. Enterprise policy can configure alternate indexes and signed index requirements; inspect the actual manager configuration before treating a destination as expected.

## Signing certificates

The [Store listing](https://www.microsoft.com/en-us/p/python-install-manager/9nq7512cxl7t) identifies the Python Software Foundation as publisher. The docs discuss a `CN=Python Software Foundation` certificate requirement for **runtime-index catalogs**, which is not evidence of the installed `pymanager.exe` signer. No package-specific executable certificate subject, serial, or fingerprint was verified for this Store build. Inspect the installed package and binary trust chain before an allowlist decision.

## Company and iconography

The [Python Software Foundation announced its launch in March 2001](https://www.python.org/psf/press-release/pr200103/) from Long Beach, California. It is a nonprofit steward of Python's intellectual property and distribution, as its [about page](https://www.python.org/psf/about/) explains. The [Store listing](https://www.microsoft.com/en-us/p/python-install-manager/9nq7512cxl7t) is the current product-icon reference; the [PSF logo collection](https://www.python.org/community/logos/) describes organization and language marks, which should not be substituted for a verified Store package icon. Determine applicable support and procurement terms for the organization's actual distribution channel.

## Analyst notes

The manager's package installation, a `pymanager.exe` process, a Python runtime, and a `pip` package are different presence claims. Confirm the exact AppX package family, version, install source, and user context. The [PSF's April 2026 advisory](https://mail.python.org/archives/list/security-announce%40python.org/message/BFWFLBFMVLHH2EGXMAHR7ZT6QZHCAPS2/) describes a module-search-path flaw in **version 26.0 script aliases**, fixed in 26.1; refresh generated aliases after updating as the advisory directs. Its April publication is outside the six-month CVE table, but affected installations still warrant version checks.

## TPRM intake considerations

**Potential risk.** The manager can install and update executable runtimes, create command aliases, and connect to configured package indexes. These capabilities can introduce unapproved versions and supply-chain exposure, especially if users run code from untrusted projects. The product itself is an open-source distribution tool, not a hosted business service.

**Questions and evidence to request.** Define approved Python versions, install channels, runtime indexes and mirrors, network egress, signature verification, managed configuration, per-user versus shared installs, package provenance, vulnerability patch cadence, alias and PATH policy, audit telemetry, and removal. Verify whether the Store MSIX, Python.org MSIX, or MSI is deployed, including the exact package family and signer. Review developer training for untrusted repositories and generated script aliases; separate runtime and third-party package risk from the manager's own CVEs.

## CVEs published in the past six months

**NVD count for mapped CPE: 0.** CVEs published from 2026-06-05 through 2026-12-05 UTC and associated with the mapped CPE family; checked 2026-12-05T22:59:43Z. Check the CPE scope note above before applying this count to a specific product edition or endpoint. The count can change as NVD records are enriched.

## Threat intelligence and security research

No product-specific security or malware research published within the past six months was verified for the official Python Install Manager. The March/April 2026 advisory is documented in Analyst notes as historical context; CPython and PyPI package incidents are separate products.

## Sources

- [Python Windows install-manager documentation, Store ID, aliases, paths, and index configuration](https://docs.python.org/3/using/windows.html) (First party)
- [Exact Microsoft Store product](https://www.microsoft.com/en-us/p/python-install-manager/9nq7512cxl7t) (Third party; Store metadata)
- [Store-family path and executable observation in project issue 371](https://github.com/python/pymanager/issues/371) (Third party, user diagnostic)
- [PSF founding announcement](https://www.python.org/psf/press-release/pr200103/) (First party)
- [PSF organization overview](https://www.python.org/psf/about/) (First party)
- [Official Python and PSF logos](https://www.python.org/community/logos/) (First party)
- [PSF historical manager security advisory](https://mail.python.org/archives/list/security-announce%40python.org/message/BFWFLBFMVLHH2EGXMAHR7ZT6QZHCAPS2/) (First party)
- [CVE-2026-5271 CPE configuration mirror](https://app.opencve.io/cve/CVE-2026-5271) (Third party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=pymanager) (Third party)
