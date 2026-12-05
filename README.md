---
category: documentation
title: AppBrief
---

# AppBrief

AppBrief is a static, searchable catalog of application presence intelligence. The current catalog covers 50 workplace endpoint applications and 50 prominent generative AI web products across nine categories. Each profile is Markdown in `apps/<category>/` with a required `category`, an exact UTC content-update timestamp, and source-linked indicators. The [selection methodology](docs/selection-methodology.md) explains the separate cohorts and their limitations.

Each reviewed profile displays its access platform or sourced operating system support, process names, documented folders, network destinations, and verified certificate files on the page. When a fixed destination, path, or current certificate cannot be established, the page says so. Endpoint profiles have process, process-attributed network activity, and signing hunts. Web-only AI profiles have exact-host Defender network and Sigma DNS searches, with no invented browser process or local certificate attribution. Templates can be read in the browser and downloaded. The briefs include TPRM intake considerations. A hit is an inventory lead; it does not establish authenticated use or maliciousness.

## Add an application

```bash
python scripts/new_app.py --domain example.com --category rmm
# or
python scripts/new_app.py --name 'Example App' --website https://example.com/ --category rmm
# browser-only service
python scripts/new_app.py --name 'Example AI' --website https://ai.example.com/ --category ai-tools --web
```

This creates a draft in `drafts/`. Research vendor documentation, fill the brief and YAML indicators, and move the file to `apps/<category>/`. A domain or name alone cannot establish binaries, paths, certificate subjects, or agent traffic reliably; the publication gate requires source links and rejects incomplete profiles. Detections are generated from reviewed evidence.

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
