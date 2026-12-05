(() => {
  "use strict";
  const search = document.getElementById("search");
  const category = document.getElementById("category");
  const cards = [...document.querySelectorAll("#cards .card")];
  const count = document.getElementById("count");
  if (!search || !category || !count) return;
  const update = () => {
    const term = search.value.trim().toLocaleLowerCase();
    const selected = category.value;
    let visible = 0;
    for (const card of cards) {
      const match = (!selected || card.dataset.category === selected) &&
        (!term || (card.dataset.search || "").includes(term));
      card.hidden = !match;
      if (match) visible += 1;
    }
    count.textContent = `${visible} application${visible === 1 ? "" : "s"}`;
  };
  search.addEventListener("input", update);
  category.addEventListener("change", update);
  update();
})();
