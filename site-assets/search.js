(() => {
  "use strict";
  const search = document.getElementById("search");
  const category = document.getElementById("category");
  const status = document.getElementById("status");
  const ranking = document.getElementById("ranking");
  const osFilter = document.getElementById("os");
  const region = document.getElementById("region");
  const sort = document.getElementById("sort");
  const intelOnly = document.getElementById("intel-only");
  const grid = document.getElementById("cards");
  const count = document.getElementById("count");
  const pagination = document.getElementById("pagination");
  const suggestions = document.getElementById("suggestions");
  if (!search || !category || !status || !ranking || !osFilter || !region || !sort || !intelOnly || !grid || !count || !pagination || !suggestions) return;

  const cards = [...grid.querySelectorAll(".card")];
  const pageSize = 18;
  let page = 1;
  let matches = cards;
  let suggested = [];
  let active = -1;

  const normalize = (value) => value.normalize("NFKD")
    .replace(/[\u0300-\u036f]/g, "")
    .toLowerCase().replace(/[^\p{L}\p{N}]+/gu, " ").trim();

  const distance = (a, b, limit) => {
    if (Math.abs(a.length - b.length) > limit) return limit + 1;
    let previous = Array.from({ length: b.length + 1 }, (_, i) => i);
    for (let i = 1; i <= a.length; i += 1) {
      const next = [i];
      let best = i;
      for (let j = 1; j <= b.length; j += 1) {
        next[j] = Math.min(next[j - 1] + 1, previous[j] + 1,
          previous[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
        best = Math.min(best, next[j]);
      }
      if (best > limit) return limit + 1;
      previous = next;
    }
    return previous[b.length];
  };

  const score = (card, term) => {
    if (!term) return 1;
    const title = normalize(card.dataset.title || "");
    const vendor = normalize(card.dataset.vendor || "");
    const body = normalize(card.dataset.search || "");
    if (title === term) return 100;
    if (title.startsWith(term)) return 95;
    if (title.split(" ").some((word) => word.startsWith(term))) return 88;
    if (vendor === term || vendor.startsWith(term)) return 82;
    if (title.includes(term)) return 76;
    if (term.split(" ").every((word) => body.includes(word))) return 62;
    if (term.length >= 4) {
      const limit = term.length >= 7 ? 2 : 1;
      if (title.split(" ").some((word) => distance(word, term, limit) <= limit)) return 45;
    }
    return 0;
  };

  const pageButton = (label, target, disabled = false, current = false) => {
    const button = document.createElement("button");
    button.type = "button";
    button.textContent = label;
    button.disabled = disabled;
    if (current) button.setAttribute("aria-current", "page");
    button.addEventListener("click", () => {
      page = target;
      render();
      count.scrollIntoView({ block: "start" });
    });
    return button;
  };

  const renderPagination = (pages) => {
    pagination.replaceChildren();
    pagination.hidden = pages <= 1;
    if (pages <= 1) return;
    pagination.append(pageButton("Previous", page - 1, page === 1));
    const numbers = new Set([1, pages, page - 1, page, page + 1]);
    let previous = 0;
    for (const value of [...numbers].filter((n) => n >= 1 && n <= pages).sort((a, b) => a - b)) {
      if (value > previous + 1) {
        const gap = document.createElement("span");
        gap.className = "page-gap";
        gap.textContent = "…";
        pagination.append(gap);
      }
      pagination.append(pageButton(String(value), value, false, value === page));
      previous = value;
    }
    pagination.append(pageButton("Next", page + 1, page === pages));
  };

  const hideSuggestions = () => {
    suggestions.hidden = true;
    suggestions.replaceChildren();
    search.setAttribute("aria-expanded", "false");
    search.removeAttribute("aria-activedescendant");
    suggested = [];
    active = -1;
  };

  const selectSuggestion = (index) => {
    active = index;
    for (const [position, option] of [...suggestions.children].entries()) {
      option.setAttribute("aria-selected", String(position === active));
    }
    if (active >= 0) search.setAttribute("aria-activedescendant", `suggestion-${active}`);
    else search.removeAttribute("aria-activedescendant");
  };

  const renderSuggestions = () => {
    if (!normalize(search.value) || document.activeElement !== search) {
      hideSuggestions();
      return;
    }
    const term = normalize(search.value);
    suggested = [...matches].sort((a, b) => score(b, term) - score(a, term) ||
      (a.dataset.title || "").localeCompare(b.dataset.title || "")).slice(0, 6);
    suggestions.replaceChildren();
    if (!suggested.length) { hideSuggestions(); return; }
    for (const [index, card] of suggested.entries()) {
      const option = document.createElement("a");
      option.id = `suggestion-${index}`;
      option.href = card.href;
      option.setAttribute("role", "option");
      option.setAttribute("aria-selected", "false");
      const title = document.createElement("strong");
      title.textContent = card.dataset.title || "";
      const detail = document.createElement("small");
      detail.textContent = `${card.dataset.vendor || ""} · ${(card.dataset.category || "").replace(/-/g, " ")}`;
      option.append(title, detail);
      suggestions.append(option);
    }
    suggestions.hidden = false;
    search.setAttribute("aria-expanded", "true");
    selectSuggestion(-1);
  };

  const render = () => {
    const pages = Math.max(1, Math.ceil(matches.length / pageSize));
    page = Math.min(Math.max(page, 1), pages);
    const start = (page - 1) * pageSize;
    const matched = new Set(matches);
    for (const [index, card] of matches.entries()) card.hidden = index < start || index >= start + pageSize;
    for (const card of cards) if (!matched.has(card)) card.hidden = true;
    count.textContent = matches.length
      ? `${matches.length} application${matches.length === 1 ? "" : "s"} · Page ${page} of ${pages}`
      : "No matching applications";
    renderPagination(pages);
    renderSuggestions();
  };

  const update = () => {
    const term = normalize(search.value);
    const selected = category.value;
    const selectedStatus = status.value;
    const selectedRanking = ranking.value;
    const selectedOs = osFilter.value;
    const selectedRegion = region.value;
    const asiaScoped = selectedRanking === "asia" || selectedRegion === "asia";
    const statusMatches = (card) => {
      if (!selectedStatus) return true;
      if (asiaScoped) {
        const asiaOs = selectedStatus === "completed"
          ? card.dataset.asiaCompletedOs : card.dataset.asiaInProgressOs;
        const oses = (asiaOs || "").split(" ").filter(Boolean);
        return selectedOs ? oses.includes(selectedOs) : oses.length > 0;
      }
      if (selectedRanking !== "chart") return card.dataset.status === selectedStatus;
      const chartOs = selectedStatus === "completed"
        ? card.dataset.chartCompletedOs : card.dataset.chartInProgressOs;
      const oses = (chartOs || "").split(" ").filter(Boolean);
      return selectedOs ? oses.includes(selectedOs) : oses.length > 0;
    };
    const ranked = cards.map((card) => ({ card, rank: score(card, term) }))
      .filter(({ card, rank }) => rank && (!selected || card.dataset.category === selected)
        && (!selectedRegion || (card.dataset.regions || "").split(" ").includes(selectedRegion))
        && (!selectedOs || ((asiaScoped ? card.dataset.asiaOs
          : selectedRanking === "chart" ? card.dataset.chartOs : card.dataset.os) || "").split(" ").includes(selectedOs))
        && statusMatches(card)
        && (!selectedRanking || (selectedRanking === "chart" && card.dataset.chart === "true")
          || (selectedRanking === "asia" && !!card.dataset.asiaRank)
          || (selectedRanking === "workplace" && !!card.dataset.workplaceRank)
          || (selectedRanking === "web" && !!card.dataset.webRank))
        && (!intelOnly.checked || card.dataset.threatIntel === "true"));
    const byTitle = (a, b) => (a.card.dataset.title || "").localeCompare(b.card.dataset.title || "") ||
      a.card.href.localeCompare(b.card.href);
    ranked.sort((a, b) => {
      if (sort.value === "az") return byTitle(a, b);
      if (sort.value === "updated-newest" || sort.value === "updated-oldest") {
        const dates = (a.card.dataset.updated || "").localeCompare(b.card.dataset.updated || "");
        return (sort.value === "updated-newest" ? -dates : dates) || byTitle(a, b);
      }
      if (!term && (selectedRanking === "asia" || selectedRegion === "asia")) {
        const positions = Number(a.card.dataset.asiaRank || Infinity) - Number(b.card.dataset.asiaRank || Infinity);
        if (positions) return positions;
      }
      if (!term) {
        const priority = (card) => card.dataset.status === "completed" ? 0
          : card.dataset.recordType === "lolrmm" ? 1 : 2;
        const order = priority(a.card) - priority(b.card);
        if (order) return order;
      }
      return b.rank - a.rank ||
        (selectedRanking === "workplace" ? Number(a.card.dataset.workplaceRank) - Number(b.card.dataset.workplaceRank) : 0) ||
        (selectedRanking === "web" ? Number(a.card.dataset.webRank) - Number(b.card.dataset.webRank) : 0) ||
        byTitle(a, b);
    });
    matches = ranked.map(({ card }) => card);
    for (const card of matches) grid.append(card);
    page = 1;
    render();
  };

  search.addEventListener("input", update);
  search.addEventListener("focus", renderSuggestions);
  search.addEventListener("keydown", (event) => {
    if (event.key === "Escape") { hideSuggestions(); return; }
    if (event.key === "ArrowDown" || event.key === "ArrowUp") {
      if (!suggested.length) return;
      event.preventDefault();
      selectSuggestion((active + (event.key === "ArrowDown" ? 1 : -1) + suggested.length) % suggested.length);
    }
    if (event.key === "Enter" && suggested.length) {
      event.preventDefault();
      window.location.assign(suggested[active < 0 ? 0 : active].href);
    }
  });
  category.addEventListener("change", update);
  status.addEventListener("change", update);
  ranking.addEventListener("change", update);
  osFilter.addEventListener("change", update);
  region.addEventListener("change", update);
  sort.addEventListener("change", update);
  intelOnly.addEventListener("change", update);
  document.addEventListener("pointerdown", (event) => {
    if (!event.target.closest(".search-shell")) hideSuggestions();
  });
  update();
})();
