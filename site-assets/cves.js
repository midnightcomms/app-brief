(() => {
  "use strict";

  for (const panel of document.querySelectorAll(".cve-panel")) {
    const search = panel.querySelector(".cve-search");
    const severity = panel.querySelector(".cve-filter");
    const result = panel.querySelector(".cve-result");
    const pagination = panel.querySelector(".cve-pagination");
    if (!search || !severity || !result || !pagination) continue;

    const entries = [...panel.querySelectorAll(".cve-table tbody tr")].map((row) => ({
      row,
      text: row.textContent.toLowerCase(),
      severity: row.dataset.severity || "",
    }));
    const number = new Intl.NumberFormat();
    const pageSize = 25;
    let page = 1;
    let matches = entries;

    const button = (label, target, disabled) => {
      const element = document.createElement("button");
      element.type = "button";
      element.textContent = label;
      element.disabled = disabled;
      element.addEventListener("click", () => {
        page = target;
        render();
      });
      return element;
    };

    const render = () => {
      const pages = Math.max(1, Math.ceil(matches.length / pageSize));
      page = Math.min(page, pages);
      const first = (page - 1) * pageSize;
      for (const entry of entries) entry.row.hidden = true;
      for (const entry of matches.slice(first, first + pageSize)) entry.row.hidden = false;

      const start = matches.length ? first + 1 : 0;
      const end = Math.min(first + pageSize, matches.length);
      result.textContent = matches.length
        ? `Showing ${number.format(start)}–${number.format(end)} of ${number.format(matches.length)} CVEs`
        : "No CVEs match these filters.";
      pagination.replaceChildren();
      if (pages <= 1) return;
      pagination.append(
        button("Previous", page - 1, page === 1),
        Object.assign(document.createElement("span"), { textContent: `Page ${number.format(page)} of ${number.format(pages)}` }),
        button("Next", page + 1, page === pages),
      );
    };

    const filter = () => {
      const query = search.value.trim().toLowerCase();
      const level = severity.value;
      matches = entries.filter((entry) => (!query || entry.text.includes(query)) &&
        (!level || entry.severity === level));
      page = 1;
      render();
    };

    search.addEventListener("input", filter);
    severity.addEventListener("change", filter);
    render();
  }
})();
