#!/usr/bin/env python3
"""Disi Safety — alt sayfa üreticisi (Tasarım B).

Üst menü + alt bilgi v2-b.html'deki <!--UST--> ve <!--ALT--> işaretleri
arasından alınır; böylece ana sayfada yapılan başlık/alt bilgi değişikliği
bu betik yeniden çalıştırılınca tüm sayfalara yansır.

Çalıştır:  python3 araclar/sayfa_uret.py
"""
import html
import pathlib
import re

KOK = pathlib.Path(__file__).resolve().parent.parent
ANA = (KOK / "v2-b.html").read_text(encoding="utf-8")
SURUM = "1712"
PDF = "docs/shelter-katalog.pdf"


def ara(a, b):
    i, j = ANA.index(a), ANA.index(b)
    return ANA[i + len(a):j]


BAS = ANA[:ANA.index("<!--UST-->")]
UST = ara("<!--UST-->", "<!--/UST-->")
ALT = ara("<!--ALT-->", "<!--/ALT-->")


def e(s):
    return html.escape(s, quote=True)


def T(tr, en, tag="span", cls="", ek=""):
    c = f' class="{cls}"' if cls else ""
    return f'<{tag}{c}{ek} data-en="{e(en)}">{tr}</{tag}>'


def sh(pill_tr, pill_en, h_tr, h_en, p_tr="", p_en=""):
    p = f'<p data-en="{e(p_en)}">{p_tr}</p>' if p_tr else ""
    return (f'<div class="sh rv"><div><span class="pill" data-en="{e(pill_en)}">{pill_tr}</span>'
            f'<h2 data-en="{e(h_en)}">{h_tr}</h2></div>{p}</div>')


def phero(crumb_tr, crumb_en, pill_tr, pill_en, h_tr, h_en, p_tr, p_en, gorsel, cta="", ct=False):
    return f'''<section class="phero"><div class="wrap">
  <nav class="crumb"><a href="v2-b.html" data-en="Home">Ana Sayfa</a><span>/</span><span data-en="{e(crumb_en)}">{crumb_tr}</span></nav>
  <div class="phbox">
    <div class="tx"><span class="pill" data-en="{e(pill_en)}">{pill_tr}</span><h1 data-en="{e(h_en)}">{h_tr}</h1><p data-en="{e(p_en)}">{p_tr}</p><div class="cta">{cta}</div></div>
    <div class="im{' ct' if ct else ''}" style="background-image:url({gorsel})" role="img" aria-label="{e(re.sub('<[^>]+>', '', h_tr))}"></div>
  </div>
</div></section>'''


def btn(tr, en, href, cls="btn-red", ek=""):
    return f'<a class="btn {cls}" href="{href}"{ek} data-en="{e(en)}">{tr}</a>'


TEKLIF_BTN = btn("Teklif İste →", "Request a Quote →", "teklif.html")
KATALOG_BTN = btn("Kataloğu İndir ↓", "Download Catalog ↓", PDF, "btn-ghost", ' target="_blank"')


def kart(ad_tr, ad_en, ac_tr, ac_en, gorseller, sayfa, etiketler=()):
    """Katalog kategorisi kartı. gorseller[0] büyük, diğerleri küçük önizleme."""
    g0 = f"img/sayfa/{gorseller[0]}.jpg"
    ek = ""
    if len(gorseller) > 1:
        ek = '<div class="ek">' + "".join(
            f'<a href="img/sayfa/{g}.jpg" data-lb="img/sayfa/{g}.jpg" aria-label="Büyüt"><img src="img/sayfa/{g}.jpg" alt="" loading="lazy"></a>'
            for g in gorseller[1:]) + "</div>"
    tg = ('<div class="tg2">' + "".join(f"<span>{x}</span>" for x in etiketler) + "</div>") if etiketler else ""
    return f'''<div class="kk rv">
  <a class="ki" href="{g0}" data-lb="{g0}" aria-label="Büyüt"><img src="{g0}" alt="{e(ad_tr)}" loading="lazy"><span class="zm">+</span></a>
  <div class="kb2">{tg}<h3 data-en="{e(ad_en)}">{ad_tr}</h3><p data-en="{e(ac_en)}">{ac_tr}</p>{ek}
    <div class="lk"><a href="{PDF}#page={sayfa}" target="_blank" data-en="View in catalog ↗">Katalogda gör ↗</a><a href="teklif.html" data-en="Request quote →">Teklif iste →</a></div></div>
</div>'''


IKON = {
    "olcu": '<path d="M3 12h18M7 8l-4 4 4 4M17 8l4 4-4 4"/>',
    "hava": '<path d="M3 8h11a3 3 0 1 0-3-3M3 12h15a3 3 0 1 1-3 3M3 16h7"/>',
    "kalkan": '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
    "sunger": '<rect x="4" y="7" width="16" height="10" rx="3"/><path d="M8 11h.01M12 11h.01M16 11h.01M10 14h.01M14 14h.01"/>',
    "uyum": '<circle cx="8" cy="12" r="4"/><circle cx="16" cy="12" r="4"/>',
    "yika": '<path d="M4 8h16l-1.5 11a2 2 0 0 1-2 2h-9a2 2 0 0 1-2-2z"/><path d="M8 4c0 1 1 1 1 2M12 4c0 1 1 1 1 2M16 4c0 1 1 1 1 2"/>',
    "nakis": '<path d="M4 20L20 4M14 4h6v6"/><circle cx="7" cy="17" r="2"/>',
    "etiket": '<path d="M3 12V4h8l10 10-8 8z"/><circle cx="7.5" cy="7.5" r="1.5"/>',
    "kutu": '<path d="M3 7l9-4 9 4v10l-9 4-9-4z"/><path d="M3 7l9 4 9-4M12 11v10"/>',
    "fabrika": '<path d="M3 21V10l6 4V10l6 4V6l6 3v12z"/>',
    "dunya": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/>',
    "saat": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
}


def oz(ikon, h_tr, h_en, p_tr, p_en):
    return (f'<div class="oz rv"><span class="i"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{IKON[ikon]}</svg></span>'
            f'<h4 data-en="{e(h_en)}">{h_tr}</h4><p data-en="{e(p_en)}">{p_tr}</p></div>')


