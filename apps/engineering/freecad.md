---
title: FreeCAD
slug: freecad
category: engineering
summary: Parametric 3D CAD modeler with extensible workbenches, Python automation, and FCStd projects.
vendor: The FreeCAD Team
website: https://www.freecad.org/
updated: '2026-12-07'
updated_utc: '2026-12-07T01:02:06Z'
supported_os:
- name: Windows
  scope: Official desktop availability; no executable path for this OS was reviewed here.
  source: https://www.freecad.org/download/
  source_party: first-party
- name: macOS
  scope: Official Mac build; the installed app launcher hands off to the running image listed below.
  source: https://www.freecad.org/download/
  source_party: first-party
- name: Linux
  scope: Reviewed Flathub desktop package; process and path are scoped to this build.
  source: https://flathub.org/apps/org.freecad.FreeCAD
  source_party: third-party
indicators:
  binaries: []
  paths: []
  domains: []
  certificates: []
platform_indicators:
  Linux:
    processes:
    - value: FreeCAD
      role: Reviewed Flathub launch process
      source: https://github.com/flathub/org.freecad.FreeCAD/blob/master/org.freecad.FreeCAD.yaml
      source_party: third-party
    paths:
    - value: /app/freecad/bin/FreeCAD
      role: Reviewed Flathub launch executable image
      source: https://github.com/flathub/org.freecad.FreeCAD/blob/master/org.freecad.FreeCAD.yaml
      source_party: third-party
    - value: ~/.var/app/org.freecad.FreeCAD/
      role: Flatpak per-app user data and configuration root; context only
      source: https://docs.flatpak.org/en/latest/conventions.html
      source_party: third-party
      detect: false
  macOS:
    processes:
    - value: freecad
      role: Running Mac FreeCAD image after app launcher handoff in current bundle layout
      source: https://github.com/FreeCAD/FreeCAD/issues/32955
      source_party: third-party
    paths:
    - value: /Applications/FreeCAD.app/Contents/Resources/bin/freecad
      role: Running FreeCAD Mac image in project issue crash report
      source: https://github.com/FreeCAD/FreeCAD/issues/30836
      source_party: third-party
    - value: /Applications/FreeCAD.app/Contents/MacOS/FreeCAD
      role: Mac application launcher stub installed by FreeCAD bundle script; context only
      source: https://github.com/FreeCAD/FreeCAD-Bundle/blob/main/conda/osx/create_bundle.sh
      source_party: first-party
      detect: false
recent_research:
- title: XXE file read and SSRF via external entity injection in Document.xml SAX parser
  url: https://github.com/FreeCAD/FreeCAD/security/advisories/GHSA-cp6c-87x9-xf49
  published_utc: '2026-07-23'
  scope_note: FreeCAD advisory on crafted FCStd archives; patched in 1.1.2 according to the advisory.
---

# FreeCAD

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:freecad:freecad:*:*:*:*:*:*:*:*`, `cpe:2.3:a:freecad_project:freecad:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=FreeCAD). NVD has the product family a:freecad:freecad, a:freecad_project:freecad; match affected versions to the installed Flathub build. Recent product-specific CVEs were verified from NVD descriptions because the reviewed family query did not return them.

## Application brief

