---
category: documentation
title: Threat intelligence research methodology
---

# Threat intelligence research methodology

For each new or refreshed application brief, search the **six calendar months ending on the review date in UTC**. The cutoff is inclusive and clamps to the last day of a shorter month. The site calculates this window from each article's `published_utc`, so a report can describe older activity if it was published within the window. Record the article's publication date, not an incident date or its last crawled date.

Search the application name, former names, publisher, common product aliases, and named components together with terms such as `security advisory`, `CVE`, `exploit`, `malware`, `phishing`, `abuse`, `incident`, and `supply chain`. For remote access products, also search for rogue installers, unauthorized sessions, extensions, technician clients, and RMM abuse. Check both vendor material and independent reporting:

- Vendor trust centers, security bulletins, release notes, and product status updates.
- Microsoft Security Research, Huntress, Elastic Security Labs, Cisco Talos, HP Wolf Security, Cofense, and other incident-response or threat-research teams.
- Government CERT and CISA advisories, NVD and CVE records, Zero Day Initiative, VulnCheck, and project-maintained GitHub security advisories.
- Credible reporting that links back to primary research, used when it adds a distinct finding or publication date.

Open the article itself before adding it. Confirm the exact product or component, publication date, affected versions or deployment mode, and whether the source reports observed exploitation, a proof of concept, a vulnerability without known exploitation, brand impersonation, or legitimate-tool abuse. Add a short `scope_note` that states those limits. Do not turn research on a sibling product, an unrelated vendor incident, or an AI model into a finding for a web application simply because the names overlap. Deduplicate article URLs within a brief. A finding label means the brief has reviewed, relevant coverage in the current window; it does not assert that the product is malicious or that the publisher was breached.

Store each reviewed story in the profile's `recent_research` front matter with `title`, `url`, `published_utc`, and `scope_note`, and repeat the link in the Markdown research section so it renders on GitHub. Update `updated_utc` when the profile changes. The home-page count and badge use the same six-month function as the article page.