def cta_band(h_tr="Toplu sipariş ve logolu üretim için teklif alın", h_en="Get a quote for bulk orders and custom branding",
             p_tr="250 adetten başlayan siparişlerde 24 saat içinde dönüş yapıyoruz.", p_en="Orders from 250 pcs — we reply within 24 hours."):
    return f'''<section style="padding-top:0"><div class="wrap"><div class="cta-band rv">
  <div><h2 data-en="{e(h_en)}">{h_tr}</h2><p data-en="{e(p_en)}">{p_tr}</p></div>
  <div style="display:flex;gap:10px;flex-wrap:wrap">{btn("Teklif İste →", "Request a Quote →", "teklif.html", "btn-ghost")}<a class="btn btn-ghost" href="https://wa.me/902163084432" target="_blank" rel="noopener">WhatsApp</a></div>
</div></div></section>'''


# ============================ SAYFALAR ============================
S = {}

# ---------- DARBE EMİCİ ŞAPKA ----------
S["darbe-emici-sapka"] = dict(
    baslik="Darbe Emici Şapka (EN 812) — Shelter · Lymra",
    govde=phero("Darbe Emici Şapka", "Bump Caps", "EN 812 Sertifikalı", "EN 812 Certified",
                "<em>Darbe emici</em> şapka", "<em>Bump</em> caps",
                "Başın sabit veya hareketli cisimlere çarpmasına ve sıyrılmasına karşı koruyan, beyzbol şapkası görünümlü EN 812 sertifikalı başlıklar. 1986'dan beri İstanbul'daki kendi tesisimizde üretiyoruz.",
                "EN 812 certified caps that protect the head against bumping into or scraping on fixed or moving objects — with the look of a baseball cap. Made in our own Istanbul facility since 1986.",
                "gen/hero.webp", TEKLIF_BTN + KATALOG_BTN)
    + f'''
<section id="markalar"><div class="wrap">
  {sh("Serilerimiz", "Our lines", "Üç seri, tek standart", "Three lines, one standard", "Endüstriyel Shelter, spor Lymra ve köpekler için Houcap.", "Industrial Shelter, sporty Lymra and Houcap for dogs.")}
  <div class="bgrid" id="brands3" style="grid-template-columns:repeat(3,1fr)"></div>
</div></section>

<section id="modeller" style="padding-top:0"><div class="wrap">
  <div class="sh rv"><div><span class="pill" data-en="Models">Modeller</span><h2 data-en="All models">Tüm modeller</h2></div>
    <div class="chips" id="chips"><button data-f="all" data-en="All">Tümü</button><button data-f="Shelter">Shelter</button><button data-f="Lymra">Lymra</button><button data-f="Houcap">Houcap</button></div></div>
  <div class="pgrid" id="pgrid"></div>
</div></section>

<section class="sec-w"><div class="wrap">
  {sh("Özellikler", "Features", "Neden darbe emici şapka?", "Why a bump cap?", "Shelter kataloğundaki teknik bilgilerden.", "From the technical information in the Shelter catalog.")}
  <div class="ozl">
    {oz("kalkan", "EN 812 koruma", "EN 812 protection", "Başın sabit veya hareketli cisimlere çarpmasına ve sıyrılmasına karşı koruyucu iç kabuk.", "Inner shell that protects against bumping into or scraping on fixed or moving objects.")}
    {oz("olcu", "54–60 cm ayarlı", "Adjustable 54–60 cm", "Standart üretim ebadı 54–60 cm; başa kolay uyum sağlar, ayarı kolaydır.", "Standard size 54–60 cm; fits easily and adjusts quickly.")}
    {oz("hava", "10 havalandırma deliği", "10 ventilation holes", "Hava akımını hızlandırarak kullanıcıya konfor sağlar.", "Speeds up air flow for all-day comfort.")}
    {oz("sunger", "Darbe emici sünger", "Shock-absorbing foam", "Baş bandında gelen darbeyi emmek için sünger kullanılır; ter bandı havlu kumaştandır.", "Foam in the head band absorbs impact; the sweat band is made of towelling fabric.")}
    {oz("uyum", "Diğer KKD ile uyumlu", "Works with other PPE", "Kulak, göz, yüz ve solunum koruma ürünleriyle birlikte kullanılabilir.", "Compatible with ear, eye, face and respiratory protection.")}
    {oz("yika", "Kolay bakım", "Easy care", "Seyreltilmiş deterjanla 30 °C'de elde yıkanabilir. Malzemeler kullanıcının sağlığını etkilemez.", "Hand-wash at 30 °C with diluted detergent. Materials are safe for the wearer.")}
  </div>
</div></section>

<section><div class="wrap ikili">
  <div class="gr2 rv"><a href="img/siper-uzunluklari.jpg" data-lb="img/siper-uzunluklari.jpg"><img src="img/siper-uzunluklari.jpg" alt="3, 5 ve 8 cm siper boyları" loading="lazy"></a></div>
  <div class="rv"><span class="pill" data-en="Peak lengths">Siper boyları</span><h2 data-en="3, 5 or 8 cm peak">3, 5 veya 8 cm siper</h2>
    <p data-en="Every model can be produced with a short, medium or long peak — choose by working area and field of view.">Her model kısa, orta veya uzun siperle üretilebilir — çalışma alanına ve görüş ihtiyacına göre seçin.</p>
    <ul class="liste"><li data-en="3 cm — short peak, wide upward view">3 cm — kısa siper, yukarı geniş görüş</li><li data-en="5 cm — medium peak">5 cm — orta siper</li><li data-en="8 cm — long peak, sun and glare protection">8 cm — uzun siper, güneş ve parlamaya karşı</li></ul>
    {TEKLIF_BTN}</div>
</div></section>

<section style="padding-top:0"><div class="wrap">
  {sh("Kullanım alanları", "Where it is used", "Çarpma riski olan her iş yeri", "Any workplace with bump risks", "Darbe emici şapka; tavan, raf, makine ve araç altı gibi dar alanlarda çalışanlar için.", "For people working in tight spaces — under ceilings, shelves, machines and vehicles.")}
  <div class="sek">
    <div class="rv"><img src="gen/automotive.webp" alt="" loading="lazy">{T("Otomotiv", "Automotive")}</div>
    <div class="rv"><img src="gen/logistics.webp" alt="" loading="lazy">{T("Lojistik & depo", "Logistics & warehouse")}</div>
    <div class="rv"><img src="gen/manufacturing.webp" alt="" loading="lazy">{T("Üretim", "Manufacturing")}</div>
    <div class="rv"><img src="gen/maintenance.webp" alt="" loading="lazy">{T("Bakım & onarım", "Maintenance")}</div>
    <div class="rv"><img src="gen/aviation.webp" alt="" loading="lazy">{T("Havacılık", "Aviation")}</div>
    <div class="rv"><img src="gen/energy.webp" alt="" loading="lazy">{T("Enerji", "Energy")}</div>
  </div>
</div></section>

<section style="padding-top:0"><div class="wrap"><div class="uyari rv"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 3l10 18H2z"/><path d="M12 10v5M12 18h.01"/></svg>
  <div><b data-en="Important">Önemli</b><span data-en="A bump cap does not protect against falling or flying objects or suspended moving loads, and must not be used instead of the industrial safety helmets specified in EN 397. For proper protection the cap must be adjusted to the wearer's head size and fit fully.">Darbe emici şapka; düşen ve fırlayan cisimlerin veya asılı durumdaki hareketli yüklerin etkilerine karşı koruma sağlamaz ve EN 397'de belirtilen endüstriyel emniyet kasklarının yerine kullanılmamalıdır. Yeterli koruma için kullanıcının kafa büyüklüğüne göre ayarlanmalı ve tam oturmalıdır.</span></div>
</div></div></section>
''' + cta_band(),
    js='''const RENK=["#fde8e9","#e3ebf7","#fdf1d8"];
function seriCiz(){document.getElementById("brands3").innerHTML=AYAR.markalar.filter(b=>b.ad!=="Disi Safety").map((b,i)=>`<a class="br rv in" href="${b.ad==="Houcap"?b.link:"#modeller"}" data-m="${b.ad}" style="--c:${RENK[i%3]}"><div class="vis"><img src="${b.gorsel}" alt="${b.ad}" loading="lazy"></div><div class="mk"><div><h3 lang="en">${b.ad}</h3><span class="sub">${b.alt}</span></div></div><p>${t(b)}</p>${b.siper?`<span class="spr">${DIL==="tr"?"Siper":"Peak"} 3 · 5 · 8 cm</span>`:""}<span class="go">→</span></a>`).join("")}
seriCiz();const _d=document.querySelector(".dil");_d&&_d.addEventListener("click",()=>setTimeout(seriCiz));
document.getElementById("brands3").addEventListener("click",e=>{const a=e.target.closest("[data-m]");if(!a||a.dataset.m==="Houcap")return;document.querySelector(`#chips [data-f="${a.dataset.m}"]`)?.click()});''')

