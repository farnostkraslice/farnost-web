#!/usr/bin/env python3
"""Sestaví HTML stránky webu farnosti Kraslice (společná hlavička, patička, logo).
Texty stránek měň tady a pak spusť:  python3 tools/build.py
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# ---------- aktuální „Pořad měsíce“ (farní ohlášky) ----------
# Mění se v administraci (/admin → Pořad měsíce), data jsou v content/porad.json.
# Web si je načítá za běhu (main.js vykreslí přehled bohoslužeb po dnech, proběhlé dny skryje).
import html
import json as _json
_porad = _json.loads((ROOT / "content/porad.json").read_text(encoding="utf-8"))
PORAD_NAZEV = _porad.get("nazev", "Pořad bohoslužeb")
# Poutě: stejný princip (/admin → Poutě), výchozí data content/poute.json
POUTE_NAZEV = _json.loads((ROOT / "content/poute.json").read_text(encoding="utf-8")).get("nazev", "Poutě")

FB = "https://www.facebook.com/profile.php?id=61595670185263"
IG = "https://www.instagram.com/farnostkraslice"
MAP = "https://www.google.com/maps?q=Kpt.+Jaro%C5%A1e+321%2F2,+358+01+Kraslice&output=embed"

# ---------- kostelík z loga (souřadnice podle originálu) ----------
CHURCH_D = (
    "M92,1101V817L287,676V630H249V606H287V548H312V606H349V630H312V670L492,817V1101Z"
    "M344,670H623V701L504,798Z"
    "M523,817L623,733V1101H523Z"
    "M648,1101V466L767,179V127H730V103H767V45H792V103H829V127H792V179L912,466V1101Z"
    "M937,733L1038,817V1101H937Z"
)
WINDOWS_D = (
    "M241,879a59,59 0 1,0 118,0a59,59 0 1,0 -118,0Z"
    "M717,587V524.5a14.5,14.5 0 0 1 29,0V587ZM766,587V524.5a14.5,14.5 0 0 1 29,0V587ZM815,587V524.5a14.5,14.5 0 0 1 29,0V587ZM741,679V617.5a14.5,14.5 0 0 1 29,0V679ZM790,679V617.5a14.5,14.5 0 0 1 29,0V679ZM746,729a34,34 0 1,0 68,0a34,34 0 1,0 -68,0Z"
)
VB = "86 40 958 1066"
LOGO = "#F8E9A4"   # barva kostelíka z loga

def church_small():
    # okna jsou průhledná (vyříznutá), ne bílá
    return f'<svg viewBox="{VB}" aria-hidden="true"><path fill="{LOGO}" fill-rule="evenodd" d="{CHURCH_D}{WINDOWS_D}"/></svg>'

ICON_FB = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M13.5 21v-7.5h2.5l.4-3h-2.9V8.6c0-.9.3-1.5 1.5-1.5h1.6V4.4c-.3 0-1.2-.1-2.3-.1-2.3 0-3.8 1.4-3.8 3.9v2.3H8v3h2.5V21h3z"/></svg>'
ICON_IG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 7.3a4.7 4.7 0 1 0 0 9.4 4.7 4.7 0 0 0 0-9.4zm0 7.7a3 3 0 1 1 0-6 3 3 0 0 1 0 6zm6-7.9a1.1 1.1 0 1 1-2.2 0 1.1 1.1 0 0 1 2.2 0zM21.9 8c-.1-1.6-.4-3-1.6-4.2S17.6 2.2 16 2.1C14.3 2 9.7 2 8 2.1c-1.6.1-3 .4-4.2 1.6S2.2 6.4 2.1 8C2 9.7 2 14.3 2.1 16c.1 1.6.4 3 1.6 4.2s2.6 1.5 4.2 1.6c1.7.1 6.3.1 8 0 1.6-.1 3-.4 4.2-1.6s1.5-2.6 1.6-4.2c.1-1.7.1-6.3.2-8zm-2.2 9.8a3.3 3.3 0 0 1-1.8 1.8c-1.3.5-4.3.4-5.8.4s-4.5.1-5.8-.4a3.3 3.3 0 0 1-1.8-1.8c-.5-1.3-.4-4.3-.4-5.8s-.1-4.5.4-5.8a3.3 3.3 0 0 1 1.8-1.8C7.5 4 10.5 4.1 12 4.1s4.5-.1 5.8.4a3.3 3.3 0 0 1 1.8 1.8c.5 1.3.4 4.3.4 5.8s.1 4.5-.3 5.7z"/></svg>'
ARROW = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12h15M13 6l6 6-6 6"/></svg>'
DOWN = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 4v13M6 12l6 6 6-6M5 21h14"/></svg>'
SOC = f'<div class="soc"><a href="{FB}" target="_blank" rel="noopener" aria-label="Facebook">{ICON_FB}</a><a href="{IG}" target="_blank" rel="noopener" aria-label="Instagram">{ICON_IG}</a></div>'

# Menu ve stejném pořadí jako na původním webu
NAV = [("historie", "historie.html", "Historie"), ("kontakty", "kontakty.html", "Kontakty"),
       ("tabor", "detsky-tabor.html", "Dětský tábor"), ("aktuality", "aktuality.html", "Aktuality"),
       ("porad", "porad-mesice.html", "Pořad měsíce"), ("poute", "poute.html", "Poutě"),
       ("galerie", "galerie.html", "Galerie")]

def header():
    items = "".join(f'<li><a href="{h}" data-page="{k}">{t}</a></li>' for k, h, t in NAV)
    return f'''<a class="skip" href="#obsah">Přeskočit na obsah</a>
<header><div class="wrap nav">
  <a class="brand brand-mark" href="index.html" aria-label="Římskokatolická farnost Kraslice – úvod">{church_small()}</a>
  <nav aria-label="Hlavní menu"><ul id="menu">{items}<li>{SOC}</li></ul></nav>
  <button class="burger" aria-label="Menu" aria-expanded="false" aria-controls="menu"><svg viewBox="0 0 24 24"><path d="M4 8h16M4 16h16"/></svg></button>
</div></header>'''

def footer():
    return f'''<footer><div class="wrap">
  <div class="foot">
    <div>
      <a class="brand" href="index.html">{church_small()}<span><b>Římskokatolická</b><small>farnost Kraslice</small></span></a>
      <p class="foot-verse">„Já jsem světlo světa.“ <br><small style="font-family:var(--sans);font-style:normal;font-size:13px;letter-spacing:.12em;text-transform:uppercase;color:#9AA6BC">Jan 8,12</small></p>
      {SOC}
    </div>
    <div><h4>Adresa</h4><p>Kpt. Jaroše 321/2<br>358 01 Kraslice</p></div>
    <div><h4>Farní kostel</h4><p>Nejsvětějšího Těla Kristova (Božího Těla)<br>Hradební 1821, 358 01 Kraslice</p></div>
    <div><h4>Údaje</h4><p>IČ: 45374872<br>Č. ú.: 860622379/0800</p><p style="margin-top:10px"><a href="kontakty.html">Kontakty →</a></p></div>
  </div>
  <div class="foot-bottom"><span>© 2026 Římskokatolická farnost Kraslice. Všechna práva vyhrazena.</span><span class="foot-legal"><a href="ochrana-osobnich-udaju.html">Ochrana osobních údajů</a><a href="cookies.html">Zásady cookies</a></span></div>
</div></footer>'''

SITE = "https://farnostkraslice.cz"
# údaje pro Google: název webu a logo farnosti (jen na úvodní stránce)
LDJSON = "\n" + '<script type="application/ld+json">' + _json.dumps([
    {"@context": "https://schema.org", "@type": "WebSite", "name": "Římskokatolická farnost Kraslice", "alternateName": "Farnost Kraslice", "url": SITE + "/"},
    {"@context": "https://schema.org", "@type": "Organization", "name": "Římskokatolická farnost Kraslice", "url": SITE + "/",
     "logo": SITE + "/assets/icon-512.png", "address": {"@type": "PostalAddress", "streetAddress": "Kpt. Jaroše 321/2", "postalCode": "358 01", "addressLocality": "Kraslice", "addressCountry": "CZ"}},
], ensure_ascii=False) + "</script>"
SITEMAP = []

def page(slug, key, title, desc, body, line=True):
    line_svg = ('<div id="shapes" aria-hidden="true"></div>' if line else '')
    qr = '<script src="assets/js/qrcode.min.js"></script>' if 'id="qr' in body else ''
    if slug != "404.html" and key != "" or slug in ("ochrana-osobnich-udaju.html", "cookies.html"):
        SITEMAP.append("" if slug == "index.html" else slug)
    html = f'''<!doctype html>
<html lang="cs">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta name="theme-color" content="#E3EFFA">
<link rel="canonical" href="{SITE}/{"" if slug == "index.html" else slug}">
<meta property="og:url" content="{SITE}/{"" if slug == "index.html" else slug}">
<meta property="og:site_name" content="Římskokatolická farnost Kraslice">
<meta property="og:type" content="website">
<meta property="og:locale" content="cs_CZ">
<meta property="og:image" content="{SITE}/assets/icon-512.png">
<link rel="icon" href="/favicon.ico" sizes="32x32">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/assets/favicon-48.png" sizes="48x48" type="image/png">
<link rel="icon" href="/assets/icon-192.png" sizes="192x192" type="image/png">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">{LDJSON if slug == "index.html" else ""}
<link rel="preload" href="assets/fonts/Adorage.otf" as="font" type="font/otf" crossorigin>
<link rel="stylesheet" href="style.css">
</head>
<body data-page="{key}">
{line_svg}
{header()}
<main id="obsah">
{body}
</main>
{footer()}
{qr}<script src="main.js"></script>
</body>
</html>
'''
    (ROOT / slug).write_text(html, encoding="utf-8")
    print("✓", slug)

def end_contact(title="Máte otázku? Ozvěte se nám.", text="S důvěrou se na nás obraťte – osobně, telefonicky nebo e-mailem."):
    return f'''<section data-line="end" class="bg-cream"><div class="wrap end-box reveal">
  <span class="eyebrow">Kontakt</span>
  <h2>{title}</h2>
  <p class="lead">{text}</p>
  <div class="btns"><a class="btn" href="kontakty.html">Kontakty {ARROW}</a><a class="btn ghost" href="tel:+420720512641">+420 720 512 641</a></div>
</div>
  <div class="church-spot" aria-hidden="true"></div>
</section>'''

# =====================================================================
# ÚVOD – maximálně jednoduchý, jako na původním webu
# =====================================================================
index_body = f'''<section class="hero home" data-line="hero">
  <div class="wrap home-inner">
    <!-- Vánoční přání + PF – samo se skryje po 6. 1. 2027 (main.js, data-do) -->
    <div class="xmas-post reveal" data-do="2027-01-06">
      <svg class="xp-garland" viewBox="0 0 460 30" preserveAspectRatio="none" aria-hidden="true">
        <path d="M-5 4 Q 57 22 115 8 T 230 8 T 345 8 T 465 4" fill="none" stroke="#2F5B3C" stroke-width="7" stroke-linecap="round"/>
        <path d="M-5 4 Q 57 22 115 8 T 230 8 T 345 8 T 465 4" fill="none" stroke="#3E7A50" stroke-width="2.5" stroke-dasharray="2 6" stroke-linecap="round"/>
        <circle cx="57" cy="19" r="4" fill="#C8463D"/><circle cx="172" cy="18" r="4" fill="#F8DF5A"/><circle cx="287" cy="18" r="4" fill="#C8463D"/><circle cx="402" cy="18" r="4" fill="#F8DF5A"/>
      </svg>
      <svg class="xp-star" viewBox="0 0 100 100" aria-hidden="true"><path d="M50 2 L57 43 L98 50 L57 57 L50 98 L43 57 L2 50 L43 43 Z" fill="#F8DF5A"/></svg>
      <div class="xp-txt"><b>Požehnané a šťastné Vánoce</b>
      <span>a v novém roce hodně Božího požehnání</span></div>
      <em>PF 2027</em>
    </div>
    <h1 class="wordmark reveal d1"><span>Římskokatolická</span><small>farnost Kraslice</small></h1>
    <blockquote class="reveal d2">
      <p class="verse">„Já jsem světlo světa; kdo mě následuje, nebude chodit ve tmě, ale bude mít <em>světlo života.</em>“</p>
      <p class="verse-ref">— Ježíš, Jan 8,12</p>
    </blockquote>
    <div class="btns reveal d3"><a class="btn" href="o-nas.html">O nás {ARROW}</a></div>
  </div>
  <div class="home-photo" aria-hidden="true"></div>
</section>

<section class="bg-mist home-akce"><div class="wrap">
  <div class="ha-panel reveal">
    <div class="ha-head"><span class="ha-kicker">Nejbližší akce</span><a class="ha-all" href="aktuality.html">Všechny aktuality →</a></div>
    <div class="ha-list" data-akce="3"><p class="empty">Načítám akce…</p></div>
  </div>
</div></section>'''

# Dětský tábor – cena (Kč)
TABOR_CENA = 5000
TABOR_CENA_TXT = f"{TABOR_CENA:,}".replace(",", " ")

# QR kód pro dar – stejný box je na stránce O nás i Kontakty
GIVE_BOX = '''<div class="give-box reveal d1">
    <h3>Dar přes QR kód</h3>
    <p class="muted" style="font-size:15px;margin:0 auto 18px">Vyberte částku a naskenujte kód v aplikaci své banky.</p>
    <div class="amounts" role="group" aria-label="Částka daru">
      <button type="button" data-am="200" aria-pressed="false">200 Kč</button>
      <button type="button" data-am="500" aria-pressed="true">500 Kč</button>
      <button type="button" data-am="1000" aria-pressed="false">1 000 Kč</button>
      <input id="own" inputmode="numeric" placeholder="jiná částka" aria-label="Jiná částka v Kč">
    </div>
    <div id="qr" aria-label="QR kód pro platbu"></div>
    <p class="acct">Číslo účtu farnosti · <span id="qr-amount">500 Kč</span><strong>860622379/0800</strong><button class="copy" type="button" data-copy="860622379/0800">Zkopírovat číslo účtu</button></p>
  </div>'''

# =====================================================================
# O NÁS
# =====================================================================
onas_body = f'''<section class="page-hero" data-line="hero"><div class="wrap">
  <span class="eyebrow">O nás</span>
  <h1>Život v naší farnosti</h1>
  <p class="lead">Jsme společenstvím křesťanů, kteří společně sdílejí víru v Boha, scházejí se k modlitbě a slavení eucharistie a snaží se vzájemně se podporovat v každodenním životě. Naše farní rodina zahrnuje nejen samotné město Kraslice, ale s láskou duchovně provázíme také věřící v okolních obcích – na Rotavě, Bublavě, v Šindelové a v dalších přilehlých místech našeho krásného, ale i zkoušeného pohraničního kraje.</p>
  <div class="btns"><a class="btn" href="aktuality.html">Aktuality {ARROW}</a></div>
</div></section>

<section data-line="right"><div class="wrap center reveal">
  <span class="eyebrow">Vítejte</span>
  <h2>Jsme společenstvím <em>otevřeným pro každého.</em></h2>
  <p class="lead">Rádi mezi sebou přivítáme ty, kteří víru a smysl života teprve hledají, stejně jako rodiny s dětmi, mládež i starší generaci. Všichni jste u nás upřímně vítáni.</p>
</div></section>

<section class="bg-mist" data-line="left"><div class="wrap split">
  <div class="reveal">
    <span class="eyebrow">Naše duchovní správa</span>
    <h2>S důvěrou se na nás obraťte</h2>
    <p>O naše duchovní potřeby a správu celého farního obvodu pečuje náš duchovní správce. S důvěrou a bez obav se na nás můžete obrátit v jakékoli životní situaci – ať už radostné, nebo v chvílích bolesti a hledání.</p>
    <div class="priest"><img src="assets/img/bystrik.jpg" alt="P. Bystrík Feranec" width="72" height="72"><div><small>Náš duchovní správce</small><b>P. Bystrík Feranec</b></div></div>
  </div>
  <div class="reveal d1">
    <h3>S čím vám rádi pomůžeme</h3>
    <ul class="services">
      <li><span><b>Svátosti:</b> příprava na křest (dětí i dospělých), svatbu v kostele, první svaté přijímání či biřmování.</span></li>
      <li><span><b>Duchovní opora:</b> svatá zpověď nebo osobní duchovní rozhovor.</span></li>
      <li><span><b>Návštěvy nemocných:</b> rádi navštívíme staré či nemocné farníky u nich doma s modlitbou a svátostmi.</span></li>
      <li><span><b>Těžké chvíle:</b> pomůžeme vám s křesťanským rozloučením a organizací pohřbu vašich blízkých.</span></li>
    </ul>
  </div>
</div></section>

<section data-line="right"><div class="wrap split">
  <div class="photo wide reveal"><img src="assets/img/onas-spolecne.jpg" alt="Interiér kostela" loading="lazy"></div>
  <div class="reveal d1">
    <span class="eyebrow">Společně tvoříme farnost</span>
    <h2>Farnost, to nejsme jen pan farář, ale <em>my všichni</em></h2>
    <p>Při správě a organizaci života ve farnosti pomáhají naši farníci sdružení v pastorační a ekonomické radě. Staráme se o praktické věci – od úklidu a květinové výzdoby našich kostelů přes službu lektorů a akolytů při liturgii až po organizaci farních setkání, koncertů a péči o farní budovy.</p>
    <p>Budeme upřímně vděční, pokud se budete chtít k našemu společnému úsilí jakýmkoli způsobem připojit – ať už modlitbou, nebo praktickou pomocí.</p>
  </div>
</div></section>

<section data-line="end"><div class="wrap give">
  <div class="reveal">
    <span class="eyebrow">Podpora našeho farního domova</span>
    <h2>Každý dar pomáhá</h2>
    <p>Chod farnosti a finančně velmi náročné opravy historických sakrálních památek v našem regionu můžeme zajišťovat výhradně díky vaší obětavosti a dobrovolným darům.</p>
    <p>Pokud máte možnost a chcete provoz farnosti a záchranu našeho duchovního dědictví podpořit, můžete tak učinit při nedělní sbírce, nebo zasláním finančního daru přímo na náš bankovní účet.</p>
    <p><b>Potvrzení o daru:</b> na požádání vám rádi vystavíme potvrzení o daru pro účely daňového přiznání.</p>
    <p class="muted" style="margin-top:22px;font-style:italic">Ze srdce vám děkujeme za každou vaši pomoc, štědrost a modlitbu. Kéž vám Pán Bůh vaši dobrotu oplatí.</p>
  </div>
  {GIVE_BOX}
</div>
  <div class="church-spot" aria-hidden="true"></div>
</section>'''

# =====================================================================
# HISTORIE
# =====================================================================
CHURCHES = [
    ("rotava", "rotava.jpg", "Kostel sv. Petra a Pavla v Rotavě", "Vydupaný ze země dělnickou vytrvalostí", "1914–1925",
     "Zatímco jiné kostely stavěla bohatá šlechta, tento pseudorománský kostel (1914–1925) si postavili sami dělníci z místních železáren. Procházel nejtěžší zkouškou – stavěl se během první světové války, kdy byl kritický nedostatek materiálu i peněz. Přesto ho místní lidé s obrovskou láskou dokončili."),
    ("jindrichovice", "jindrichovice.jpg", "Kostel sv. Martina v Jindřichovicích", "Barokní oáza s příběhem záchrany", "gotika a baroko",
     "Tento půvabný kostel s výraznou žlutou siluetou v sobě spojuje gotické kořeny s barokní elegancí, kterou mu vtiskli hrabata z Nostitzu. Přestože ve druhé polovině 20. století málem podlehl zkáze, dnes opět hrdě svítí do okolí. Zastavte se u něj během toulek jindřichovickou krajinou a nasajte klid místa, které dokázalo přežít bouřlivé časy."),
    ("olovi", "olovi.jpg", "Kostel sv. Michaela archanděla v Oloví", "Novogotická dominanta nad údolím Svatavy", "počátek 20. století",
     "Tento majestátní novogotický chrám, postavený na samém počátku 20. století na místě staršího hornického kostelíka, shlíží na město z výšky jako tichý strážce. Přestože v minulých desetiletích utrpěl šrámy a na čas utichl, jeho štíhlá věž s nárožními opěráky stále tvoří nezaměnitelnou kulisu krajiny, kde se potkávají Krušné hory se Smrčinami. Ideální zastavení, až budete scházet z nedaleké rozhledny Cibulka a zatoužíte po kousku nostalgické historie."),
    ("bublava", "bublava.jpg", "Kostel sv. Jakuba Staršího na Bublavě", "Chrám, který stráží hřebeny hor", "1908",
     "Tento horský kostelík byl vysvěcen v roce 1908 a jeho architektura dokonale splývá s drsnou krušnohorskou přírodou. Pokud plánujete pěší túru nebo cyklovýlet po hřebenech, zastavte se u něj. Je to ideální místo pro ztišení a načerpání nové energie."),
    ("stribrna", "stribrna.jpg", "Kostel Nejsvětějšího Srdce Páně ve Stříbrné", "Moderní novogotická perla v srdci Silberbachu", "1910",
     "Tento působivý pseudogotický chrám z roku 1910, postavený kraslickým stavitelem Augustem Hochbergerem, se pyšní majestátní, 44 metrů vysokou věží. Svým elegantním stylem skvěle doplňuje atmosféru horského údolí a známého zimního střediska. Až se budete vracet z túry na nedaleký nejvyšší vrchol západních Krušných hor Špičák, zastavte se u něj a obdivujte stavbu, která vznikla z čisté lásky a odhodlání místních obyvatel."),
    ("sindelova", "sindelova.jpg", "Kostel sv. Jiljí v Šindelové", "Barokní perla, která odmítla zaniknout", "1755",
     "Nejstarší z našich venkovských kostelů (z roku 1755) dýchá čistým barokem. Po těžkých dekádách minulého století, kdy chátral, dnes zažívá své znovuzrození. Díky nadšení dobrovolníků a spolků má novou střechu a fasádu a znovu se stává centrem kultury a setkávání na venkově."),
]

# Kronika kostelů na pergamenu (svitek se rozbalí po kliknutí). Klíč = id kostela.
# Přepis rukopisných textů od farnosti; nový kostel = nová položka.
KRONIKA = {
    "kraslice": {
        "nazev": "Kostel Božího Těla v Kraslicích",
        "nadpis": "Kraslice – kostel Božího Těla",
        "odstavce": [
            "Kostel v Kraslicích byl již ve 14. století. Byl ze dřeva, spíše hrázděný, a podle lidové historie byl zasvěcen sv. Markovi.",
            "Na konci 16. století se zvažovalo postavit nový kostel, ale evangelický, protože se v Kraslicích usadilo mnoho horníků ze Saska a ti už vyznávali luteránskou víru. Nový kostel financovali těžaři a páni ze Šumburka. Základní kámen byl položen 10. července 1614 a roku 1619 byl kostel hotov. Kostel byl dlouhý 40 metrů a široký 14 metrů. Od roku 1643 byl předělán na katolický.",
            "Tento kostel byl roku 1892 pro zchátralost zbořen a hned se začalo se stavbou nového kostela. První výkop byl zahájen 7. května 1893. Provizorní modlitebna byla zřízena v nové sportovní hale. Ze starého kostela byla přenesena část zařízení, například raně barokní kříž s korpusem, který se nachází v předsíni nového kostela do dnešních dnů.",
            "Stavbu nového kostela provedla firma König z Kynžvartu a Chebu. Dne 16. ledna 1896 byla stavba zkolaudována a 2. června 1896 vysvěcena. Slohem je to pseudorománská trojlodní bazilika. Délka nového kostela je 68 metrů, šířka cca 23 metrů (přístavky, sakristie a kaple). Na délku je kostel orientován k severozápadu. Stavitelem kostela byl snad (není to jisté) Ludvík Läbler. Zařízení je kompletně neorománské, dodala ho umělecká dílna Ferdinanda Stuflessera z tyrolského Svatého Ulrichu.",
        ],
        "podpis": "M. Bechyně",
        "prameny": [
            "Vlastní archiv",
            "Kurze Geschichte des Neubaues der Graslitzer Pfarrkirche, verfasst von A. Dick, 1892",
            "Die Dekanalkirche in Graslitz, Böhmen, E. Hammer, 1916",
            "Zur Geschichte der Kirchen in Graslitz, Dr. Alfred Riedl",
            "Sokolovsko – umění, památky, Vladimír Prokop, Lukáš Smola, 2014",
        ],
    },
    "snezna": {
        "nazev": "Kostel sv. Jakuba ve Sněžné",
        "nadpis": "Sněžná – kostel sv. Jakuba",
        "odstavce": [
            "Poutní sněženský kostel je filiálním kostelem ke kraslickému kostelu. První písemná zpráva je z roku 1508, v té době patřil pod diecézi v Regensburku. Původní stavba byla dřevěná, nebo spíše hrázděná.",
            "Už v kraslické matrice z roku 1611 je uvedeno, že je kostel filiální. Stavba dochovaná do současnosti je z první poloviny 17. století a kolem roku 1720 byla rozšířena o dlouhý presbytář. Nyní je kostel dlouhý 36 metrů a široký 15 metrů. Zařízení bylo barokní, v 90. letech bylo z velké části vykradeno.",
        ],
        "podpis": "M. Bechyně",
        "prameny": ["Vlastní archiv"],
    },
    "kostelni": {
        "nazev": "Kostel sv. Jiljí v Kostelní a Kameni",
        "nadpis": "Kostelní a Kámen – kostel sv. Jiljí",
        "odstavce": [
            "Kostel v Kostelní je jedním z nejstarších kostelů na Sokolovském okrese. Zatím je historickým otazníkem. Historická vlastivěda ho připisuje klášteru ve Waldsassenu, což je ale dokonce i podle německých pramenů nepravděpodobné, protože tento kostel je staršího založení než klášter ve Waldsassenu. To snad jednou potvrdí archeologický průzkum.",
            "Při přestavbě kostela v roce 1692 byly do jižní zdi kostela zazděny románské figurální reliéfy. Jsou to snad zbytky portálu původního vchodu.",
            "Kostel se do současnosti dochoval v barokním hávu. Zařízení je smíšené: hlavní oltář je barokní, boční oltáře a kazatelna jsou neobarokní až neoklasicistní.",
        ],
        "podpis": "M. Bechyně",
        "prameny": ["Vlastní archiv"],
    },
    "krasna-lipa": {
        "nazev": "Kostel sv. Josefa v Krásné Lípě",
        "nadpis": "Krásná Lípa – kostel sv. Josefa",
        "odstavce": [
            "Původní kaple sv. Trojice byla roku 1731 přestavěna a dostavěna na kostelík. Byla nahrazena současným kostelem sv. Josefa, který vznikl mezi roky 1811 až 1813.",
            "Kostel je v empírovém stylu. Zařízení je částečně empírové (hlavní oltář je spíše pozdně barokní), boční oltáře jsou novorománské. Zajímavé jsou barokní varhany, které údajně pocházejí z kostela v Kynšperku nad Ohří. Oltářní obraz namaloval Johann Albert z Teplé.",
        ],
        "podpis": "M. Bechyně",
    },
    "prebuz": {
        "nazev": "Kostel sv. Bartoloměje v Přebuzi",
        "nadpis": "Přebuz – kostel sv. Bartoloměje",
        "odstavce": [
            "Předchůdcem dnešního kostela byl kostel postavený v první polovině 16. století, který byl později, roku 1567, přestavěn na luteránský. Současný pozdně barokní kostel byl postaven roku 1787. Stavitelem nového kostela byl sokolovský stavitel Johann Andreas Leistner, který pracoval pro Nostitze.",
            "Zajímavostí je, že tento nový kostel nestojí na místě původního kostela. Pozemek na stavbu nového kostela daroval Wenzel Krisch. Jeho syn byl kněz a zemřel mladý. Právě on je pochován v tomto kostele a jeho náhrobek je do dnešních dnů před hlavním oltářem.",
            "Zařízení kostela je barokní. Oltářní obraz Umučení sv. Bartoloměje namaloval jindřichovický malíř Franz Sattler.",
        ],
        "podpis": "M. Bechyně",
    },
    "jindrichovice": {
            "nazev": "Kostel sv. Martina v Jindřichovicích",
            "nadpis": "Jindřichovice – kostel sv. Martina",
            "odstavce": [
                    "Jindřichovice mají bohatou historii a mnoho zajímavých památek. Jednou z nepřehlédnutelných dominant je kostel sv. Martina a s ním bych rád začal tuto rubriku.",
                    "Ze znění listiny z 1. července 1340 můžeme usuzovat na existenci kostela, nebo přinejmenším kaple v Jindřichovicích. V listině stojí: „Nechť naši dědicové a nástupci (Plick) v majetku usedlí týmiž právy, jimiž oni (klášterní bratři v Teplé) toto vlastní, k čemuž já, moji dědicové a nástupci 50 grošů úroku oněm pánům a kostelu každoročně platit se zavazujeme.“ Lze předpokládat, že klášterní bratři z Teplé nevykonávali pouze patronát, ale i duchovní péči. Pokud tento listinný důkaz neplatí o kostelu v Nejdku, který je však označen jako farní až teprve roku 1384.",
                    "V Jindřichovicích byl starý kostelík roku 1658 zcela sešlý. Stál někde na místě, kde jsou dnes dvě zahrádky před školní budovou (pravá zahrádka nyní slouží jako parkoviště). Místo údajného umístění oltáře označoval železný kříž (dnes pouze kamenný podstavec). V tomto kostelíku se nacházela panská hrobka hrabat Šliků, ta byla při zřizování nového kostela zrušena. Při stavbě staré školní budovy v roce 1800 (na místě nynější z roku 1886) byly náhrobky Abunduse Šlika a jeho manželky Agnes odstraněny a umístěny na stěnu farní kůlny. Oba náhrobníky byly opatřeny jejich vyobrazeními v životní velikosti. Za rodinnou hrobku sloužila jeskyně, později používaná jako kostnice. Ve šlikovské hrobce byla též pohřbena se svým dítětem Katharina von Globen, rozená von Thulln, zemřelá 14. 7. 1598 ve věku 26 let. Hrobka sama byla přeměněna ve sklep školní budovy, též roku 1800. Abundus Šlik, hrabě von Passau (Bassano) a von Weisskirchen, tajný rada a c. k. vrchní lovčí, zemřel roku 1589 ve věku 69 let a jeho třetí manželka Agnes, rozená hraběnka z Lipy, zemřela roku 1610.",
                    "Nynější kostel sv. Martina, biskupa v Tours ve Francii, stojí o dvanáct sáhů severněji oproti původnímu. Současný kostel se začal stavět v roce 1658 pod patronací vrchnosti, tj. Hanse Hartwiga Nostice-Rhienecka. Okolní přifařené vsi obstarávaly dopravu stavebního materiálu a vrchnost jej platila, stejně jako řemeslníky. Nový kostel byl dostavěn v roce 1661, kdy v něm sloužil první mši svatou pater Matthias Frans Kaiser. Věž nového kostela byla velmi vysoká, se dvěma lucernami a pokrytá břidlicí. V roce 1790 se zřítila část severní zdi kostela a nákladem 800 zlatých byla opravena. Od té doby podpírají zdi kostela pilíře. Také vnitřní strop byl opatřen novým táflováním a celá budova byla vně i uvnitř zrenovována. Z dobrovolných příspěvků farníků byl roku 1797 pořízen nový hlavní oltář a v roce 1801 nová kazatelna od jindřichovického truhláře Josefa Sättlera, která byla moderně vyzdobena.",
                    "Již následujícího roku, 13. června 1802 ve 23 hodin, udeřil blesk do věže a zapálil střechy. Kostel byl vážně poškozen, shořely všechny tři oltáře, kazatelna, mnoho ornátů a valná část varhan. Shořela věž se dvěma zvony a městské hodiny se dvěma zvonci. Z kostela zbylo torzo. Patron hrabě Bedřich Nostic-Rhieneck nechal na svůj náklad 14 991 zlatých v bankocetlích kostel opravit během pěti měsíců. Slavnostní bohoslužba se konala 11. listopadu (na sv. Martina). Byly zprovozněny varhany s 12 registry, dva boční oltáře Bolestné Matky Boží a sv. Jana Nepomuckého byly obnoveny, ostatní zůstalo zatím bez výzdoby. Poté byl v roce 1804 pořízen hlavní oltář a kazatelna od truhláře J. Wilda (v empírovém slohu), na oltáři byl obraz sv. Martina od sokolovského akademického malíře Antona Glassla (nynější obraz je od pražského malíře K. Svobody z roku 1851, také pořízen nákladem Nosticů).",
                    "Nová střecha byla pokryta dvojitým šindelem, věž byla zřetelně snížena, kopule jen s jednou lucernou byla pokryta dvakrát cínovaným plechem. Byly pořízeny nové hodiny se dvěma novými zvonci. Roztavené zvony musely být přelity. Větší zvon nesl vyobrazení sv. Martina a hraběcí nosticovský erb a na okraji byl opatřen nápisem „Christoph di Valle fudit me Egrae 1803“ (Christoph Valle odlil mne v Chebu). Menší zvon byl puklý a v roce 1821 byl přelit, nesl vyobrazení sv. Josefa a sv. Barbory s nápisem „Christoph di Valle fudit me Egrae 1821“ a pod tím „Bože, ochraň město a zemi od válek, krup, moru a požáru“. Takzvaný zvon pro pozdvihování ve věžičce na střeše lodi kostela nechal na svůj náklad přelít hraběcí nosticovský fořt Franc Rümmler s manželkou Susannou, rozenou Pöschlovou, neboť i tento zvon byl puklý.",
                    "V první světové válce byly při sběru kovů tyto zvony odvezeny (kromě hodinových zvonců, ty jsou na svém místě v lucerně ve věži do dnešních dob). Po první světové válce byly zakoupeny dva nové velké zvony, které ovšem byly za druhé světové války opět odvezeny a po válce se již nevrátily. Dnes je ve věži kromě zmíněných hodinových zvonců pouze železný zvon z roku 1917 z evangelického hřbitova, kde visel ve dřevěné zvonici. Přestěhovali ho v 50. letech 20. století zdejší dosídlenci z Rumunska. V roce 2001 jsme při opravě sanktusové věžičky na lodi kostela instalovali starý hornický zvon ze školy postavené roku 1800 (zvon z roku 1727 od France Widala z Chebu). Objevil jsem ho ve věži, kde byl provizorně zavěšen a užíván jako umíráček. O tomto zvonku se ještě v mých článcích zmíním.",
                    "Na jižní straně věže je usazen náhrobník Christopha Hutschenreutera a jeho manželky Rosiny, rozené Pöschl. Christoph H. vlastnil v Rotavě hamr a v Jindřichovicích starobylý dům čp. 10 (nyní již bohužel zbořený, stál na rohu Zámecké ulice v místě, kde nyní parkují nákladní vozy). Jeho žena byla dcerou panského hejtmana Pöschla a zemřela 17. 4. 1705 v 72 letech, on sám 25. 2. 1707 ve stáří 79 let. Ostatky paní R. H. odpočívají v kostele u Bolestné Matky Boží (dnes je zde zámecký oltář). Náhrobník je památkou na zrušený hřbitov, který se rozkládal kolem kostela a byl několikrát rozšiřován. Císařským nařízením musely být hřbitovy okolo kostelů od roku 1789 ze sanitárních důvodů rušeny a překládány. V té době získalo panstvo místo, kde nyní stojí pomník z 1. světové války, hřbitov byl o tuto plochu rozšířen, a tím bylo přeložení hřbitova oddáleno. Teprve v roce 1842 byl založen nynější hřbitov a ten okolo kostela zrušen. Vedle nynějšího hřbitova byl v roce 1922 založen evangelický hřbitov, kde se v současné době převážně pohřbívá.",
                    "V roce 1895 byl kostel opravován, pořídily se dva nové obrazy pro boční oltáře z křesťanské akademie v Praze za částku 412 zlatých. Dárci byli paní Emílie Rölz a rodina Baumannova z Jindřichovic. Nová kostelní okna zaplatil z velké části Erwin Nostic (400 zlatých), zbytek doplnila sbírka. Továrník Adolf Lössl z Vídně, jindřichovický rodák, daroval levé kostelní okno v presbytáři za 680 zlatých. Na pravé straně darovala okno městská obec Jindřichovice. Okna jsou z Innsbrucku v Tyrolích. Vymalování kostela provedl malíř Becker z Chebu za 800 zlatých, to zaplatily přifařené obce. Zednické opravy stěn obstaral nosticovský patronátní úřad za obnos 1 050 zlatých. V roce 1899 byla provedena vnější oprava za 3 780 korun, rovněž hrazená nosticovským patronátním úřadem.",
                    "V 50. letech 20. století byl pořízen nový šindel, který ovšem byl špatně napuštěn, takže byl při opravě v 70. letech opět vyměněn. Oprava kostela v 70. letech byla velice nekvalitní, a proto kostel velmi brzy zchátral, čehož jsme svědky až do dnešních dnů. Jediné, co se povedlo, byla oprava vitráží, které byly přesazeny do nového olova.",
                    "V současné době je kostel v neutěšeném stavu. Opravy postupně pokračují. V posledním desetiletí bylo provedeno odvodnění a báně byly pokryty měděným plechem. Věž byla opatřena novými okny a žaluziemi. Byla také uskutečněna výměna elektrických rozvodů a v minulém roce byla vyměněna část poškozené konstrukce krovů.",
                    "Závěrem bych chtěl stručně popsat stavbu. Jedná se o stavbu z období raného baroka, i když exteriér vypadá díky gotizujícím oknům a dodatečně přistavěným pilířům z roku 1790 starobyleji. Na rané baroko spíše poukazuje západní štít s volutami a oválnými okénky v rámcích. Gotizující prvky jsou snad z oprav z let 1802–1803 po požáru (zatím nebyl proveden stavebně historický průzkum). Na jihu kostel navazuje na hranolovou věž, v horních patrech přecházející v osmihrannou, která je zakryta cibulovou střechou s lucernou. Tuto památku je třeba zachovat pro další generace. Snad se dílo podaří."
            ],
            "podpis": "M. Bechyně",
            "prameny": [
                    "„Slavnostní spis k oslavě 400letého výročí města Jindřichovic“ z roku 1937 od H. Brandla (přeložil J. Černý z Prahy)",
                    "J. Seitz: Heinrichsgrün",
                    "Vlastní archiv autora"
            ]
    },
    "olovi": {
        "nazev": "Kostel sv. Michaela archanděla v Oloví",
        "nadpis": "Oloví – kostel sv. archanděla Michaela",
        "odstavce": [
            "Oloví je podobně jako Jáchymov a Horní Blatná nové město, založené jako hornické kvůli těžbě rud, hlavně olova. První kostel je doložen roku 1524. Tento kostel byl v letech 1597 až 1603 přestavován protestanty (horníky ze Saska). Pozdně gotická stavba byla jednolodní, s polygonálním presbytářem a přistavěnou osmibokou věží. Po rekatolizaci byl kostel dovybavován a upravován.",
            "Na konci 19. století začali měšťané uvažovat o stavbě nového kostela, podobně jako v Kraslicích. Na konci roku 1897 se začalo s bouráním starého kostela a až 23. června 1901 byl položen základní kámen nového kostela. Již 29. září 1902 byl nový kostel hotov a mohl být vysvěcen. Nový kostel je v novogotickém stylu. Projektantem je pražský architekt Rudolf Vomáčka. Stavba byla provedena firmou Emila Lizky ze Sokolova. Při stavbě nového kostela se provizorně sloužily mše svaté ve škole (stará olovská škola).",
            "Zařízení nového kostela je kompletně neogotické až na pár věcí ze starého kostela. Za zmínku stojí hlavně střepy vitrají s heraldikou z roku 1603, které jsou včleněny do nových jižních oken.",
        ],
        "podpis": "M. Bechyně",
    },
    "bublava": {
        "nazev": "Kostel Nanebevzetí Panny Marie na Bublavě",
        "nadpis": "Bublava – kostel Nanebevzetí Panny Marie",
        "odstavce": [
            "O stavbě kostela v obci Bublava se začalo uvažovat v druhé polovině 19. století. Nejdříve se jako provizorní kaple používala jedna z místností školy, než byla v dolní Bublavě 15. srpna 1883 vysvěcena kaple sv. Anny. Poté začal spolek pro stavbu kostela, který se v průběhu doby zformoval z obyvatel obce, shromažďovat prostředky na stavbu farního kostela.",
            "Základní kámen nového kostela byl položen 15. srpna 1886. Stavitelem byl Emanuel Gemeinhard z Kraslic. Nový kostel byl vysvěcen 15. srpna 1887. Kostel je postaven ve skromnější neorománské verzi.",
            "Zařízení je pseudorománské. Podobně jako v Kraslicích nebo ve Stříbrné je veškeré vybavení od jedné firmy, v tomto případě se jedná o uměleckou dílnu Ferdinanda Stuflessera ve Svatém Ulrichu. Oltářní obraz Panny Marie Nanebevzaté namaloval Josef Kastner, absolvent vídeňské Akademie.",
        ],
        "podpis": "M. Bechyně",
    },
    "stribrna": {
        "nazev": "Kostel Nejsvětějšího Srdce Páně ve Stříbrné",
        "nadpis": "Stříbrná – kostel Nejsvětějšího Srdce Ježíšova",
        "odstavce": [
            "V roce 1901 byl v obci založen spolek pro stavbu nového kostela, aby nahradil starou hornickou barokní kapli. Základní kámen byl položen 31. října 1908. Kostel byl vysvěcen 15. října 1910. Projektantem byl kraslický stavitel August Hochberger. Kostel je v novogotickém stylu.",
            "Vybavení kostela je kompletně novogotické od jedné firmy, podobně jako v Kraslicích nebo na Bublavě, akorát od uměleckého řezbáře Konráda Martinera, také z Tyrolska.",
        ],
        "podpis": "M. Bechyně",
        "prameny": ["Vlastní archiv"],
    },
    "rotava": {
        "nazev": "Kostel sv. Petra a Pavla v Rotavě",
        "nadpis": "Rotava – kostel sv. Petra a sv. Pavla",
        "odstavce": [
            "Počátkem 20. století se začal formovat spolek pro stavbu rotavského kostela. Rotava patřila do farního obvodu jindřichovické fary a do Jindřichovic museli Rotavští docházet do kostela sv. Martina. Koncem 19. a začátkem 20. století se obec Rotava začala dynamicky rozvíjet, samozřejmě díky železárnám, které zvětšovaly své provozy.",
            "To, že Rotavští mohli začít realizovat stavbu, bylo dáno povolením pražského arcibiskupství 10. listopadu 1913. Základní kámen rotavského, zatím filiálního kostela byl položen roku 1914. Začátek první světové války stavbu zpomalil a kostel byl dokončen až v roce 1925, také díky velkému daru arcibiskupa Františka Kordače, který biřmoval v Jindřichovicích a byl mu ukázán nedokončený kostel v Rotavě. Kostel byl vysvěcen 20. září 1925.",
            "Jak je uvedeno výše, kostel byl filiální, a to k jindřichovickému kostelu sv. Martina. Je postaven v moderním novorománském slohu. Architektem byl Anton Möller z Varnsdorfu. Zařízení kostela je neorománské, již z roku 1926, z dílny Konráda Martinera ze Sv. Ulrichu. Oltář Panny Marie Lurdské byl dovezen později a je novogotický.",
            "Pro zajímavost: od farnosti Jindřichovice se Rotava osamostatnila zřízením expozitury Rotava 8. března 1937.",
        ],
        "podpis": "M. Bechyně",
        "prameny": ["Vlastní archiv"],
    },
}

def svitek(cid):
    k = KRONIKA.get(cid)
    if not k:
        return ""
    odst = "".join(f"<p>{t}</p>" for t in k["odstavce"])
    podpis = f'<p class="podpis">Sepsal: {k["podpis"]}</p>' if k.get("podpis") else ""
    prameny = ('<div class="prameny">Prameny:<ol>' + "".join(f"<li>{t}</li>" for t in k["prameny"]) + "</ol></div>") if k.get("prameny") else ""
    return f'''<div class="svitek" data-svitek>
    <button class="svitek-btn" type="button" aria-expanded="false" aria-controls="kronika-{cid}">
      <span class="vale" aria-hidden="true"><svg class="pal l" viewBox="0 0 56 76"><use href="#palicka"/></svg><svg class="pal r" viewBox="0 0 56 76"><use href="#palicka"/></svg></span>
      <span class="svitek-pecet"><span aria-hidden="true">✠</span><span>{k["nazev"]}</span></span>
    </button>
    <div class="perg" id="kronika-{cid}"><div><div class="list">
      <h3>{k["nadpis"]}</h3><span class="orn" aria-hidden="true">✦ ✦ ✦</span>
      {odst}{podpis}{prameny}
    </div></div></div>
    <span class="vale" aria-hidden="true"><svg class="pal l" viewBox="0 0 56 76"><use href="#palicka"/></svg><svg class="pal r" viewBox="0 0 56 76"><use href="#palicka"/></svg></span>
    <button class="svitek-zavrit" type="button" tabindex="-1">Svinout svitek ↑</button>
  </div>'''

SVITEK_FILTR = (
    '<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false"><defs>'
    '<filter id="perg-okraj"><feTurbulence type="fractalNoise" baseFrequency=".045" numOctaves="4" seed="7"/><feDisplacementMap in="SourceGraphic" scale="20"/></filter>'
    '<linearGradient id="dr-v" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3f210b"/><stop offset=".18" stop-color="#7a4520"/><stop offset=".36" stop-color="#b87a43"/><stop offset=".46" stop-color="#d9a066"/><stop offset=".58" stop-color="#a7682f"/><stop offset=".82" stop-color="#673715"/><stop offset="1" stop-color="#341a07"/></linearGradient>'
    '<radialGradient id="dr-k" cx=".38" cy=".32" r=".75"><stop offset="0" stop-color="#e8b47a"/><stop offset=".35" stop-color="#b47640"/><stop offset=".75" stop-color="#6e3b16"/><stop offset="1" stop-color="#3a1d08"/></radialGradient>'
    '<pattern id="dr-l" width="56" height="3" patternUnits="userSpaceOnUse"><rect width="56" height="1" fill="rgba(40,18,4,.18)"/></pattern>'
    '<symbol id="palicka" viewBox="0 0 56 76">'
    # kulička
    '<ellipse cx="11" cy="38" rx="10.5" ry="11.5" fill="url(#dr-k)"/>'
    # krček a korálek
    '<path d="M18 33h10v10H18z" fill="url(#dr-v)"/>'
    '<ellipse cx="27" cy="38" rx="4" ry="9" fill="url(#dr-v)"/>'
    '<path d="M28 30q4 8 0 16h6V30z" fill="url(#dr-v)"/>'
    # talířek (příruba) u papíru
    '<rect x="33" y="6" width="9" height="64" rx="4.5" fill="url(#dr-v)"/>'
    '<rect x="40" y="2" width="12" height="72" rx="6" fill="url(#dr-v)"/>'
    '<rect x="40" y="2" width="12" height="72" rx="6" fill="url(#dr-l)" opacity=".6"/>'
    '<rect x="41.5" y="4" width="2" height="68" rx="1" fill="rgba(255,225,180,.25)"/>'
    '</symbol></defs></svg>'
)

# kostely, ke kterým kronika zatím není: zůstávají s původním textem (SKRYTE = na přání majitelky zatím nezobrazovat)
SKRYTE = {"sindelova"}
rows = "".join(f'''<article class="church-row" id="{cid}">
    <div><span class="tag">{year}</span><h3>{name}</h3><q>{motto}</q><p>{text}</p></div>
  </article>''' for cid, img, name, motto, year, text in CHURCHES if cid not in KRONIKA and cid not in SKRYTE)
# pořadí svitků: Kraslice, pak podle CHURCHES, pak ostatní
_poradi = ["kraslice"] + [c[0] for c in CHURCHES if c[0] in KRONIKA] + [k for k in KRONIKA if k != "kraslice" and k not in {c[0] for c in CHURCHES}]
svitky = "\n  ".join(f'<div id="{cid}">{svitek(cid)}</div>' for cid in _poradi)

# Historické fotografie kostelů: galerie pod svitky, rozdělená podle kostelů (pořadí jako svitky).
# Klíč = id kostela z KRONIKA, položka = (soubor v assets/img/historie/, šířka, výška, popisek nebo "").
# Vedle každého souboru "x.jpg" (max. 1800 px) patří zmenšenina "x-m.jpg" (výška 640 px).
# Kostel bez fotek se nezobrazí; když není žádná fotka, nezobrazí se celá galerie.
HISTORICKE_FOTKY = {
    "kraslice": [
        ("kraslice-1.jpg", 1720, 1800, "Starý kostel před zbouráním (zbořen roku 1892)"),
        ("kraslice-2.jpg", 1800, 1382, "Stavba nového kostela (1893–1896), foto Antonie Schmidt"),
        ("kraslice-3.jpg", 1800, 1364, "Stavba nového kostela (1893–1896)"),
        ("kraslice-4.jpg", 1353, 1800, "Dokončování věže nového kostela"),
        ("kraslice-6.jpg", 1457, 1800, "Nový kostel, pohled od věže"),
        ("kraslice-7.jpg", 1500, 1800, "Interiér s pohledem k hlavnímu oltáři"),
        ("kraslice-8.jpg", 1433, 1800, "Nástěnná malba Krista s dětmi kolem rozety"),
    ],
    "jindrichovice": [
        ("jindrichovice-1.jpg", 1800, 1131, "Kostel od rybníka, kolorovaná pohlednice „Heinrichsgrün i. Erzgeb.“"),
        ("jindrichovice-2.jpg", 1800, 1139, "Pohled na Jindřichovice s kostelem, pohlednice „Gruß aus Heinrichsgrün“"),
        ("jindrichovice-3.jpg", 1800, 1258, "Kostel mezi stromy a domy"),
        ("jindrichovice-4.jpg", 1800, 1303, "Kostel od presbytáře"),
        ("jindrichovice-5.jpg", 1800, 1313, "Kostel se šindelovou střechou"),
        ("jindrichovice-6.jpg", 1276, 1800, "Pohled na kostel ze hřbitova"),
        ("jindrichovice-7.jpg", 1354, 1620, "Kostel na barevné fotografii"),
        ("jindrichovice-8.jpg", 1312, 1800, "Interiér s hlavním oltářem a kazatelnou"),
    ],
    "rotava": [
        ("rotava-1.jpg", 1800, 1162, "Pohled na Rotavu s kostelem, pohlednice „Gruß aus Rothau“"),
        ("rotava-2.jpg", 1344, 1656, "Průčelí kostela v zimě"),
        ("rotava-3.jpg", 1772, 1287, "Kostel s věží mezi smrky"),
        ("rotava-4.jpg", 1718, 1232, "Interiér s vánoční výzdobou"),
        ("rotava-5.jpg", 1800, 1227, "Presbytář s hlavním oltářem"),
        ("rotava-6.jpg", 1800, 1193, "Kazatelna"),
    ],
    "stribrna": [
        ("stribrna-1.jpg", 1800, 1110, "Nový kostel, pohlednice „Silberbach – Neue Katholische Kirche“"),
        ("stribrna-2.jpg", 1800, 1146, "Kostel s kamennou zdí a sousední budovou"),
        ("stribrna-3.jpg", 1778, 1370, "Pohled na kostel z boku"),
        ("stribrna-4.jpg", 1800, 1299, "Kostel pod zalesněným svahem"),
        ("stribrna-5.jpg", 1800, 1269, "Kostel v průhledu pod břízou"),
        ("stribrna-6.jpg", 1800, 1291, "Pohled na Stříbrnou s kostelem"),
        ("stribrna-7.jpg", 1270, 1800, "Kostel v zimě, pohled od silnice"),
        ("stribrna-8.jpg", 1163, 1800, "Kostel po sněhové nadílce"),
    ],
    "snezna": [
        ("snezna-1.jpg", 1800, 1253, "Kostel na staré kresbě „Kirche zu Schönau bei Graslitz“"),
        ("snezna-2.jpg", 1800, 1283, "Kostel mezi stromy"),
        ("snezna-3.jpg", 1287, 1800, "Interiér s původním barokním oltářem a kazetovým stropem"),
        ("snezna-4.jpg", 1800, 1020, "Kostel na barevné fotografii"),
    ],
    "kostelni": [
        ("kostelni-1.jpg", 1800, 1283, "Kostel se hřbitovem"),
        ("kostelni-2.jpg", 1800, 1292, "Pohled na kostel od polní cesty"),
        ("kostelni-3.jpg", 1800, 1269, "Pohled na Kostelní s kostelem"),
        ("kostelni-4.jpg", 1215, 1800, "Věž kostela, 1992"),
        ("kostelni-5.jpg", 1220, 1800, "Kostel od hřbitova, 1992"),
        ("kostelni-6.jpg", 1800, 1216, "Interiér s hlavním oltářem, 1992"),
        ("kostelni-7.jpg", 1431, 1730, "Lesní kaple, Kámen"),
    ],
    "prebuz": [
        ("prebuz-1.jpg", 1800, 1139, "Pohled na Přebuz s kostelem, pohlednice „Frühbuss“"),
        ("prebuz-2.jpg", 1223, 1800, "Pohled do kostela otevřenými dveřmi"),
        ("prebuz-3.jpg", 1137, 1800, "Oltářní obraz Umučení sv. Bartoloměje, pod ním Pieta"),
    ],
    "krasna-lipa": [
        ("krasna-lipa-1.jpg", 1144, 1800, "Pohled na Krásnou Lípu s kostelem, pohlednice „Markt Schönlind“"),
        ("krasna-lipa-2.jpg", 1375, 1800, "Kostel od presbytáře"),
        ("krasna-lipa-3.jpg", 1800, 1142, "Interiér kostela, pohlednice „Inneres d. Kirche in Markt Schönlind“"),
        ("krasna-lipa-4.jpg", 1800, 1445, "Hlavní oltář a kazatelna"),
        ("krasna-lipa-5.jpg", 1800, 1785, "Presbytář s hlavním oltářem"),
        ("krasna-lipa-6.jpg", 1800, 1740, "Kazatelna a boční oltář"),
        ("krasna-lipa-7.jpg", 1800, 1217, "Hlavní oltář na barevné fotografii"),
    ],
    "olovi": [
        ("olovi-1.jpg", 1800, 1117, "Pohled na Oloví s kostelem, pohlednice „Kgl. freie Bergstadt Bleistadt“"),
        ("olovi-2.jpg", 1800, 1184, "Kostel v údolí pod zalesněným kopcem"),
        ("olovi-3.jpg", 1800, 1270, "Pamětní list ke svatomichalské pouti, 27. 9. 1992"),
        ("olovi-4.jpg", 1800, 1247, "Pamětní list ke svatomichalskému setkání, 25. 9. 1993"),
    ],
    "bublava": [
        ("bublava-1.jpg", 1346, 1800, "Kostel od louky"),
        ("bublava-2.jpg", 1684, 1178, "Interiér s vánoční výzdobou a betlémem"),
        ("bublava-3.jpg", 1800, 1276, "Interiér s hlavním oltářem Nanebevzetí Panny Marie"),
        ("bublava-4.jpg", 1800, 1199, "Mše svatá v zaplněném kostele"),
        ("bublava-5.jpg", 1800, 1187, "Kostel od presbytáře"),
    ],
}

def galerie_kostela(cid):
    kde, _, kostel = KRONIKA[cid]["nadpis"].partition(" – ")
    fotky = ""
    for soubor, w, h, popis in HISTORICKE_FOTKY[cid]:
        alt = html.escape(f"{popis or 'Historická fotografie'} – {kde}, {kostel}", quote=True)
        cap = f"<figcaption>{html.escape(popis)}</figcaption>" if popis else ""
        fotky += f'''
      <figure style="--r:{w / h:.3f}"><a href="assets/img/historie/{soubor}" data-foto data-popis="{html.escape(popis, quote=True)}"><img src="assets/img/historie/{soubor.replace(".jpg", "-m.jpg")}" width="{w}" height="{h}" loading="lazy" alt="{alt}"></a>{cap}</figure>'''
    return f'''<div class="hf-kostel" id="foto-{cid}">
    <h3>{kde}</h3><p class="hf-sub">{kostel}</p>
    <div class="hf-fotky">{fotky}
    </div>
  </div>'''

FOTO_OKNO = '''<dialog class="hf-okno" aria-label="Zvětšená fotografie">
  <button type="button" class="hf-x" aria-label="Zavřít">×</button>
  <button type="button" class="hf-sipka l" aria-label="Předchozí fotografie">‹</button>
  <figure><img alt=""><figcaption></figcaption></figure>
  <button type="button" class="hf-sipka r" aria-label="Další fotografie">›</button>
</dialog>
'''

_s_fotkami = [cid for cid in _poradi if HISTORICKE_FOTKY.get(cid)]
historicke_fotky = "" if not _s_fotkami else f'''
<section class="hf bg-cream" id="fotografie" data-line="right"><div class="wrap">
  <div class="center">
    <span class="eyebrow">Fotogalerie</span>
    <h2>Kostely na historických fotografiích</h2>
    <p class="lead">Klikněte na fotografii a zvětší se.</p>
  </div>
  {"".join(galerie_kostela(c) for c in _s_fotkami)}
</div></section>
<section class="hf-pas bg-navy" data-line="left"><div class="wrap">
  <div class="hf-archiv">
    <img class="hf-pol" src="assets/img/historie/milos-bechyne.jpg" width="1000" height="1218" loading="lazy" alt="Miloš Bechyně nad historickými fotografiemi a pohlednicemi ze svého archivu, 2026">
    <div class="hf-dik">
      <p>Veškeré fotografie byly poskytnuty z&nbsp;vlastního archivu <b>Miloše Bechyně</b></p>
    </div>
  </div>
</div></section>
{FOTO_OKNO}'''

BULB = '<svg viewBox="0 0 64 64" aria-hidden="true"><path d="M24 44c0-6-8-10-8-20a16 16 0 0 1 32 0c0 10-8 14-8 20z"/><path d="M25 50h14M27 56h10"/><line x1="32" y1="2" x2="32" y2="-4"/><path d="M10 10l-4-4M54 10l4-4M4 26H-2M60 26h6"/></svg>'

historie_body = f'''<section class="page-hero photo-hero" data-line="hero"><div class="wrap page-hero-grid">
  <div>
    <span class="eyebrow">Historie</span>
    <h1>Příběhy našich kostelů</h1>
    <p class="lead">Vítejte v kraji, kde strmé krušnohorské svahy ukrývají architektonické skvosty a strhující příběhy lidské víry, odhodlání i naděje. Naše kostely nejsou jen chladné zdi z kamene – jsou to místa plná dramatických osudů.</p>
    <p>Pojďte s námi sfouknout prach ze starých farních kronik a objevit historii, která vás překvapí!</p>
    <div class="btns"><a class="btn" href="aktuality.html">Aktuality {ARROW}</a><a class="btn ghost" href="kontakty.html">Adresa</a><a class="btn ghost" href="#fotografie">Fotogalerie</a></div>
  </div>
  <div class="page-hero-img hero-historie"><img src="assets/img/historie-kraslice-hero.jpg" alt="Historická fotografie kostela Božího Těla v Kraslicích"></div>
</div></section>

<section class="kronika" data-line="left"><div class="wrap">{SVITEK_FILTR}
  <div class="center" style="margin-bottom:clamp(24px,3vw,40px)">
    <span class="eyebrow">Z farní kroniky</span>
    <h2>Historie našich kostelů</h2>
    <p class="lead">Klikněte na svitek a rozbalí se.</p>
  </div>
  {svitky}
</div></section>
{historicke_fotky}
<section data-line="end"><div class="wrap center">
  <div class="reveal">
    <span class="eyebrow">Tip pro poutníky a turisty</span>
    <h2>Naše kostely pro veřejnost</h2>
    <p>Nejen během bohoslužeb, ale i při akcích, jako je „Noc kostelů“ nebo adventní koncerty. Chcete nahlédnout dovnitř mimo běžný čas? Ozvěte se nám.</p>
    <div class="btns" style="justify-content:center"><a class="btn" href="kontakty.html">Kontaktujte nás {ARROW}</a></div>
  </div>
</div>
  <div class="church-spot" aria-hidden="true"></div>
</section>'''

# =====================================================================
# KONTAKTY
# =====================================================================
kontakty_body = f'''<section class="page-hero" data-line="hero"><div class="wrap">
  <span class="eyebrow">Kontakty</span>
  <h1>Kontaktujte nás</h1>
  <p class="lead">Budeme rádi za každé vaše setkání s námi, ať už osobní, telefonické nebo e-mailové. S důvěrou se na nás obraťte.</p>
</div></section>

<section data-line="right" style="padding-top:clamp(20px,3vw,40px)"><div class="wrap contact-grid">
  <div class="cbox reveal">
    <div class="priest" style="margin:0;box-shadow:none;padding:0"><img src="assets/img/bystrik.jpg" alt="P. Bystrík Feranec" width="72" height="72"><div><small>Duchovní správce</small><b>P. Bystrík Feranec</b></div></div>
    <dl>
      <dt>E-mail</dt><dd><a href="mailto:feranec@bip.cz">feranec@bip.cz</a><br><a href="mailto:farnost.kraslice@bip.cz">farnost.kraslice@bip.cz</a></dd>
      <dt>Telefon</dt><dd><a href="tel:+420720512641">+420 720 512 641</a></dd>
      <dt>Úřední hodiny</dt><dd>pondělí – pátek, 8:30 – 16:00</dd>
      <dt>Adresa</dt><dd>Kpt. Jaroše 321/2, 358 01 Kraslice</dd>
      <dt>Farní kostel</dt><dd>Nejsvětějšího Těla Kristova (Božího Těla)<br>Hradební 1821, 358 01 Kraslice</dd>
      <dt>IČ · účet</dt><dd>45374872 · 860622379/0800</dd>
    </dl>
  </div>
  <div class="cbox reveal d1">
    <h3>Biskupství plzeňské</h3>
    <dl>
      <dt>E-mail</dt><dd><a href="mailto:bip@bip.cz">bip@bip.cz</a></dd>
      <dt>Statutární zástupci</dt><dd>Mons. Tomáš Holub, biskup plzeňský<br>P. Petr Hruška, generální vikář</dd>
      <dt>Adresa</dt><dd>náměstí Republiky 234/35, 301 00 Plzeň</dd>
      <dt>IČ · DIČ</dt><dd>45334439 · CZ45334439</dd>
    </dl>
  </div>
</div></section>

<section class="bg-cream" data-line="left"><div class="wrap give">
  <div class="reveal">
    <span class="eyebrow">Podpořte farnost</span>
    <h2>Každý dar pomáhá</h2>
    <p>Chod farnosti a opravy historických sakrálních památek můžeme zajišťovat díky vaší obětavosti a dobrovolným darům.</p>
    <p><b>Potvrzení o daru:</b> na požádání vám rádi vystavíme potvrzení o daru pro účely daňového přiznání.</p>
    <p class="muted" style="margin-top:22px;font-style:italic">Ze srdce vám děkujeme za každou vaši pomoc, štědrost a modlitbu.</p>
  </div>
  {GIVE_BOX}
</div></section>

<section data-line="end"><div class="wrap">
  <div class="center reveal"><span class="eyebrow">Najdete nás zde</span><h2>Kpt. Jaroše 321/2, Kraslice</h2></div>
  <div class="map reveal"><iframe src="{MAP}" title="Mapa – farnost Kraslice, Kpt. Jaroše 321/2" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe></div>
  <div class="center" style="margin-top:22px"><a class="btn ghost" href="https://www.google.com/maps/search/?api=1&amp;query=Kpt.+Jaro%C5%A1e+321%2F2,+358+01+Kraslice" target="_blank" rel="noopener">Otevřít v Google Mapách {ARROW}</a></div>
</div>
  <div class="church-spot" aria-hidden="true"></div>
</section>'''

# =====================================================================
# DĚTSKÝ TÁBOR
# =====================================================================
DOCS = [("assets/docs/prihlaska-tabor-2027.pdf", "Přihláška"),
        ("assets/docs/posudek-o-zdravotni-zpusobilosti.pdf", "Posudek o zdravotní způsobilosti"),
        ("assets/docs/prohlaseni-zakonnych-zastupcu.pdf", "Prohlášení zákonných zástupců"),
        ("assets/docs/souhlas-foto.pdf", "Souhlas se zveřejněním fotografií")]
# dokumenty, které se vyplňují a posílají zvlášť (papírovou přihlášku nahrazuje online formulář)
docs = "".join(f'<a class="doc" href="{h}" target="_blank" rel="noopener"><i>PDF</i>{t}</a>' for h, t in DOCS[1:])
TABOR_MAPA = "https://www.google.com/maps/place//data=!4m2!3m1!1s0x47a0eb6c52d8dda5:0x4c5296151d5499b3"
MAIL = '<a href="mailto:detskytaborslunicko@gmail.com">detskytaborslunicko@gmail.com</a>'
tabor_body = f'''<section class="page-hero photo-hero" data-line="hero"><div class="wrap page-hero-grid">
  <div>
    <span class="eyebrow">Dětský tábor</span>
    <h1>Léto plné zážitků, dobrodružství a nových přátel</h1>
    <dl class="facts-strip">
      <div><dt>Termín</dt><dd>17. 7. – 24. 7. 2027</dd></div>
      <div><dt>Kapacita</dt><dd>50 míst</dd></div>
      <div><dt>Cena</dt><dd><a href="#platba">{TABOR_CENA_TXT} Kč</a><small>platba do 31. 5. 2027</small></dd></div>
    </dl>
    <p class="misto"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg><span><b>Tábor Sluníčko</b> · <a href="{TABOR_MAPA}" target="_blank" rel="noopener">Samota 6, 357 01 Rotava</a></span></p>
    <p class="lead">Připravujeme další ročník našeho dětského tábora! Těšit se můžete na společně strávené dny plné her, zábavy, výletů, dobrodružství a nezapomenutelných zážitků.</p>
  </div>
  <div class="page-hero-img"><img src="assets/img/tabor.jpg" alt="Děti na táboře"></div>
</div></section>

<section data-line="left"><div class="wrap cards" style="grid-template-columns:1fr 1fr">
  <div class="card reveal">
    <div class="ico"><svg viewBox="0 0 24 24"><path d="M3 6h18v12H3zM3 7l9 6 9-6"/></svg></div>
    <h3>Přihlášky</h3>
    <p>Přihlášky na dětský tábor 2027 přijímáme od 1. listopadu 2026. Nejjednodušší je vyplnit online přihlášku přímo tady na webu.</p>
    <a class="more-link" href="#prihlaska">Vyplnit přihlášku online {ARROW}</a>
  </div>
  <div class="card reveal d1">
    <div class="ico"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M9.5 9.5a2.5 2.5 0 1 1 3.5 2.3c-.6.3-1 .9-1 1.6M12 17h.01"/></svg></div>
    <h3>Máte dotaz?</h3>
    <p>Pokud potřebujete více informací nebo se chcete na cokoliv zeptat, napište nám na {MAIL}. Každý dotaz rádi zodpovíme.</p>
    <p style="margin-top:10px;font-size:17px;color:var(--navy)">Těšíme se na společné léto! ☀️</p>
  </div>
</div></section>

<section class="bg-mist" data-line="right" id="prihlaska"><div class="wrap">
  <div class="center reveal" style="margin-bottom:clamp(30px,4vw,50px)">
    <span class="eyebrow">Online přihláška</span>
    <h2>Přihláška na tábor 2027</h2>
    <p class="lead">Termín 17.–24. 7. 2027 · Tábor Sluníčko, Samota 6, Rotava. Pole označená hvězdičkou jsou povinná.</p>
  </div>
  <form class="prihlaska reveal" name="prihlaska-tabor" method="POST" data-netlify="true" netlify-honeypot="bot-field" action="/detsky-tabor.html?odeslano=1#prihlaska" novalidate>
    <input type="hidden" name="form-name" value="prihlaska-tabor">
    <p hidden><label>Nevyplňujte: <input name="bot-field"></label></p>
    <input type="hidden" name="subject" value="Přihláška na tábor 2027">

    <fieldset>
      <legend><span>1</span>Údaje o dítěti</legend>
      <div class="f-grid">
        <label class="f">Jméno a příjmení *<input name="dite_jmeno" required autocomplete="off"></label>
        <label class="f">Datum narození *<input name="dite_narozeni" type="date" required></label>
        <label class="f wide">Adresa trvalého pobytu *<input name="dite_adresa" required autocomplete="street-address"></label>
        <label class="f">Zdravotní pojišťovna *<input name="dite_pojistovna" required placeholder="např. VZP (111)"></label>
        <div class="f"><span>Plavec / neplavec *</span><div class="choice"><label><input type="radio" name="plavec" value="Plavec" required><span>Plavec</span></label><label><input type="radio" name="plavec" value="Neplavec"><span>Neplavec</span></label></div></div>
      </div>
    </fieldset>

    <fieldset>
      <legend><span>2</span>Zákonný zástupce a kontakty</legend>
      <div class="f-grid">
        <label class="f wide">Jméno a příjmení zákonného zástupce *<input name="zastupce_jmeno" required autocomplete="name"></label>
        <label class="f">Telefon *<input name="zastupce_telefon" type="tel" required autocomplete="tel"></label>
        <label class="f">E-mail *<input name="email" type="email" required autocomplete="email"></label>
        <label class="f">Další kontakt pro naléhavé situace *<input name="dalsi_kontakt" required placeholder="jméno a vztah k dítěti"></label>
        <label class="f">Telefon další kontaktní osoby *<input name="dalsi_telefon" type="tel" required></label>
      </div>
    </fieldset>

    <fieldset>
      <legend><span>3</span>Informace důležité pro pobyt</legend>
      <div class="f-grid">
        <label class="f wide">Alergie, stravovací omezení, zdravotní či pohybová omezení<textarea name="alergie" rows="2"></textarea></label>
        <label class="f wide">Pravidelně užívané léky, dávkování a další důležité informace pro zdravotníka<textarea name="leky" rows="2"></textarea></label>
        <label class="f wide">Další potřeby dítěte, případně přání ohledně společného ubytování<textarea name="potreby" rows="2"></textarea></label>
      </div>
    </fieldset>

    <fieldset>
      <legend><span>4</span>Prohlášení zákonného zástupce</legend>
      <label class="check"><input type="checkbox" name="prohlaseni" value="Ano" required><span>Přihlašuji uvedené dítě na Tábor Sluníčko pořádaný Římskokatolickou farností Kraslice. Potvrzuji správnost uvedených údajů a zavazuji se bez zbytečného odkladu oznámit jejich změny, zejména změny zdravotního stavu a kontaktních údajů. Beru na vědomí, že součástí programu mohou být přiměřené pohybové, výletní a duchovní aktivity odpovídající charakteru farního tábora. *</span></label>
      <label class="check"><input type="checkbox" name="osobni_udaje" value="Ano" required><span>Beru na vědomí, že pořadatel zpracovává údaje potřebné k organizaci tábora, komunikaci se zákonnými zástupci a zajištění bezpečnosti účastníků. Podrobné informace najdete v dokumentu <a href="ochrana-osobnich-udaju.html#tabor" target="_blank" rel="noopener">Ochrana osobních údajů</a>. *</span></label>
      <div class="f" style="margin-top:14px"><span>Souhlas se zveřejněním fotografií a videí dítěte pro prezentaci tábora/farnosti *</span>
        <div class="choice"><label><input type="radio" name="foto_souhlas" value="Souhlasím" required><span>Souhlasím</span></label><label><input type="radio" name="foto_souhlas" value="Nesouhlasím"><span>Nesouhlasím</span></label></div>
        <small class="muted">Neudělení souhlasu nemá vliv na účast dítěte.</small></div>
    </fieldset>

    <div class="docs-notice">
      <p><b>Nezapomeňte na dokumenty.</b> Kromě online přihlášky je potřeba vyplnit, podepsat a poslat na {MAIL} také tyto dokumenty:</p>
      <div class="docs">{docs}</div>
    </div>

    <div class="f-submit">
      <button class="btn" type="submit">Odeslat přihlášku {ARROW}</button>
      <p class="form-note">Po odeslání přijde přihláška pořadatelům na {MAIL}.</p>
      <p class="form-ok" role="status" hidden>Děkujeme, přihláška byla odeslána! Brzy se vám ozveme. Nezapomeňte prosím poslat vyplněné dokumenty a uhradit platbu do 31. 5. 2027.</p>
      <p class="form-err" role="alert" hidden>Přihlášku se nepodařilo odeslat. Zkuste to prosím znovu, nebo ji pošlete e-mailem na {MAIL}.</p>
      <p class="form-invalid" role="alert" hidden>Vyplňte prosím všechna povinná pole označená hvězdičkou.</p>
    </div>
  </form>
</div></section>

<section data-line="end" id="platba"><div class="wrap give">
  <div class="reveal">
    <span class="eyebrow">Cena a platba</span>
    <h2>Cena tábora</h2>
    <div class="date-big">{TABOR_CENA_TXT} Kč</div>
    <p class="lead" style="margin-top:22px">Platbu prosím pošlete na bankovní účet farnosti <b>do 31. 5. 2027</b>.</p>
    <div class="cbox" style="margin-top:22px">
      <dl style="margin-top:0">
        <dt>Číslo účtu</dt><dd><b>860622379/0800</b> <button class="copy" type="button" data-copy="860622379/0800">Zkopírovat</button></dd>
        <dt>Částka</dt><dd>{TABOR_CENA_TXT} Kč</dd>
        <dt>Splatnost</dt><dd><b>do 31. 5. 2027</b></dd>
        <dt>Variabilní symbol</dt><dd>datum narození dítěte ve tvaru DDMMRRRR<br><span class="muted" style="font-size:15px">např. 15. 3. 2015 → 15032015</span></dd>
        <dt>Specifický symbol</dt><dd><b>1821</b> <button class="copy" type="button" data-copy="1821">Zkopírovat</button></dd>
        <dt>Zpráva pro příjemce</dt><dd>Tábor 2027 a jméno dítěte</dd>
      </dl>
    </div>
  </div>
  <div class="give-box reveal d1">
    <h3>Platba přes QR kód</h3>
    <p class="muted" style="font-size:15px;margin:0 auto 16px">Vyplňte údaje o dítěti a naskenujte kód v aplikaci své banky.</p>
    <div class="amounts"><input id="tabor-jmeno" style="width:min(100%,280px)" placeholder="jméno a příjmení dítěte" aria-label="Jméno a příjmení dítěte" autocomplete="off">
      <input id="tabor-narozeni" style="width:min(100%,280px)" inputmode="numeric" placeholder="datum narození, např. 15. 3. 2015" aria-label="Datum narození dítěte" autocomplete="off"></div>
    <div id="qr-tabor" class="qr" aria-label="QR kód pro platbu tábora" data-amount="{TABOR_CENA}" data-due="20270531" data-ss="1821"></div>
    <p class="acct">Tábor 2027 · {TABOR_CENA_TXT} Kč · <span id="tabor-vs">VS: datum narození</span> · SS 1821<strong>860622379/0800</strong></p>
  </div>
</div>
  <div class="church-spot" aria-hidden="true"></div>
</section>'''

# =====================================================================
# AKTUALITY
# =====================================================================
aktuality_body = f'''<section class="page-hero photo-hero" data-line="hero"><div class="wrap page-hero-grid">
  <div>
    <span class="eyebrow">Aktuality</span>
    <h1>Aktuality naší farnosti</h1>
    <p class="lead">Zde najdete nejnovější informace o dění v naší farnosti, pozvánky na bohoslužby, společná setkání, kulturní a duchovní akce i další důležité události.</p>
    <p>Sledujte, co se u nás chystá, a buďte součástí života našeho farního společenství. Těšíme se na společná setkání!</p>
    <div class="btns" data-do="2026-12-26"><a class="btn sun" href="#prihlaska-turnaj">Přihlásit družstvo na turnaj {ARROW}</a></div>
  </div>
  <div class="page-hero-img"><img src="assets/img/aktuality.jpg" alt="Kostel při západu slunce"></div>
</div></section>

<section class="bg-mist" data-line="end"><div class="wrap">
  <div class="sec-head reveal"><div><span class="eyebrow">Nadcházející události</span><h2>Co se chystá</h2></div>
    <div class="btns" style="margin:0"><a class="btn ghost" href="{FB}" target="_blank" rel="noopener">Facebook</a><a class="btn ghost" href="{IG}" target="_blank" rel="noopener">Instagram</a></div></div>
  <div class="akce-list full" data-akce><p class="empty">Načítám akce…</p></div>

  <!-- Přihláška na turnaj – sama se skryje po dni turnaje (main.js, data-do) -->
  <div id="prihlaska-turnaj" data-do="2026-12-26" data-prihlaska-akce="Turnaj ve stolním tenise" data-tlacitko="Přihlásit družstvo" hidden style="margin-top:clamp(50px,7vw,90px)">
  <div class="center reveal" style="margin-bottom:clamp(30px,4vw,50px)">
    <span class="eyebrow">Online přihláška</span>
    <h2>Přihláška družstva</h2>
    <p class="lead">Sobota 26. 12. 2026 · 14:00–17:00 · tělocvična, Obecní úřad a škola Jindřichovice. Družstvo má 3–5 hráčů. Pole označená hvězdičkou jsou povinná.</p>
  </div>
  <form class="prihlaska reveal" name="prihlaska-turnaj" method="POST" data-netlify="true" netlify-honeypot="bot-field" action="/aktuality.html?odeslano=1#prihlaska-turnaj" novalidate>
    <input type="hidden" name="form-name" value="prihlaska-turnaj">
    <p hidden><label>Nevyplňujte: <input name="bot-field"></label></p>
    <input type="hidden" name="subject" value="Přihláška na turnaj ve stolním tenise">

    <fieldset>
      <legend><span>1</span>Družstvo</legend>
      <div class="f-grid">
        <label class="f wide">Název družstva *<input name="druzstvo" required autocomplete="off" placeholder="např. Pinkáči z Kraslic"></label>
      </div>
    </fieldset>

    <fieldset>
      <legend><span>2</span>Hráči</legend>
      <p class="muted" style="font-size:15px;margin:-6px 0 14px">Vyplňte alespoň 3 hráče, tlačítkem můžete přidat až 5. Do hodnocení se počítají výsledky nejlepších tří.</p>
      <div class="hraci">
        <div class="f hrac"><span>1. hráč *</span><div class="hrac-row"><input name="hrac1" placeholder="jméno a příjmení" aria-label="1. hráč – jméno a příjmení" autocomplete="off" required><select name="hrac1_kategorie" aria-label="1. hráč – kategorie" required><option value="">kategorie…</option><option>Dítě do 14 let</option><option>Žena 15–99 let</option><option>Muž 15–99 let</option></select></div></div>
        <div class="f hrac"><span>2. hráč *</span><div class="hrac-row"><input name="hrac2" placeholder="jméno a příjmení" aria-label="2. hráč – jméno a příjmení" autocomplete="off" required><select name="hrac2_kategorie" aria-label="2. hráč – kategorie" required><option value="">kategorie…</option><option>Dítě do 14 let</option><option>Žena 15–99 let</option><option>Muž 15–99 let</option></select></div></div>
        <div class="f hrac"><span>3. hráč *</span><div class="hrac-row"><input name="hrac3" placeholder="jméno a příjmení" aria-label="3. hráč – jméno a příjmení" autocomplete="off" required><select name="hrac3_kategorie" aria-label="3. hráč – kategorie" required><option value="">kategorie…</option><option>Dítě do 14 let</option><option>Žena 15–99 let</option><option>Muž 15–99 let</option></select></div></div>
        <div class="f hrac" data-navic hidden><span>4. hráč</span><div class="hrac-row"><input name="hrac4" placeholder="jméno a příjmení" aria-label="4. hráč – jméno a příjmení" autocomplete="off"><select name="hrac4_kategorie" aria-label="4. hráč – kategorie"><option value="">kategorie…</option><option>Dítě do 14 let</option><option>Žena 15–99 let</option><option>Muž 15–99 let</option></select></div></div>
        <div class="f hrac" data-navic hidden><span>5. hráč</span><div class="hrac-row"><input name="hrac5" placeholder="jméno a příjmení" aria-label="5. hráč – jméno a příjmení" autocomplete="off"><select name="hrac5_kategorie" aria-label="5. hráč – kategorie"><option value="">kategorie…</option><option>Dítě do 14 let</option><option>Žena 15–99 let</option><option>Muž 15–99 let</option></select></div></div>
      </div>
      <div class="hraci-akce"><button type="button" class="btn ghost small" data-pridat-hrace>+ Přidat hráče</button><span class="muted" data-hraci-pocet>3 z 5 hráčů</span></div>
    </fieldset>

    <fieldset>
      <legend><span>3</span>Kontakt na kapitána družstva</legend>
      <div class="f-grid">
        <label class="f wide">Jméno a příjmení *<input name="kapitan" required autocomplete="name"></label>
        <label class="f">Telefon *<input name="telefon" type="tel" required autocomplete="tel"></label>
        <label class="f">E-mail *<input name="email" type="email" required autocomplete="email"></label>
        <label class="f wide">Poznámka<textarea name="poznamka" rows="2"></textarea></label>
      </div>
      <label class="check" style="margin-top:16px"><input type="checkbox" name="osobni_udaje" value="Ano" required><span>Beru na vědomí, že farnost použije uvedené údaje jen pro organizaci turnaje. Více v dokumentu <a href="ochrana-osobnich-udaju.html" target="_blank" rel="noopener">Ochrana osobních údajů</a>. *</span></label>
    </fieldset>

    <div class="f-submit">
      <button class="btn" type="submit">Přihlásit družstvo {ARROW}</button>
      <p class="form-note">Po odeslání přijde přihláška pořadatelům na <a href="mailto:farnost.kraslice@bip.cz">farnost.kraslice@bip.cz</a>.</p>
      <p class="form-ok" role="status" hidden>Děkujeme, přihláška družstva byla odeslána! Těšíme se na vás 26. 12. v Jindřichovicích.</p>
      <p class="form-err" role="alert" hidden>Přihlášku se nepodařilo odeslat. Zkuste to prosím znovu, nebo ji pošlete e-mailem na <a href="mailto:farnost.kraslice@bip.cz">farnost.kraslice@bip.cz</a>.</p>
      <p class="form-invalid" role="alert" hidden>Vyplňte prosím všechna povinná pole označená hvězdičkou.</p>
    </div>
  </form>
  </div>
</div>
  <div class="church-spot" aria-hidden="true"></div>
</section>'''

# =====================================================================
# POŘAD MĚSÍCE
# =====================================================================
porad_body = f'''<section class="page-hero photo-hero" data-line="hero"><div class="wrap page-hero-grid">
  <div>
    <span class="eyebrow">Pořad měsíce</span>
    <h1>Buďte stále v obraze</h1>
    <p class="lead">Přinášíme vám aktuální přehled bohoslužeb a dalších událostí v naší farnosti. Najdete zde informace o termínech, časech a místech konání.</p>
    <p>Srdečně vás zveme ke společným setkáním a modlitbě.</p>
  </div>
  <div class="page-hero-img"><img src="assets/img/porad.jpg" alt="Oltář se svící a Biblí"></div>
</div></section>

<section data-line="end"><div class="wrap">
  <div class="sec-head reveal"><div><span class="eyebrow">Farní ohlášky</span><h2 data-porad-nazev>{PORAD_NAZEV}</h2></div></div>
  <p class="porad-note" data-porad-note hidden></p>
  <div class="porad-filter" data-porad-filter role="group" aria-label="Vybrat místo"></div>
  <div class="porad-list" data-porad-list><p class="empty">Načítám pořad bohoslužeb…</p></div>
  <p class="porad-sign">Ohlášky připravuje <b>P. Bystrík Feranec</b>, administrátor farnosti · <a href="tel:+420720512641">+420 720 512 641</a> · <a href="mailto:feranec@bip.cz">feranec@bip.cz</a></p>
  <p class="center muted" style="margin:22px auto 0">Další akce najdete v <a href="aktuality.html">Aktualitách</a>.</p>
</div>
  <div class="church-spot" aria-hidden="true"></div>
</section>'''

# =====================================================================
# POUTĚ
# =====================================================================
poute_body = f'''<section class="page-hero photo-hero" data-line="hero"><div class="wrap page-hero-grid">
  <div>
    <span class="eyebrow">Poutě</span>
    <h1>Vydejte se s námi na pouť</h1>
    <p class="lead">Poutě patří k nejkrásnějším tradicím naší farnosti. Najdete zde termíny poutních slavností v kostelech na Kraslicku i společných poutí na poutní místa.</p>
    <p>Přijďte s námi putovat, modlit se a slavit. Každý je vítán.</p>
  </div>
  <div class="page-hero-img"><img src="assets/img/poute.jpg" alt="Poutníci na cestě ke kostelu na kopci"></div>
</div></section>

<section class="bg-mist" data-line="end"><div class="wrap">
  <div class="sec-head reveal"><div><span class="eyebrow">Termíny poutí</span><h2 data-poute-nazev>{POUTE_NAZEV}</h2></div></div>
  <p class="porad-note" data-poute-note hidden></p>
  <div class="porad-filter" data-poute-filter role="group" aria-label="Vybrat místo"></div>
  <div class="akce-list full" data-poute-list><p class="empty">Načítám poutě…</p></div>
  <p class="center muted" style="margin:22px auto 0">Pravidelné bohoslužby najdete v <a href="porad-mesice.html">Pořadu měsíce</a>, další akce v <a href="aktuality.html">Aktualitách</a>.</p>
</div>
  <div class="church-spot" aria-hidden="true"></div>
</section>'''

# =====================================================================
# PRÁVNÍ STRÁNKY
# =====================================================================
SPRAVCE = 'Římskokatolická farnost Kraslice, Kpt. Jaroše 321/2, 358 01 Kraslice, IČ 45374872'
osobni_body = f'''<section class="page-hero" data-line="hero"><div class="wrap">
  <span class="eyebrow">Právní informace</span>
  <h1>Ochrana osobních údajů</h1>
  <p class="lead">Jak zacházíme s údaji, které nám svěříte – zejména v přihlášce na dětský tábor.</p>
</div></section>

<section data-line="end"><div class="wrap legal">
  <h2>Kdo údaje zpracovává</h2>
  <p>Správcem osobních údajů je <b>{SPRAVCE}</b>. Kontakt: <a href="mailto:farnost.kraslice@bip.cz">farnost.kraslice@bip.cz</a>, <a href="tel:+420720512641">+420 720 512 641</a>.</p>

  <h2 id="tabor">Přihláška na dětský tábor</h2>
  <p><b>Jaké údaje:</b> jméno, datum narození, adresu a zdravotní pojišťovnu dítěte, zda je plavec, kontakty na zákonného zástupce a další osobu pro naléhavé situace a informace důležité pro pobyt (alergie, stravovací omezení, užívané léky a další potřeby dítěte).</p>
  <p><b>Proč:</b> abychom mohli tábor zorganizovat, komunikovat s rodiči a zajistit bezpečnost a zdraví dětí.</p>
  <p><b>Právní základ:</b> plnění přihlášky (čl. 6 odst. 1 písm. b) GDPR). Údaje o zdraví zpracováváme na základě výslovného souhlasu zákonného zástupce, který dává odesláním přihlášky (čl. 9 odst. 2 písm. a) GDPR), a k ochraně životně důležitých zájmů dítěte. Fotografie a videa zveřejňujeme jen se samostatným souhlasem, který můžete kdykoli odvolat.</p>
  <p><b>Jak dlouho:</b> po dobu přípravy a konání tábora a jeho vyúčtování. Údaje o zdraví po skončení tábora smažeme, ostatní údaje nejpozději do jednoho roku, pokud nám zákon neukládá delší dobu (např. účetní doklady o platbě).</p>

  <h2>Platby a dary</h2>
  <p>Při platbě za tábor nebo daru na účet farnosti vidíme údaje, které nám pošle banka (jméno, číslo účtu, částku a zprávu). Používáme je k přiřazení platby a k vystavení potvrzení o daru. Uchováváme je po dobu stanovenou účetními a daňovými předpisy.</p>

  <h2>Když nám napíšete nebo zavoláte</h2>
  <p>Údaje z e-mailu nebo telefonu (jméno, kontakt, obsah zprávy) používáme jen k vyřízení vašeho dotazu nebo duchovní služby, o kterou žádáte.</p>

  <h2>Komu údaje předáváme</h2>
  <p>Údaje neprodáváme ani nepoužíváme k reklamě. Pracují s nimi jen pověření lidé z farnosti a vedoucí tábora a naši techničtí dodavatelé: hosting webu a formulářů <b>Netlify, Inc.</b> (USA, na základě standardních smluvních doložek EU) a e-mailová služba <b>Google</b> (schránka tábora detskytaborslunicko@gmail.com).</p>

  <h2>Zabezpečení</h2>
  <p>Web běží výhradně přes zabezpečené připojení (HTTPS), přihlášky se odesílají šifrovaně a mají k nim přístup jen pověření správci. Web nepoužívá sledovací nástroje a do vašeho prohlížeče si nic neukládá.</p>

  <h2>Vaše práva</h2>
  <p>Máte právo na přístup ke svým údajům, jejich opravu nebo výmaz, omezení zpracování, přenositelnost, právo vznést námitku a odvolat souhlas. Stačí napsat na <a href="mailto:farnost.kraslice@bip.cz">farnost.kraslice@bip.cz</a>. Máte také právo podat stížnost u Úřadu pro ochranu osobních údajů (<a href="https://uoou.gov.cz" target="_blank" rel="noopener">uoou.gov.cz</a>).</p>
  <p class="muted">Platné od 22. 11. 2026</p>
</div>
  <div class="church-spot" aria-hidden="true"></div>
</section>'''

cookies_body = f'''<section class="page-hero" data-line="hero"><div class="wrap">
  <span class="eyebrow">Právní informace</span>
  <h1>Zásady cookies</h1>
  <p class="lead">Jaké soubory web farnostkraslice.cz ukládá do vašeho prohlížeče – a jaké ne.</p>
</div></section>

<section data-line="end"><div class="wrap legal">
  <h2>Co jsou cookies</h2>
  <p>Cookies jsou malé soubory, které si web může uložit do vašeho prohlížeče. Používají se například k zapamatování nastavení nebo k měření návštěvnosti.</p>
  <h2>Jaké cookies používáme</h2>
  <p><b>Žádné sledovací.</b> Web farnostkraslice.cz nepoužívá analytické, sledovací ani reklamní cookies, neměří vaše chování a nepředává o vás údaje reklamním sítím. Proto se vás ani neptáme na souhlas.</p>
  <p>Písma, obrázky i dokumenty načítáme z našeho vlastního webu. Na stránce Kontakty je vložená mapa od společnosti Google. Při zobrazení této stránky se mapa načte z Googlu, který může ukládat své soubory podle svých zásad ochrany soukromí. Web je hostován u služby Netlify, která kvůli bezpečnosti a ochraně před útoky zpracovává technické údaje o přístupu (např. IP adresu).</p>
  <h2>Administrace</h2>
  <p>Sekce <code>/admin</code> slouží jen správcům webu. Po přihlášení si ukládá technické údaje nezbytné pro přihlášení.</p>
  <h2>Jak cookies spravovat</h2>
  <p>Uložené údaje můžete kdykoli smazat v nastavení svého prohlížeče. Pokud bychom v budoucnu začali používat jiné než nezbytné cookies, vyžádáme si předem váš souhlas.</p>
  <p class="muted">Platné od 22. 11. 2026</p>
</div>
  <div class="church-spot" aria-hidden="true"></div>
</section>'''

# =====================================================================
# GALERIE (záložky Historie a Akce)
# =====================================================================
# Akce od nejnovější. Fotky v assets/img/galerie/: "x.jpg" (max. 1800 px) + zmenšenina "x-m.jpg" (výška 640 px).
# Položka fotky = (soubor, šířka, výška, popisek nebo "").
GALERIE_AKCE = [
    ("pingpong-2026", "Pingpongový turnaj", "Fotografie z konané akce · sobota 26. prosince 2026 · Jindřichovice", [
        ("pingpong-2026-1.jpg", 1800, 1350, "Společná fotografie na závěr turnaje"),
        ("pingpong-2026-2.jpg", 1350, 1800, "S putovním pohárem sv. Martina"),
        ("pingpong-2026-3.jpg", 1350, 1800, "Putovní pohár sv. Martina ve stolním tenise"),
        ("pingpong-2026-4.jpg", 1800, 1350, "Medaile pro vítěze"),
        ("pingpong-2026-5.jpg", 1600, 1200, "Diváci u stolu"),
        ("pingpong-2026-6.jpg", 1350, 1800, ""),
        ("pingpong-2026-7.jpg", 1350, 1800, ""),
        ("pingpong-2026-8.jpg", 1350, 1800, ""),
        ("pingpong-2026-9.jpg", 1350, 1800, "Předávání medailí"),
        ("pingpong-2026-10.jpg", 1350, 1800, ""),
        ("pingpong-2026-11.jpg", 1350, 1800, ""),
        ("pingpong-2026-12.jpg", 1350, 1800, ""),
        ("pingpong-2026-13.jpg", 1350, 1800, ""),
        ("pingpong-2026-14.jpg", 1350, 1800, ""),
        ("pingpong-2026-15.jpg", 1350, 1800, "Předávání medailí"),
        ("pingpong-2026-16.jpg", 1350, 1800, ""),
        ("pingpong-2026-17.jpg", 1350, 1800, ""),
        ("pingpong-2026-18.jpg", 1800, 1350, "Vánoční cukroví"),
        ("pingpong-2026-19.jpg", 1800, 1350, "Vánoční cukroví"),
        ("pingpong-2026-20.jpg", 1800, 1350, "Občerstvení pro hráče"),
    ]),
]

def galerie_akce(aid, nazev, podtitul, seznam):
    fotky = ""
    for soubor, w, h, popis in seznam:
        cap = f"<figcaption>{html.escape(popis)}</figcaption>" if popis else ""
        fotky += f'''
      <figure style="--r:{w / h:.3f}"><a href="assets/img/galerie/{soubor}" data-foto data-popis="{html.escape(popis, quote=True)}"><img src="assets/img/galerie/{soubor.replace(".jpg", "-m.jpg")}" width="{w}" height="{h}" loading="lazy" alt="{html.escape(f"{popis or 'Fotografie z akce'} – {nazev}", quote=True)}"></a>{cap}</figure>'''
    return f'''<div class="hf-kostel" id="akce-{aid}">
    <h2>{nazev}</h2><p class="hf-sub">{podtitul}</p>
    <div class="hf-fotky">{fotky}
    </div>
  </div>'''

galerie_body = f'''<section class="page-hero gal-hero" data-line="hero"><div class="wrap center">
  <span class="eyebrow">Galerie</span>
  <h1>Fotogalerie</h1>
  <div class="gal-tabs" role="tablist" aria-label="Fotogalerie">
    <button type="button" role="tab" id="tab-historie" aria-controls="panel-historie" aria-selected="true" data-galerie="historie">Historie</button>
    <button type="button" role="tab" id="tab-akce" aria-controls="panel-akce" aria-selected="false" tabindex="-1" data-galerie="akce">Akce</button>
  </div>
</div></section>
<section class="gal" data-line="end"><div class="wrap">
  <div id="panel-historie" role="tabpanel" aria-labelledby="tab-historie">
    <p class="center gal-uvod">Kostely na historických fotografiích z&nbsp;archivu Miloše Bechyně. Jejich příběhy najdete na stránce <a href="historie.html">Historie</a>.</p>
    {"".join(galerie_kostela(c) for c in _s_fotkami)}
  </div>
  <div id="panel-akce" role="tabpanel" aria-labelledby="tab-akce" hidden>
    {"".join(galerie_akce(*a) for a in GALERIE_AKCE)}
  </div>
</div>
  <div class="church-spot" aria-hidden="true"></div>
</section>
{FOTO_OKNO}'''

notfound_body = f'''<section class="page-hero" style="min-height:70vh"><div class="wrap center">
  <span class="eyebrow">Stránka se přesunula</span><h1 style="margin:0 auto">Přesměrováváme vás na nový web…</h1>
  <div class="btns" style="justify-content:center"><a class="btn" href="index.html">Zpět na úvod {ARROW}</a></div>
</div></section>'''

D = "Římskokatolická farnost Kraslice – společenství věřících v Kraslicích a okolí: bohoslužby, aktuality, historie kostelů, dětský tábor a kontakty."
page("index.html", "uvod", "Římskokatolická farnost Kraslice", D, index_body, line=False)
page("o-nas.html", "onas", "O nás – Římskokatolická farnost Kraslice", "Život v naší farnosti: duchovní správa, svátosti, společenství a podpora farnosti.", onas_body)
page("historie.html", "historie", "Historie – Římskokatolická farnost Kraslice", "Z farní kroniky: historie kostelů na Kraslicku – Kraslice, Jindřichovice, Oloví, Bublava, Stříbrná, Sněžná, Kostelní a Kámen, Krásná Lípa, Přebuz a Rotava.", historie_body)
page("kontakty.html", "kontakty", "Kontakty – Římskokatolická farnost Kraslice", "Kontakt na farnost Kraslice a duchovního správce P. Bystríka Ferance.", kontakty_body)
page("detsky-tabor.html", "tabor", "Dětský tábor – Římskokatolická farnost Kraslice", "Dětský tábor Sluníčko v Rotavě 17.–24. 7. 2027, kapacita 50 míst: cena, platba, přihlášky a dokumenty ke stažení.", tabor_body)
page("aktuality.html", "aktuality", "Aktuality – Římskokatolická farnost Kraslice", "Nadcházející akce a události farnosti Kraslice.", aktuality_body)
page("porad-mesice.html", "porad", "Pořad měsíce – Římskokatolická farnost Kraslice", "Aktuální pořad bohoslužeb a farní ohlášky.", porad_body)
page("poute.html", "poute", "Poutě – Římskokatolická farnost Kraslice", "Poutě a poutní slavnosti farnosti Kraslice: termíny, místa a program.", poute_body)
page("galerie.html", "galerie", "Galerie – Římskokatolická farnost Kraslice", "Fotogalerie farnosti Kraslice: historické fotografie kostelů a fotky z farních akcí.", galerie_body)
page("ochrana-osobnich-udaju.html", "", "Ochrana osobních údajů – Římskokatolická farnost Kraslice", "Jak farnost Kraslice zpracovává osobní údaje, zejména z přihlášky na dětský tábor.", osobni_body)
page("cookies.html", "", "Zásady cookies – Římskokatolická farnost Kraslice", "Web farnosti Kraslice nepoužívá sledovací cookies.", cookies_body)
page("404.html", "", "Stránka nenalezena – farnost Kraslice", D, notfound_body, line=False)
# 404: návštěvníka ze staré/neznámé adresy hned pošle na úvod (pojistka k pravidlu /* v _redirects)
_p = ROOT / "404.html"
_p.write_text(_p.read_text(encoding="utf-8").replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<meta http-equiv="refresh" content="0; url=/">\n<meta name="robots" content="noindex">', 1), encoding="utf-8")

# mapa webu pro vyhledávače + robots.txt + manifest
(ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"  <url><loc>{SITE}/{u}</loc></url>\n" for u in SITEMAP) + "</urlset>\n", encoding="utf-8")
(ROOT / "robots.txt").write_text(f"User-agent: *\nDisallow: /admin/\n\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8")
(ROOT / "site.webmanifest").write_text(_json.dumps({"name": "Římskokatolická farnost Kraslice", "short_name": "Farnost Kraslice",
    "icons": [{"src": "/assets/icon-192.png", "sizes": "192x192", "type": "image/png"}, {"src": "/assets/icon-512.png", "sizes": "512x512", "type": "image/png"}],
    "theme_color": "#E3EFFA", "background_color": "#FFFFFF", "display": "browser"}, ensure_ascii=False, indent=2), encoding="utf-8")

# favicon
(ROOT / "assets/favicon.svg").write_text(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-60 -110 1250 1250"><rect x="-60" y="-110" width="1250" height="1250" fill="#606E90"/><path fill="{LOGO}" fill-rule="evenodd" d="{CHURCH_D}{WINDOWS_D}"/></svg>', encoding="utf-8")
