---
category: documentation
title: Defender schema and publication validation
---

# Defender schema and publication validation

The authoritative field source is Microsoft's [advanced hunting schema index](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables) and its linked pages for [DeviceProcessEvents](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-deviceprocessevents-table), [DeviceNetworkEvents](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-devicenetworkevents-table), and [DeviceFileCertificateInfo](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-devicefilecertificateinfo-table). The workflow fetches those pages on **every validation batch**, verifies the index links, parses the column tables, checks every field used by the templates, and records URLs and SHA-256 hashes in `schema/current.json`. The build publishes this record as `schema-provenance.json` for audit. Network failures or page changes stop publication.

`scripts/lint.py` requires a live check less than 24 hours old, a category in every repository Markdown file, complete profile metadata, source URLs for indicators, deterministic generated files, and valid Sigma structure. It rejects local schema fixtures during publication. The workflow then runs Microsoft's [Kusto.Language parser](https://learn.microsoft.com/en-us/kusto/api/netfx/kusto-language-parse-queries) for KQL syntax and [Sigma CLI](https://github.com/SigmaHQ/sigma-cli) for Sigma parsing and validation. Kusto.Language is a syntax checker; the Defender schema pages are the authority for table and column names. KQL still needs a live Defender tenant for execution testing, which this public repository does not have.

Each profile must also include sourced operating system entries, a TPRM intake section, and an explicit certificate list, which can be empty when the available sources do not establish a certificate identity. An OS entry records its name, supported product or agent scope, and vendor source. Certificate entries require a source, subject, issuer, serial, SHA-256 fingerprint, and expiry. The generated page escapes all detection code before displaying it in collapsible previews; each preview links to the original downloadable file. Context-only indicators remain visible in the page inventory but are excluded from generated filters.

The signing hunt joins process `SHA1` to `DeviceFileCertificateInfo`, as [Microsoft's process table guidance](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-deviceprocessevents-table) recommends. `InitiatingProcessSignerType` refers to the parent/initiating process and is not used to attribute the new agent process.