# ---------- KKD ----------
KKD = [
    ("Baş koruma", "Head protection", "Baretler ve kafa koruyucular: ABS / HDPE kabuk, ayarlanabilir iç kafes, vizörlü ve lamba tutuculu seçenekler.", "Safety helmets: ABS / HDPE shells, adjustable harness, visor and lamp-holder options.", ["kkd-baret"], 5, ["EN 397"]),
    ("Göz koruma", "Eye protection", "Çizilmeye dayanıklı, UV filtreli, buğulanmaz PC lensli koruyucu gözlükler.", "Scratch-resistant, UV-filtered, anti-fog PC lens safety glasses.", ["kkd-gozluk"], 6, ["EN 166"]),
    ("Göz ve yüz koruma", "Eye & face protection", "Goggle, yüz siperi, kaynak maskesi ve göz duşu solüsyonları.", "Goggles, face shields, welding masks and eye-wash solutions.", ["kkd-yuz"], 6, ["EN 166"]),
    ("Solunum koruma", "Respiratory protection", "Ventilli / ventilsiz toz maskeleri, yarım ve tam yüz maskeleri, filtreler.", "Dust masks with or without valve, half and full face masks, filters.", ["kkd-maske", "kkd-solunum"], 7, ["EN 149", "EN 140", "EN 136"]),
    ("Kulak koruma", "Hearing protection", "Silikon ve köpük kulak tıkaçları, kulaklıklar, barete takılan kulaklıklar.", "Silicone and foam ear plugs, ear muffs and helmet-mounted muffs.", ["kkd-kulak"], 8, ["EN 352"]),
    ("El koruma", "Hand protection", "Montaj, inşaat, kimyasal ve soğuk ortam için koruyucu iş eldivenleri.", "Work gloves for assembly, construction, chemical and cold environments.", ["kkd-eldiven", "kkd-eldiven2"], 16, ["EN 388", "EN 374"]),
    ("Ayak koruma", "Foot protection", "Çelik burunlu iş ayakkabıları, botlar ve çizmeler.", "Steel-toe safety shoes, boots and wellingtons.", ["kkd-ayak", "kkd-ayak2"], 18, ["S1", "S1P", "S2"]),
    ("İkaz yeleği & reflektif mont", "Hi-vis vests & jackets", "Çift / tek bantlı reflektif yelekler ve reflektif montlar.", "Single and double band reflective vests and hi-vis jackets.", ["kkd-ikaz"], 15, ["EN 471"]),
    ("Tek kullanımlık ürünler", "Disposables", "Tulum, galoş, bone, maske ve tek kullanımlık eldiven.", "Coveralls, overshoes, caps, masks and disposable gloves.", ["kkd-tekkullanim"], 16, []),
    ("Yüksekte çalışma", "Fall protection", "Emniyet kemerleri, düşme engelleyiciler, halat ve karabinalar.", "Harnesses, fall arresters, ropes and karabiners.", ["kkd-dusme"], 19, []),
    ("Yağ ve kimyasal emici", "Oil & chemical absorbents", "Emici ped, rulo, şilte ve döküntü kitleri.", "Absorbent pads, rolls, socks and spill kits.", ["kkd-emici"], 19, []),
    ("Yağmurluk & çevre güvenliği", "Rainwear & site safety", "Yağmurluklar, trafik konisi, ikaz şeridi ve uyarı levhaları.", "Rain suits, traffic cones, warning tape and safety signs.", ["kkd-cevre"], 20, []),
]
S["kkd"] = dict(
    baslik="KKD — Kişisel Koruyucu Donanım · Disi Safety",
    govde=phero("KKD", "PPE", "Disi Safety · KKD", "Disi Safety · PPE",
                "Baştan ayağa <em>iş güvenliği</em>", "Head-to-toe <em>safety</em>",
                "Baretten iş ayakkabısına, eldivenden düşme engelleyiciye kadar kişisel koruyucu donanımı tek tedarikçiden sağlıyoruz. 2010'dan beri ürün gamımızda.",
                "From helmets to safety shoes, gloves to fall arresters — personal protective equipment from a single supplier. In our range since 2010.",
                "img/slider4.webp", TEKLIF_BTN + KATALOG_BTN)
    + f'''
<section><div class="wrap">
  {sh("Ürün grupları", "Product groups", "12 ürün grubu", "12 product groups", "Görsellere tıklayarak büyütün; ürün kodları ve detaylar katalog sayfasında.", "Click an image to enlarge; product codes and details are on the catalog page.")}
  <div class="kgr">{"".join(kart(*k) for k in KKD)}</div>
</div></section>
''' + cta_band("Firmanıza özel KKD paketi hazırlayalım", "Let us prepare a PPE package for your company",
               "Çalışan sayısı ve iş kollarınızı yazın, ihtiyaç listesini birlikte çıkaralım.", "Tell us your headcount and work areas — we build the list together."),
)

