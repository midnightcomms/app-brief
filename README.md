---
category: documentation
title: AppBrief
---

# AppBrief

AppBrief is a static, searchable catalog of application presence intelligence. Each profile is Markdown with a required `category` and source-linked indicators. The first cohort covers five products from [G2's 2026 RMM selection](https://learn.g2.com/best-rmm-software): NinjaOne, Acronis Cyber Platform, Atera, Datto RMM, and TeamViewer. This is an editorial selection, not a market-share ranking.

Each reviewed profile displays its sourced operating system support, process names, folders, network destinations, and verified certificate files on the page. OS entries distinguish endpoint agents from mobile apps, MDM, and agentless integrations. Its Sigma and Microsoft Defender for Endpoint KQL templates can be read in the browser and downloaded as original files. The briefs include a TPRM intake section with product-specific risk scenarios and evidence requests. A hit is an inventory lead; it does not establish maliciousness. Do not turn a name, domain, or certificate observation into an allowlist without validating it in your environment.

## Add an application

```bash
python scripts/new_app.py --domain example.com --category rmm
# or
python scripts/new_app.py --name 'Example App' --website https://example.com/ --category rmm
```

This creates a draft in `drafts/`. Research vendor documentation, fill the brief and YAML indicators, and move the file to `apps/`. A domain or name alone cannot establish binaries, paths, certificate subjects, or agent traffic reliably; the publication gate requires source links and rejects incomplete profiles. Detections are generated from reviewed evidence.

```bash
python -m pip install -r requirements.txt
python scripts/catalog.py generate
python scripts/schema_check.py                 # live Microsoft Learn check before each batch
python scripts/lint.py
dotnet run --project tools/KqlLint/KqlLint.csproj -- generated
sigma check --fail-on-error --fail-on-issues generated
python scripts/catalog.py build
```

For an offline local linter smoke test only, use `python scripts/lint.py --schema schema/defender-fixture.json --allow-fixture`. Building the publishable site requires a fresh live schema check. The GitHub workflow always runs that check.

## Publishing

Set repository Pages source to **GitHub Actions**. On every pull request and main branch push, the workflow fetches the current [Microsoft Defender advanced hunting schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-schema-tables), validates the catalog and generated artifacts, parses KQL with Microsoft's Kusto parser, and checks Sigma with pySigma. A main branch push deploys only after all checks pass. The site is static, with local search and category filtering; no visitor input is sent to a server.

See [architecture](docs/architecture.md), [validation](docs/schema-and-validation.md), and [contributing](docs/contributing.md).
