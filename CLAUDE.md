# Web Římskokatolické farnosti Kraslice (farnostkraslice.cz)

Statický web bez build kroku na hostingu Netlify (projekt `farnost-web` v Netlify týmu **moera-cz**, adresa farnost-web.netlify.app). Zdroj je ve **veřejném** GitHub repozitáři `farnostkraslice/farnost-web` (veřejný kvůli limitu jednoho přispěvatele na soukromé repo v Netlify Free) (větev `main`), účet GitHub `farnostkraslice` (na tomto počítači vedle `moera-cz`, přepnout `gh auth switch --user farnostkraslice`). Majitelka komunikuje česky a není programátorka: vysvětlovat jednoduše a česky.

## Struktura
- Stránky (`index.html`, `o-nas.html`, `historie.html`, `kontakty.html`, `detsky-tabor.html`, `aktuality.html`, `porad-mesice.html`, `poute.html`, `404.html`) **generuje `tools/build.py`**. Texty měň tam a spusť `python3 tools/build.py`. HTML needituj ručně.
- Galerie (`galerie.html`): záložky Historie (stejná data `HISTORICKE_FOTKY` jako stránka Historie) a Akce (seznam akcí, fotky až po kliknutí; data `/api/data/galerie`, výchozí `content/galerie.json`, mění administrace → Galerie, fotky se nahrávají do Blobs ve dvou velikostech). Odkaz přímo na akce: `galerie.html#akce`.
- `style.css`, `main.js`: společný styl a skripty.
- Administrace `/admin` (vlastní stránka `admin/index.html`): přihlášení **jen heslem** z proměnné `ADMIN_PASSWORD` v Netlify (nastavuje ji majitelka sama, Claude heslo nikdy nevidí ani nezadává). API je `netlify/functions/api.mjs` (Functions v2 + Netlify Blobs: `obsah`, `soubory`, `historie`, `meta`), vzor je benefity formulář La Fresca. Žádný Decap ani Netlify Identity.
- Data akcí a pořadu (pořad bohoslužeb po dnech, ne PDF): `main.js` čte `/api/data/akce|porad|poute`, při 404 výchozí `content/akce.json`, `content/porad.json`, `content/poute.json`. Poutě (stránka `poute.html`, záložka Poutě v administraci) fungují stejně jako pořad: proběhlé se skryjí, filtr podle místa. Záložka Místa (`/api/data/mista`, výchozí `content/mista.json`): kostely s adresami, nabízejí se (datalist) u místa v aktualitách, ohláškách i poutích a doplní pole `adresa`; na webu je adresa odkaz do Google map. Adresy kostelů mimo Kraslice zatím jen obec (přesné nedohledány). Po prvním uložení v administraci platí jen data v Blobs.
- `_redirects`: přesměrování starých WordPress adres, na konci catch-all `/* → /`. Pracovní soubory (`tools/`, `netlify/`, `package.json`, návody) schované 404.
- Online přihláška na tábor: Netlify Forms `prihlaska-tabor`, upozornění na detskytaborslunicko@gmail.com.

## Vzhled a pravidla od majitelky
- Logo = kostelík (`CHURCH_D`, `WINDOWS_D` v build.py), barva #F8E9A4, okna průhledná. V záhlaví jen kostelík bez textu a bez podkladu.
- Písma: Adorage (nadpisy a název „Římskokatolická“, písmo z loga), Raleway (text).
- Světlá varianta barev (ne výrazná žluto-modrá). Záhlaví nahoře průhledné, po scrollu bílé.
- Úvodní stránka maximálně jednoduchá (původní fotka, název, verš, tlačítko O nás). Menu ve stejném pořadí jako na starém webu.
- Interaktivní prvek: na konci podstránek se díly kostelíka přikutálí a složí (`.church-spot`), pak zprava přiběhne modrý geometrický farář a vběhne do dveří ve věži. Během stránky se nic nekutálí.
- Ikony sítí v záhlaví plné, bez koleček. Formuláře malé a minimalistické. Google mapa na Kontaktech se načítá rovnou (majitelka nechce klik navíc).
- Tábor: 17.–24. 7. 2027, kapacita 50, cena 5 000 Kč (`TABOR_CENA`), splatnost 31. 5. 2027, VS = datum narození dítěte (DDMMRRRR), specifický symbol 1821 (`data-ss`).

## Doména a DNS
- farnostkraslice.cz u WEDOS (registrace i DNS, platí do 17. 2. 2027). Pro web: A @ → 75.2.60.5, www CNAME → farnost-web.netlify.app. MX, DKIM, TXT a `*`/`ftp` míří na WEDOS – neměnit (e-mail na doméně).
- Záloha starého WordPressu: `~/Desktop/farnost-kraslice/zaloha-stary-web-2026-11-22`.