# ---------- TEKSTİL ----------
TKS = [
    ("T-shirt", "T-shirts", "Bisiklet ve V yaka tişörtler; logolu baskı veya nakış.", "Crew and V-neck tees with printed or embroidered logo.", ["tks-tshirt"], 9, ["%80 pamuk", "10 renk"]),
    ("Polo yaka", "Polo shirts", "Kurumsal polo tişörtler, kontrast renk ve biye seçenekleri.", "Corporate polo shirts with contrast colours and piping.", ["tks-polo"], 9, ["%80 pamuk", "10 renk"]),
    ("Sweatshirt", "Sweatshirts", "Bisiklet yaka ve fermuarlı sweatshirtler, reflektif seçenekler.", "Crew-neck and zipped sweatshirts, hi-vis options.", ["tks-sweat"], 10, ["%80 pamuk"]),
    ("Polar", "Fleece", "Fermuarlı ve kapüşonlu polar üstler.", "Zipped and hooded fleece tops.", ["tks-polar"], 10, ["10 renk"]),
    ("Ceket & pantolon takım", "Jacket & trouser sets", "İki renkli iş takımları; ceket ve pantolon.", "Two-tone work suits — jacket and trousers.", ["tks-ceket"], 11, ["10 renk"]),
    ("İş pantolonu", "Work trousers", "Reflektif bantlı ve çok cepli iş pantolonları.", "Multi-pocket work trousers, with or without reflective bands.", ["tks-pantolon"], 11, ["10 renk"]),
    ("Bahçıvan tulum", "Bib overalls", "Askılı bahçıvan tulumlar.", "Bib-and-brace overalls.", ["tks-bahcivan"], 12, ["10 renk"]),
    ("Kollu tulum", "Coveralls", "Tek parça kollu iş tulumları.", "One-piece long-sleeve coveralls.", ["tks-tulum"], 12, ["10 renk"]),
    ("Yelek", "Vests", "Şişme, polar ve çok cepli iş yelekleri.", "Padded, fleece and multi-pocket work vests.", ["tks-yelek"], 13, []),
    ("Mont & kaban", "Jackets & parkas", "Kışlık iş montları ve kabanlar, reflektif bant seçeneği.", "Winter work jackets and parkas, with reflective tape option.", ["tks-mont"], 13, []),
    ("Önlük", "Coats & aprons", "Erkek ve bayan iş önlükleri, laboratuvar önlükleri.", "Men's and women's work coats, lab coats and aprons.", ["tks-onluk", "tks-onluk2"], 14, []),
    ("Güvenlik kıyafetleri", "Security uniforms", "Güvenlik personeli için gömlek, mont, kep ve arma.", "Shirts, jackets, caps and badges for security staff.", ["tks-guvenlik"], 15, []),
]
S["tekstil"] = dict(
    baslik="Kurumsal Tekstil ve İş Giysisi — Disi Tekstil",
    govde=phero("Tekstil", "Textile", "Kurumsal giyim", "Corporate wear",
                "Kurumsal <em>tekstil</em> ve iş giysisi", "Corporate <em>textile</em> & workwear",
                "Tişörtten tuluma, polardan önlüğe kadar ekibinizin giydiği her şey — firmanızın logosu ve renkleriyle.",
                "From tees to coveralls, fleece to work coats — everything your team wears, in your logo and colours.",
                "img/slider2.jpg", TEKLIF_BTN + KATALOG_BTN)
    + f'''
<section><div class="wrap">
  {sh("Ürün grupları", "Product groups", "İş ve kurumsal giyim", "Work & corporate wear", "Renk kartelası: 10 standart renk. Görsellere tıklayarak büyütün.", "Colour chart: 10 standard colours. Click to enlarge.")}
  <div class="kgr">{"".join(kart(*k) for k in TKS)}</div>
</div></section>

<section class="sec-w"><div class="wrap">
  {sh("Kişiselleştirme", "Customisation", "Logonuzla, renklerinizle", "Your logo, your colours")}
  <div class="ozl">
    {oz("nakis", "Logo nakışı", "Logo embroidery", "Logolar kendi nakış makinelerimizde işlenir.", "Logos are embroidered on our own machines.")}
    {oz("etiket", "Özel etiket", "Private label", "Firmanıza özel ürün etiketi ve paketleme.", "Product labels and packaging in your brand.")}
    {oz("kutu", "Toplu sipariş", "Bulk orders", "250 adetten başlayan siparişler; tek tedarikçiden komple kıyafet.", "Orders from 250 pcs; a complete uniform from one supplier.")}
  </div>
</div></section>
''' + cta_band(),
)

