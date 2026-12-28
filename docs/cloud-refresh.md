---
category: documentation
title: Daily cloud ranking refresh
---

# Daily cloud ranking refresh

[GitHub Actions](../.github/workflows/daily-rankings.yml) refreshes the ranking snapshots every day at **09:17 UTC**. It runs on GitHub-hosted runners; a local computer does not need to stay on. The workflow can also be started with **Run workflow** in the repository's Actions tab.

Changing the workflow file on `main` runs one immediate verification cycle. Other repository pushes do not start a ranking refresh.

The read-only collection job fetches the existing official Windows PC, Mac, Flathub, workplace-adoption, and website-chart sources. Its fixed-host HTTPS fetchers make GET requests, reject cross-host redirects, and treat source text as data. The source validators require exact desktop package classifications and consistent product identities. Before publication, the workflow checks Microsoft's live Defender XDR schema, the catalog and source Markdown, every generated KQL field and LogScale query, all KQL with Microsoft's Kusto parser, and Sigma with pySigma. It builds the static site from the verified workspace.

Microsoft Store chart requests use HTTP/1.1. Windows chart pages are collected one at a time, and Store page starts are paced at least one second apart across the base and Asia cohorts. A failed transport, timeout, or unexpected HTTP response is retried against the same pinned URL with bounded backoff; chart offset, page size, desktop package, and product identity checks still fail closed.

If those transport retries still fail for a Microsoft Store chart, the job may carry forward its last verified Windows or Asia snapshot for at most 14 days. It emits a GitHub Actions warning and keeps that snapshot's original UTC source date; refreshed Mac, Linux, workplace, and web sources can still publish. A missing, malformed, older, or product-invalid cache cannot authorize a new chart. Source format and identity failures still stop the run. Cards and `catalog.json` expose each source's actual snapshot date so the site never presents a carried-forward ranking as a fresh Microsoft fetch.

The live Defender schema check writes to the runner's temporary directory. It is consumed by the linter during that run and does not change the tracked `schema/current.json` cache or the publishable file set.

Only `data/rankings/*.json`, `ranked-apps/**/*.md`, and `ranked-asia/**/*.md` may change in an automatic run. A second job restores the verified artifact into a fresh checkout, repeats the source-scope and catalog checks, commits only those ranking files to `main`, and deploys the already validated site. It refuses deployment if `main` moves between the commit and deployment. If a chart identity, source format, gate, push, or deployment check fails, the workflow stops without deploying the candidate site. The previous live site remains available; inspect the failed Actions run before retrying.

The ordinary Pages workflow also checks that its triggering commit is still `main` immediately before deployment. If a verified ranking commit arrived while Pages was testing an older commit, Pages skips that stale artifact; the ranking workflow deploys its own validated artifact.

Chart membership can change without an analyst update. When a reviewed product leaves a chart, its research link stays on file for a possible later return but has no live card. A changed Store locale or listing slug is accepted only when the Store host and immutable product ID still match. A newly localized product title that no longer matches its reviewed brief or alias appears **In progress** until its identity is reviewed again.

**Research briefs do not update automatically.** This workflow does not add a process, signer, path, network destination, CVE, or threat-intelligence article; it cannot promote an In progress chart to Completed. CVE sections retain their explicit review window and UTC check time. The narrowly scoped ranking-only gate permits those *unchanged, dated* CVE sections to render when a seven-day review is due; the ordinary authoring and Pages workflows retain the strict CVE freshness gate. Updating CPE/CVE evidence, threat-intelligence findings, or completed briefs still requires product-specific research and the normal publication checks.

The scheduled publish job needs GitHub Actions `contents: write` access and a branch policy that permits its fast-forward commit. It uses the short-lived repository `GITHUB_TOKEN` only for that commit; source collection and site validation run with read-only permissions. A `GITHUB_TOKEN` push does not trigger a second Pages workflow, so this workflow deploys its own validated artifact. The deployment job alone receives `pages: write` and `id-token: write`. Keep `main` and the `github-pages` environment protected according to the repository's publication policy. GitHub schedules run on the default branch and can be delayed; public-repository schedules may be disabled after prolonged inactivity. Check the Actions tab if a run is missing.