FreeCAD builds parametric solids and assemblies from editable feature history, sketches, and Python-backed workbenches. FCStd project files are ZIP containers with XML and resource entries. Recent advisories describe file write, XXE, and code execution paths when crafted projects are opened. [Official product](https://www.freecad.org/) (First party); [exact Flathub listing](https://flathub.org/apps/org.freecad.FreeCAD) (Third party).

## Operating system support

- **Windows:** Official desktop availability; no executable path for this OS was reviewed here. [Source](https://www.freecad.org/download/) (first-party).
- **macOS:** Official desktop availability; no executable path for this OS was reviewed here. [Source](https://www.freecad.org/download/) (first-party).
- **Linux:** Reviewed Flathub desktop package; process and path are scoped to this build. [Source](https://flathub.org/apps/org.freecad.FreeCAD) (third-party).

## Endpoint footprint

The [FreeCAD Mac bundle script](https://github.com/FreeCAD/FreeCAD-Bundle/blob/main/conda/osx/create_bundle.sh) places a `FreeCAD` launcher in `FreeCAD.app/Contents/MacOS/` (first-party). A [current project issue](https://github.com/FreeCAD/FreeCAD/issues/32955) explains that the launcher hands off to `Contents/Resources/bin/freecad`, the running process; a [macOS issue report](https://github.com/FreeCAD/FreeCAD/issues/30836) records `/Applications/FreeCAD.app/Contents/Resources/bin/freecad` (third-party reports; reviewed 2026-12-06T21:22:09Z). Detect the lowercase running image; the launcher path is context only. Bundle names and install roots may vary for weekly or user-moved builds.

The reviewed [Flatpak manifest](https://github.com/flathub/org.freecad.FreeCAD/blob/master/org.freecad.FreeCAD.yaml) declares `FreeCAD` as its launch command. The Linux process inventory includes `FreeCAD`, with executable path `/app/freecad/bin/FreeCAD`. The Flatpak per-app data and configuration root is `~/.var/app/org.freecad.FreeCAD/` under the [documented Flatpak convention](https://docs.flatpak.org/en/latest/conventions.html); this data directory is context only and is excluded from process-path detections. Other installation formats and versions can have different executable paths.

## Network telemetry

CAD work can be offline, but imported resources, add-on managers, scripts, and hostile project-file behavior can create network events. No stable product domain was promoted; investigate destinations in conjunction with the FreeCAD process and opened FCStd file.

## Signing certificates

No product-specific signing certificate subject, serial number, or fingerprint was verified for this Linux Flatpak build. The publisher shown by Flathub is **The FreeCAD Team** [on the package listing](https://flathub.org/apps/org.freecad.FreeCAD) (Third party); that display name is not a cryptographic signer assertion. Verify the remote, package ID, revision, and binary hash on the endpoint.

## Company and iconography

The FreeCAD Team is the entity used for this brief's founding or project history. The sourced project year is 2002; country of origin is Germany. [History source](https://github.com/FreeCAD/FreeCAD-documentation/blob/main/wiki/Manual_Introduction.md) (First party). The [Flathub package page](https://flathub.org/apps/org.freecad.FreeCAD) (Third party) displays the current application icon; confirm its version and branding against the installed package before using icon appearance as evidence.

## Analyst notes

The reviewed Flathub manifest symlinks /app/bin/FreeCAD to /app/freecad/bin/FreeCAD. NVD product mentions from 2026 are not associated with the searched CPE families; the CVE table is a minimum observed list. The generated Defender KQL and Sigma templates use the sourced Linux process and path; they are presence leads, not a maliciousness verdict. LogScale generation depends on a sourced compatible event field mapping and is not inferred from this package name alone.

## TPRM intake considerations

**Potential risk.** Classify engineering drawings and intellectual property, require vetted add-ons/macros, inspect external FCStd submissions, restrict project-file handling, and verify security fixes at or beyond versions named in advisories.

**Intake evidence to request.** Capture the business owner, approved use, data classification, installation source and revision, license, update owner, security contact, incident-reporting route, and offboarding process. For this Flatpak, review effective permissions and user overrides alongside the package manifest.

## CVEs published in the past six months

**Verified NVD product mentions: at least 6.** These CVEs were published from 2026-06-06 through 2026-12-06 UTC and mention this product explicitly; checked 2026-12-06T18:55:02Z. Product mentions were reviewed alongside the mapped CPE family, so this is a minimum observed list, not an exhaustive product CVE count. Check the affected edition, OS, and version for each row.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-34789](https://nvd.nist.gov/vuln/detail/CVE-2026-34789) | 2026-08-17 | FreeCAD is a free and open-source multiplatform 3D parametric modeler. Prior to 1.1.2, src/App/PropertyPythonObject.cpp in PropertyPythonObject::Restore() passes the attacker-controlled module attribute from serialized PropertyPythonObject XML directly to PyImport_ImportModule() while restoring a crafted FCStd document, which executes module-level Python… | 7.0 (v3.1, HIGH) |
| [CVE-2026-34399](https://nvd.nist.gov/vuln/detail/CVE-2026-34399) | 2026-08-17 | FreeCAD is a free and open-source multiplatform 3D parametric modeler. From 0.19 until 1.1.1, FreeCAD's BIM Workbench contains an eval() call on untrusted data from SVG template files. When a user creates a TechDraw page from a malicious SVG template, arbitrary Python code executes. The vulnerable code is in src/Mod/BIM/bimcommands/BimTDPage.py (line… | 7.8 (v3.1, HIGH) |
| [CVE-2026-34398](https://nvd.nist.gov/vuln/detail/CVE-2026-34398) | 2026-08-17 | FreeCAD is a free and open-source multiplatform 3D parametric modeler. From 0.19 until 1.1.1, src/Mod/BIM/bimcommands/BimProjectManager.py in the BIM Project Manager Load Template flow passes attacker-controlled FCStd Meta property values for wpposition, wpu, wpv, and wpaxis directly to eval(), allowing arbitrary Python code execution when a user loads a… | 7.8 (v3.1, HIGH) |
| [CVE-2026-73235](https://nvd.nist.gov/vuln/detail/CVE-2026-73235) | 2026-08-11 | FreeCAD is a free and open-source multiplatform 3D parametric modeler. Prior to 1.1.2, the Xerces SAX2 XMLReader constructed in src/Base/Reader.cpp by Base::XMLReader::XMLReader() parses attacker-controlled Document.xml from a crafted .FCStd archive without disabling default external entity resolution or external DTD loading. When Document::restore()… | 6.1 (v3.1, MEDIUM) |
| [CVE-2026-73234](https://nvd.nist.gov/vuln/detail/CVE-2026-73234) | 2026-08-11 | FreeCAD is a free and open-source multiplatform 3D parametric modeler. Prior to 1.1.2, PropertyFileIncluded::Restore() in src/App/PropertyFile.cpp concatenates an attacker-controlled file or data attribute from Document.xml with the document transient path without rejecting directory components, absolute paths, or parent traversal. A crafted .FCStd… | 7.8 (v3.1, HIGH) |
| [CVE-2026-73233](https://nvd.nist.gov/vuln/detail/CVE-2026-73233) | 2026-08-11 | FreeCAD is a free and open-source multiplatform 3D parametric modeler. Prior to 1.1.2, the FEM Displacement Constraint task dialog in src/Mod/Fem/Gui/TaskFemConstraintDisplacement.cpp passes the xDisplacementFormula, yDisplacementFormula, and zDisplacementFormula fields of a Fem::ConstraintDisplacement object through… | 8.5 (v4.0, HIGH) |

## Threat intelligence and security research

- [XXE file read and SSRF via external entity injection in Document.xml SAX parser](https://github.com/FreeCAD/FreeCAD/security/advisories/GHSA-cp6c-87x9-xf49) (2026-07-23 UTC): FreeCAD advisory on crafted FCStd archives; patched in 1.1.2 according to the advisory.

## Sources

- [FreeCAD Flathub package and icon](https://flathub.org/apps/org.freecad.FreeCAD) (Third party)
- [Flatpak build manifest and launch command](https://github.com/flathub/org.freecad.FreeCAD/blob/master/org.freecad.FreeCAD.yaml) (Third party)
- [Flatpak per-app directory convention](https://docs.flatpak.org/en/latest/conventions.html) (Third party)
- [Official platform downloads](https://www.freecad.org/download/) (First party)
- [Publisher or project history](https://github.com/FreeCAD/FreeCAD-documentation/blob/main/wiki/Manual_Introduction.md) (First party)
- [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=FreeCAD) (Third party)
- [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) (First party)