# ---------- PROMOSYON ----------
S["promosyon"] = dict(
    baslik="Promosyon Ürünleri — Disi Tekstil Promosyon",
    govde=phero("Promosyon", "Promotional", "Disi Tekstil Promosyon", "Disi Tekstil Promotional",
                "Logolu <em>promosyon</em> ürünleri", "Branded <em>promotional</em> products",
                "1986'da şapka üreterek yola çıktık. Bugün logolu şapka, tişört, çanta ve hediyelik ürünlerle markanızı görünür kılıyoruz.",
                "We started making caps in 1986. Today we make your brand visible with logo caps, tees, bags and giveaways.",
                "img/slider1.jpg", TEKLIF_BTN + btn("Promosyon Kataloğu ↗", "Promotional Catalog ↗", "https://www.promosyonajans.com/", "btn-ghost", ' target="_blank" rel="noopener"'))
    + f'''
<section><div class="wrap ikili">
  <div class="gr2 rv"><a href="img/sayfa/prm-sapka.jpg" data-lb="img/sayfa/prm-sapka.jpg"><img src="img/sayfa/prm-sapka.jpg" alt="Promosyon şapka modelleri" loading="lazy"></a></div>
  <div class="rv"><span class="pill" data-en="Our roots">Çıkış noktamız</span><h2 data-en="Promotional caps">Promosyon şapka</h2>
    <p data-en="Caps are where we started. Pick the model, fabric and colour; we embroider your logo in-house.">Şapka bizim çıkış noktamız. Model, kumaş ve rengi seçin; logonuzu kendi makinelerimizde işleyelim.</p>
    <ul class="liste"><li data-en="Embroidered or printed logo">Nakış veya baskı logo</li><li data-en="Custom colour combinations">Özel renk kombinasyonları</li><li data-en="Private label and packaging">Özel etiket ve paketleme</li></ul>
    <a class="btn btn-red" href="{PDF}#page=8" target="_blank" data-en="See in catalog ↗">Katalogda gör ↗</a></div>
</div></section>

<section style="padding-top:0"><div class="wrap">
  {sh("Ürün grupları", "Product groups", "Markanızı taşıyan ürünler", "Products that carry your brand")}
  <div class="groups">
    <a class="gr rv" href="{PDF}#page=8" target="_blank"><div class="gi" style="background-image:url(img/sayfa/prm-sapka.jpg);background-size:contain;background-color:#fff;background-repeat:no-repeat"></div><div class="gb"><h3 data-en="Caps">Şapka</h3><p data-en="Logo caps in every colour.">Her renkte logolu şapka.</p><div class="ic"><span><img src="img/hat.png" alt=""></span></div></div></a>
    <a class="gr rv" href="tekstil.html"><div class="gi" style="background-image:url(img/slider2.jpg);background-position:center 30%"></div><div class="gb"><h3 data-en="Textile">Tekstil</h3><p data-en="Tees, polos, sweatshirts with your logo.">Logolu tişört, polo ve sweatshirt.</p><div class="ic"><span><img src="img/polo-t-shirt.png" alt=""></span><span><img src="img/sweatshirt.png" alt=""></span></div></div></a>
    <a class="gr rv" href="https://www.promosyonajans.com/" target="_blank" rel="noopener"><div class="gi" style="background-image:url(img/katalog/kapak-promosyon.jpg)"></div><div class="gb"><h3 data-en="Bags & giveaways">Çanta & hediyelik</h3><p data-en="Full range on promosyonajans.com.">Tüm ürünler promosyonajans.com'da.</p><div class="ic"><span><img src="img/bag.png" alt=""></span></div></div></a>
  </div>
</div></section>

<section class="sec-w"><div class="wrap">
  {sh("Nasıl çalışıyoruz", "How we work", "Talepten teslimata", "From request to delivery")}
  <div class="ozl" style="grid-template-columns:repeat(4,1fr)">
    {oz("etiket", "1 · Talep", "1 · Request", "Ürün, adet ve logonuzu iletin.", "Send product, quantity and logo.")}
    {oz("nakis", "2 · Numune", "2 · Sample", "Logo yerleşimi ve renkler için numune onayı.", "Sample approval for logo placement and colours.")}
    {oz("fabrika", "3 · Üretim", "3 · Production", "Kendi tesisimizde üretim ve kalite kontrol.", "Production and quality control in our facility.")}
    {oz("kutu", "4 · Teslimat", "4 · Delivery", "Paketleme ve sevkiyat.", "Packing and shipping.")}
  </div>
</div></section>
''' + cta_band(),
)

