/* =====================================================================
   DISI SAFETY — Alt sayfalar ortak motoru (Tasarım B)
   Başlık (logo düğmeleri, hızlı düğmeler, menü), alt bilgi, dil,
   model ızgarası, kataloglar ve görsel büyütme burada çizilir.
   ===================================================================== */
const BURASI = location.pathname.split("/").pop() || "v2-b.html";
const MARKA_SIRA = { Shelter: 1, Lymra: 2, Houcap: 3 };
let FILTRE = (() => {
  const m = (new URLSearchParams(location.search).get("marka") || "").toLowerCase();
  return m === "shelter" ? "Shelter" : m === "lymra" ? "Lymra" : "all";
})();

function ustCiz() {
  const brb = document.getElementById("brb");
  if (brb) brb.innerHTML = AYAR.markalar.map(b => `<a class="${b.ad === "Houcap" ? "hcap" : ""}" href="${b.link}" title="${b.ad}"><img src="${b.logo}" alt="${b.ad}"><small>${b.alt}</small></a>`).join("");
  hizliCiz("#hz");
  const ak = m => m.link.split("?")[0] === BURASI ? ' class="on" aria-current="page"' : "";
  menuCiz("#menu", m => `<a href="${m.link}"${ak(m)}>${svg(m.ikon)}${t(m)}</a>`);
  menuCiz("#menuM", m => `<a href="${m.link}"${ak(m)}>${svg(m.ikon)}${t(m)}</a>`);
  menuCiz("#menuF", m => `<li><a href="${m.link}">${t(m)}</a></li>`);
}

function modelCiz() {
  const g = document.getElementById("pgrid"); if (!g) return;
  const L = AYAR.modeller.slice().sort((a, b) => (MARKA_SIRA[a[0]] - MARKA_SIRA[b[0]]) || a[1].localeCompare(b[1]));
  g.innerHTML = L.map(m => `<a class="pc${FILTRE !== "all" && FILTRE !== m[0] ? " hide" : ""}" data-b="${m[0]}" href="product.html?id=${m[0].toLowerCase()}-${m[1]}"><div class="ph"><img src="${m[2]}" alt="${m[0]} ${m[1]}" loading="lazy"><em>EN 812</em><span class="no">${m[1]}</span></div><div class="bd"><div><small>${m[0]}®</small><h4>${m[0]} ${m[1]}</h4></div><span class="q">→</span></div></a>`).join("");
  document.querySelectorAll("#chips button").forEach(x => x.classList.toggle("on", x.dataset.f === FILTRE));
}

function katalogCiz() {
  const k = document.getElementById("kgrid"); if (!k) return;
  k.innerHTML = AYAR.kataloglar.map(c => `<a class="kc rv in" href="${c.link}" target="_blank" rel="noopener"><div class="kv" style="background-image:url(${c.gorsel})"></div><div class="kb"><span class="tag">${c.tur === "pdf" ? "PDF" : "WEB"}</span><h3>${t(c.ad)}</h3><p>${t(c.alt)}</p><span class="btn btn-red">${c.tur === "pdf" ? (DIL === "tr" ? "Kataloğu Aç ↓" : "Open Catalog ↓") : (DIL === "tr" ? "Siteye Git ↗" : "Visit Site ↗")}</span></div></a>`).join("");
}

function tumunuCiz() { ustCiz(); modelCiz(); katalogCiz(); }

/* Model filtresi */
document.getElementById("chips")?.addEventListener("click", e => {
  const b = e.target.closest("button"); if (!b) return;
  if (b.dataset.f === "Houcap") { location.href = "houcap.html"; return; }
  FILTRE = b.dataset.f; modelCiz();
  history.replaceState(null, "", FILTRE === "all" ? BURASI : `${BURASI}?marka=${FILTRE.toLowerCase()}`);
});

/* Görsel büyütme: data-lb="görsel yolu" */
document.addEventListener("click", e => {
  const a = e.target.closest("[data-lb]"); if (!a) return;
  e.preventDefault();
  let l = document.querySelector(".lbx");
  if (!l) {
    l = document.createElement("div"); l.className = "lbx";
    l.innerHTML = `<button class="mdl-x" aria-label="Kapat">×</button><img alt="">`;
    document.body.appendChild(l);
    l.addEventListener("click", ev => { if (ev.target.tagName !== "IMG") { l.classList.remove("open"); document.body.classList.remove("noscroll"); } });
    document.addEventListener("keydown", ev => { if (ev.key === "Escape") { l.classList.remove("open"); document.body.classList.remove("noscroll"); } });
  }
  l.querySelector("img").src = a.dataset.lb;
  l.classList.add("open"); document.body.classList.add("noscroll");
});

tumunuCiz(); dilKur(tumunuCiz); burger(); hdrScroll(); yukari(); reveal(); sayac();
addEventListener("scroll", () => { const h = document.documentElement; document.querySelector(".totop")?.style.setProperty("--sp", (h.scrollTop / (h.scrollHeight - h.clientHeight) * 100) + "%"); }, { passive: true });
