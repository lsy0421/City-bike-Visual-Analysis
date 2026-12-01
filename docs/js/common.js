// Shared page helpers for the web version. The charts themselves are the notebook's
// D3 views (docs/views/qN.html, built from milestone4/qN.js by docs/build_data.py).
const CB = (() => {
  const fmtInt = d3.format(",.0f");

  // Render rows as an HTML table (used for the exclusion audit on the overview page).
  function dataTable(container, rows, columns) {
    const wrap = d3.select(container).append("div").attr("class", "table-wrap");
    const t = wrap.append("table").attr("class", "data");
    t.append("thead").append("tr").selectAll("th").data(columns).join("th").text(c => c.label);
    t.append("tbody").selectAll("tr").data(rows).join("tr")
      .selectAll("td").data(r => columns.map(c => (c.format || (v => v))(r[c.key], r)))
      .join("td").text(d => d);
  }

  // Show the actual source file of a view inside a <pre>, so the page always displays the real code.
  async function showCode(selector, url) {
    const el = document.querySelector(selector);
    try {
      el.textContent = await (await fetch(url)).text();
    } catch (e) {
      el.textContent = `// Could not load ${url}: ${e}`;
    }
  }

  // Size an embedded view to its content (same-origin iframe), so it never shows an inner scrollbar.
  // The view redraws itself on resize, so its height is tracked continuously.
  function fitFrame(frame) {
    const fit = () => {
      const body = frame.contentDocument && frame.contentDocument.body;
      if (body) frame.style.height = `${Math.ceil(body.getBoundingClientRect().height) + 4}px`;
    };
    const start = () => {
      fit();
      new ResizeObserver(fit).observe(frame.contentDocument.body);
    };
    const doc = frame.contentDocument;
    // The view may already have loaded before this script ran.
    if (doc && doc.readyState === "complete" && doc.URL !== "about:blank") start();
    else frame.addEventListener("load", start, { once: true });
  }

  return { fmtInt, dataTable, showCode, fitFrame };
})();