# ---------- ÜRETİM ----------
S["uretim"] = dict(
    baslik="Üretim — Disi Safety İstanbul Tesisi",
    govde=phero("Üretim", "Production", "Kendi tesisimiz", "Our own facility",
                "Kumaştan <em>bitmiş şapkaya</em>", "From fabric to <em>finished cap</em>",
                "İstanbul'daki 1.000 m² tesisimizde kumaş tedariki dışındaki her adım bizde: tasarım, kesim, nakış, montaj ve kalite kontrol.",
                "In our 1,000 m² Istanbul facility every step except fabric supply is in-house: design, cutting, embroidery, assembly and quality control.",
                "gen/factory.webp", TEKLIF_BTN)
    + '''
<section><div class="wrap">
  <div class="bento">
    <div class="bx big rv"><video src="video/kalip-uretim.mp4" poster="video/kalip-uretim-poster.jpg" muted loop playsinline autoplay preload="metadata" style="width:100%;height:100%;object-fit:contain;background:#fff;padding:20px 20px 90px"></video><div class="cap"><span class="pill" style="background:#fff" data-en="Mould">Kalıp</span><h3 style="margin-top:10px" data-en="Our own shell mould">Kendi kabuk kalıbımız</h3></div></div>
    <div class="bx red rv"><b><span data-n="40">40</span>+</b><span data-en="years of experience">yıllık tecrübe</span></div>
    <div class="bx rv"><b><span data-n="1000">1.000</span></b><span data-en="m² facility">m² tesis</span></div>
    <div class="bx rv"><b><span data-n="50000">50.000</span>+</b><span data-en="caps per month">aylık şapka</span></div>
    <div class="bx navy rv"><b><span data-n="250">250</span></b><span data-en="pcs minimum order">adetten başlayan sipariş</span></div>
  </div>
</div></section>

<section class="prod"><div class="wrap">
  <div class="sh rv"><div><span class="pill" style="background:rgba(255,255,255,.1);color:#fff" data-en="Process">Süreç</span><h2 data-en="Five steps under one roof">Tek çatı altında beş adım</h2></div><p data-en="Every cap passes through the same controlled line.">Her şapka aynı kontrollü hattan geçer.</p></div>
  <div class="tl">
    <div class="rv"><i>1</i><h4 data-en="Design">Tasarım</h4><p data-en="Model, color and logo placement.">Model, renk ve logo yerleşimi.</p></div>
    <div class="rv"><i>2</i><h4 data-en="Cutting">Kesim</h4><p data-en="Precise panel cutting.">Hassas panel kesimi.</p></div>
    <div class="rv"><i>3</i><h4 data-en="Embroidery">Nakış</h4><p data-en="Logo embroidered in-house.">Logo kendi makinelerimizde.</p></div>
    <div class="rv"><i>4</i><h4 data-en="Assembly">Montaj</h4><p data-en="ABS shell + EVA absorber.">ABS kabuk + EVA darbe emici.</p></div>
    <div class="rv"><i>5</i><h4 data-en="Quality control">Kalite kontrol</h4><p data-en="EN 812 batch checks.">EN 812 parti kontrolü.</p></div>
  </div>
  <div class="tarih" style="margin-top:60px">
    <div class="rv"><b>1986</b><p data-en="We started out making caps.">Şapka üreterek yola çıktık.</p></div>
    <div class="rv"><b>2000</b><p data-en="We expanded our machine park.">Makine parkurumuzu genişlettik.</p></div>
    <div class="rv"><b>2010</b><p data-en="Added safety equipment; set up our production area and sales &amp; marketing department.">İş güvenliği ekipmanlarını ekledik; üretim alanı ile satış-pazarlama bölümünü kurduk.</p></div>
    <div class="rv"><b data-en="Today">Bugün</b><p data-en="Four brands: Shelter, Lymra, Houcap and Disi Safety.">Dört marka: Shelter, Lymra, Houcap ve Disi Safety.</p></div>
  </div>
</div></section>

<section><div class="wrap">
  ''' + sh("İçeriden", "Inside", "İç kabuk ve dış kabuk", "Inner and outer shell", "ABS iç kabuk, EVA darbe emici ve havlu ter bandı.", "ABS inner shell, EVA absorber and towelling sweat band.") + '''
  <div class="galeri">
    <a href="img/katalog/shl-ic-02a.jpg" data-lb="img/katalog/shl-ic-02a.jpg"><img src="img/katalog/shl-ic-02a.jpg" alt="İç kabuk" loading="lazy"></a>
    <a href="img/katalog/shl-ic-03a.jpg" data-lb="img/katalog/shl-ic-03a.jpg"><img src="img/katalog/shl-ic-03a.jpg" alt="İç kabuk" loading="lazy"></a>
    <a href="img/wa-20.08.57-1.jpeg" data-lb="img/wa-20.08.57-1.jpeg"><img src="img/wa-20.08.57-1.jpeg" alt="ABS iç kabuk" loading="lazy"></a>
    <a href="img/wa-20.08.58-1.jpeg" data-lb="img/wa-20.08.58-1.jpeg"><img src="img/wa-20.08.58-1.jpeg" alt="Şapka içi" loading="lazy"></a>
    <a href="img/katalog/shl-ic-04a.jpg" data-lb="img/katalog/shl-ic-04a.jpg"><img src="img/katalog/shl-ic-04a.jpg" alt="İç kabuk" loading="lazy"></a>
    <a href="img/katalog/shl-ic-02b.jpg" data-lb="img/katalog/shl-ic-02b.jpg"><img src="img/katalog/shl-ic-02b.jpg" alt="İç kabuk" loading="lazy"></a>
    <a href="img/katalog/shl-ic-03b.jpg" data-lb="img/katalog/shl-ic-03b.jpg"><img src="img/katalog/shl-ic-03b.jpg" alt="İç kabuk" loading="lazy"></a>
    <a href="img/katalog/shl-ic-04b.jpg" data-lb="img/katalog/shl-ic-04b.jpg"><img src="img/katalog/shl-ic-04b.jpg" alt="İç kabuk" loading="lazy"></a>
  </div>
</div></section>

<section class="sec-w"><div class="wrap ikili">
  <div class="gr2 rv"><a href="img/sayfa/dms-prestij.jpg" data-lb="img/sayfa/dms-prestij.jpg"><img src="img/sayfa/dms-prestij.jpg" alt="Prestij model özel üretim" loading="lazy"></a></div>
  <div class="rv"><span class="pill" data-en="Custom production">Özel üretim</span><h2 data-en="Your model, your details">Sizin modeliniz, sizin detaylarınız</h2>
    <p data-en="Example: the Prestige model — reflective strips on the edges keep it visible at night, and an elastic buckle fits the head easily.">Örnek: Prestij model — kenarlarındaki reflektif şeritler sayesinde gece de görünür; lastikli tokası başa kolayca uyum sağlar.</p>
    <ul class="liste"><li data-en="Reflective strips">Reflektif şerit</li><li data-en="Adjustable elastic buckle">Ayarlanabilir lastikli toka</li><li data-en="Shock-absorbing foam and sweat band">Darbe emici sünger ve ter bandı</li><li data-en="11 colour options">11 renk seçeneği</li></ul>
    ''' + TEKLIF_BTN + '''</div>
</div></section>
''' + cta_band("Fabrikamızı ziyaret edin", "Visit our factory", "Üsküdar / İstanbul — randevu ile tesis ziyareti.", "Üsküdar / Istanbul — factory visits by appointment."),
)

# ---------- BELGELER ----------
DL_IKON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7"><path d="M6 2h9l5 5v15H6z"/><path d="M14 2v6h6M9 13h8M9 17h6"/></svg>'
S["belgeler"] = dict(
    baslik="Belgeler ve Sertifikalar — Disi Safety",
    govde=phero("Belgeler", "Documents", "İndirmeler", "Downloads",
                "Belgeler ve <em>sertifikalar</em>", "Documents & <em>certificates</em>",
                "EN 812 sertifikası, uygunluk beyanı, teknik föyler ve kataloglar — her zaman güncel sürüm.",
                "EN 812 certificate, declaration of conformity, data sheets and catalogs — always the current version.",
                "img/sayfa/blg-sertifika.jpg", KATALOG_BTN.replace("btn-ghost", "btn-red"), ct=True)
    + f'''
<section><div class="wrap">
  {sh("İndirmeler", "Downloads", "Dosyalar", "Files")}
  <div class="dl rv">
    <div class="dr"><span class="di"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7"><path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/></svg></span><div><h4 data-en="EN 812 Certificate">EN 812 Sertifikası</h4><p data-en="EC type-examination certificate">AT tip inceleme sertifikası</p></div><span class="tg">PDF</span><a href="#" onclick="return false" title="Dosya firmadan gelecek" data-en="Soon">Yakında</a></div>
    <div class="dr"><span class="di">{DL_IKON}</span><div><h4 data-en="EU Declaration of Conformity">AB Uygunluk Beyanı</h4><p>Declaration of Conformity (DoC)</p></div><span class="tg">PDF</span><a href="#" onclick="return false" title="Dosya firmadan gelecek" data-en="Soon">Yakında</a></div>
    <div class="dr"><span class="di">{DL_IKON}</span><div><h4 data-en="ISO 9001 Certificate">ISO 9001 Belgesi</h4><p data-en="Quality management system">Kalite yönetim sistemi</p></div><span class="tg">PDF</span><a href="#" onclick="return false" title="Dosya firmadan gelecek" data-en="Soon">Yakında</a></div>
    <div class="dr"><span class="di">{DL_IKON}</span><div><h4 data-en="Technical Data Sheets">Teknik Föyler</h4><p data-en="Dimensions, materials, care">Ölçü, malzeme, bakım</p></div><span class="tg">PDF</span><a href="#" onclick="return false" title="Dosya firmadan gelecek" data-en="Soon">Yakında</a></div>
    <div class="dr"><span class="di"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7"><path d="M4 5c3-1 5-1 8 1 3-2 5-2 8-1v14c-3-1-5-1-8 1-3-2-5-2-8-1z"/><path d="M12 6v14"/></svg></span><div><h4 data-en="Shelter Catalog">Shelter Kataloğu</h4><p data-en="Bump caps, PPE and workwear">Darbe emici şapka, KKD ve iş giysileri</p></div><span class="tg">PDF · 4 MB</span><a href="{PDF}" target="_blank" data-en="Download ↓">İndir ↓</a></div>
  </div>
</div></section>

<section class="sec-w"><div class="wrap ikili">
  <div class="gr2 rv"><a href="img/sayfa/blg-sertifika.jpg" data-lb="img/sayfa/blg-sertifika.jpg"><img src="img/sayfa/blg-sertifika.jpg" alt="Sertifikalar" loading="lazy"></a></div>
  <div class="rv"><span class="pill" data-en="Certificates">Sertifikalar</span><h2 data-en="Documented quality">Belgeli kalite</h2>
    <p data-en="As shown in our catalog:">Kataloğumuzda yer alan belgeler:</p>
    <ul class="liste"><li data-en="EC type-examination certificate">AT tip inceleme sertifikası</li><li data-en="ISO 9001 certificate">ISO 9001 belgesi</li><li data-en="Shelter® trademark registration (Turkish Patent Institute)">Shelter® marka tescil belgesi (Türk Patent)</li><li data-en="Capacity report (Union of Chambers)">Kapasite raporu (TOBB)</li></ul>
    <a class="btn btn-red" href="{PDF}#page=20" target="_blank" data-en="See in catalog ↗">Katalogda gör ↗</a></div>
</div></section>
''' + cta_band("Aradığınız belgeyi bulamadınız mı?", "Can't find a document?", "Bize yazın, güncel sürümü e-posta ile gönderelim.", "Write to us and we will email the current version."),
)

# ---------- KATALOGLAR ----------
S["kataloglar"] = dict(
    baslik="Kataloglar — Disi Safety",
    govde=phero("Kataloglar", "Catalogs", "Kataloglar", "Catalogs",
                "Ürün <em>kataloglarımız</em>", "Our <em>catalogs</em>",
                "Darbe emici şapka, KKD ve iş giysileri için Shelter kataloğu; promosyon ürünleri için promosyonajans.com.",
                "The Shelter catalog for bump caps, PPE and workwear; promosyonajans.com for promotional products.",
                "img/katalog/kapak-shelter.jpg", KATALOG_BTN.replace("btn-ghost", "btn-red") + btn("Promosyon ↗", "Promotional ↗", "https://www.promosyonajans.com/", "btn-ghost", ' target="_blank" rel="noopener"'), ct=True)
    + f'''
<section><div class="wrap">
  <div class="kgrid" id="kgrid"></div>
</div></section>

<section style="padding-top:0"><div class="wrap">
  {sh("Online inceleyin", "Browse online", "Shelter Kataloğu", "Shelter Catalog", "Sayfaları buradan çevirin veya PDF olarak indirin.", "Flip through the pages here or download the PDF.")}
  <div class="pdfv rv"><iframe src="{PDF}#view=FitH" title="Shelter Kataloğu" loading="lazy"></iframe></div>
</div></section>
''' + cta_band(),
)

# ---------- TEKLİF / İLETİŞİM ----------
S["teklif"] = dict(
    baslik="Teklif İste ve İletişim — Disi Safety",
    govde=phero("Teklif İste", "Request a Quote", "İletişim", "Contact",
                "Teklif <em>isteyin</em>", "Request a <em>quote</em>",
                "Ürün, adet ve logo bilgilerinizi gönderin; 24 saat içinde dönüş yapıyoruz. Banka bilgileri ve mail order ile ödeme seçenekleri aşağıda.",
                "Send product, quantity and logo details — we reply within 24 hours. Bank details and mail order payment options are below.",
                "gen/factory.webp", btn("Banka Bilgileri", "Bank Details", "#modal:banka") + btn("Mail Order", "Mail Order", "#modal:mailorder", "btn-ghost"))
    + '''
<section><div class="wrap duo">
  <div class="dbox w rv">
    <span class="pill" data-en="Quote">Teklif</span>
    <h2 data-en="Quote form">Teklif formu</h2>
    <p style="color:var(--mut)" data-en="We reply within 24 hours.">24 saat içinde dönüş yapıyoruz.</p>
    <form onsubmit="event.preventDefault();this.innerHTML='<p class=f style=font-size:18px>✓ Talebiniz alındı (demo).</p>'">
      <input placeholder="Ad Soyad" data-en-ph="Full name" required><input placeholder="Firma" data-en-ph="Company">
      <input type="email" placeholder="E-posta" data-en-ph="Email" required><input placeholder="Telefon" data-en-ph="Phone">
      <select><option>Shelter</option><option>Lymra</option><option>Houcap</option><option data-en="PPE">KKD</option><option data-en="Textile">Tekstil</option><option data-en="Promotional">Promosyon</option></select>
      <select><option>250–500</option><option>500–1.000</option><option>1.000–5.000</option><option>5.000+</option></select>
      <textarea class="f" placeholder="Mesajınız" data-en-ph="Your message"></textarea>
      <button class="btn btn-red f" style="justify-content:center" data-en="Send">Gönder</button>
    </form>
  </div>
  <div class="dbox n rv"><img class="deco" src="img/hat.png" alt="">
    <span class="pill" style="background:rgba(255,255,255,.1);color:#fff" data-en="Dealers">Bayiler</span>
    <h2 data-en="Dealer Portal">Bayi Portalı</h2>
    <p data-en="Prices, stock, orders and marketing files — after login.">Fiyat, stok, sipariş ve pazarlama dosyaları — giriş sonrası.</p>
    <ul><li data-en="Dealer price list">Bayi fiyat listesi</li><li data-en="Live stock status">Anlık stok durumu</li><li data-en="Order &amp; shipment tracking">Sipariş & kargo takibi</li><li data-en="Photos &amp; catalogs">Görsel & katalog arşivi</li></ul>
    <a class="btn btn-red" href="bayi.html" data-en="Dealer Login →">Bayi Girişi →</a>
  </div>
</div></section>

<section style="padding-top:0"><div class="wrap">
  ''' + sh("İletişim", "Contact", "Bize ulaşın", "Get in touch") + '''
  <div class="ilt">
    <a href="tel:+902163084432"><small data-en="Phone">Telefon</small><b>+90 216 308 44 32</b></a>
    <a href="https://wa.me/902163084432" target="_blank" rel="noopener"><small>WhatsApp</small><b>+90 216 308 44 32</b></a>
    <a href="mailto:info@disisafety.com"><small data-en="Email">E-posta</small><b>info@disisafety.com</b></a>
    <div><small data-en="Address">Adres</small><b>Ferah Mah. Ferah Yolu Sk. No: 6/3<br>Üsküdar / İstanbul</b></div>
  </div>
  <div class="harita rv"><iframe src="https://maps.google.com/maps?q=Ferah%20Yolu%20Sokak%206%20%C3%9Csk%C3%BCdar%20%C4%B0stanbul&z=15&output=embed" title="Harita" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
</div></section>
''',
)


# ---------- REFERANSLAR ----------
def lb(yol, alt=""):
    return f'<a href="{yol}" data-lb="{yol}"><img src="{yol}" alt="{e(alt)}" loading="lazy"></a>'

FOY = [("foy-shl01", "Shelter SHL 01"), ("foy-shl01-kisa", "Shelter SHL 01 · 3 cm"), ("foy-shl02", "Shelter SHL 02"), ("foy-shl03", "Shelter SHL 03"),
       ("foy-shl04", "Shelter 04"), ("foy-shl05", "Shelter SHL 05"), ("foy-shl07", "Shelter SHL 07"), ("foy-lymra", "Lymra")]
KMP = [("kmp-yelek-sapka", "İkaz yelekleri ve darbe emici şapkalar"), ("kmp-ikaz", "İkaz ve yönetici yelekleri"), ("kmp-kislik", "Kışlık iş aksesuarları"), ("kmp-boyunluk", "Boyunluk")]
S["referanslar"] = dict(
    baslik="Referanslar — Kurumsal Logo Uygulamaları · Disi Safety",
    govde=phero("Referanslar", "References", "Referanslarımız", "Our references",
                "Kurumsal <em>logo</em> uygulamaları", "Corporate <em>logo</em> work",
                "Logo nakış ve baskı uygulamalı darbe emici şapka üretimi — sanayi, otomotiv ve havacılık firmaları için yaptığımız çalışmalardan örnekler.",
                "Bump caps with embroidered and printed logos — examples of our work for industrial, automotive and aviation companies.",
                "img/referans/ref-logo-2.jpg", TEKLIF_BTN)
    + f'''
<section><div class="wrap">
  {sh("Logo uygulamaları", "Logo work", "Markanız şapkanızda", "Your brand on your cap", "Nakış veya baskı; firmanızın renkleriyle.", "Embroidered or printed, in your company colours.")}
  <a class="refbig rv" href="img/referans/ref-logo-uygulamalari.jpg" data-lb="img/referans/ref-logo-uygulamalari.jpg"><img src="img/referans/ref-logo-uygulamalari.jpg" alt="Kurumsal logo nakış ve baskı uygulamalı darbe emici şapka örnekleri" loading="lazy"></a>
  <div class="galeri g2" style="margin-top:14px">{"".join(lb(f"img/referans/ref-logo-{i}.jpg", "Logo uygulaması") for i in range(1, 5))}</div>
</div></section>

<section class="sec-w"><div class="wrap">
  {sh("Örnek çalışmalar", "Sample work", "Model föyleri", "Model sheets", "Her model için renk seçenekleri, iç kabuk ve koli bilgisiyle hazırladığımız tanıtım föyleri.", "Product sheets for each model with colour options, inner shell and carton details.")}
  <div class="galeri foy">{"".join(lb(f"img/referans/{a}.jpg", b) for a, b in FOY)}</div>
</div></section>

<section><div class="wrap">
  {sh("Kampanyalar", "Campaigns", "Kampanya çalışmaları", "Campaign work")}
  <div class="galeri foy">{"".join(lb(f"img/referans/{a}.jpg", b) for a, b in KMP)}</div>
</div></section>
''' + cta_band("Sizin logonuzla da yapalım", "Let us make it with your logo", "Logonuzu gönderin, numune görselini hazırlayalım.", "Send your logo and we prepare a sample visual."),
)


def sayfa_yaz(ad, d):
    bas = re.sub(r"<title>.*?</title>", f"<title>{e(d['baslik'])}</title>", BAS, count=1, flags=re.S)
    bas = bas.replace("<body>", f'<body data-sayfa="{ad}">')
    js = f"<script>\n{d['js']}\n</script>\n" if d.get("js") else ""
    out = (f"{bas}<!-- Bu sayfa araclar/sayfa_uret.py ile üretildi — elle düzenleme yerine betiği düzenleyin -->\n"
           f"{UST}\n<main>\n{d['govde']}\n</main>\n{ALT}\n"
           f'<script>window.TASARIM_B=true</script>\n<script src="js/v2.js?v={SURUM}"></script>\n'
           f'<script src="js/sayfa.js?v={SURUM}"></script>\n{js}</body>\n</html>\n')
    (KOK / f"{ad}.html").write_text(out, encoding="utf-8")
    return len(out)


if __name__ == "__main__":
    for ad, d in S.items():
        print(f"{ad}.html", sayfa_yaz(ad, d))
