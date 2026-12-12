# Web Římskokatolické farnosti Kraslice

Statický web bez databáze. Stránky vyrábí skript `tools/build.py` (společná hlavička, patička a logo).

## Administrace (farnostkraslice.cz/admin)
Přihlášení **jen heslem** (bez GitHubu a bez e-mailu), stejně jako u formulářů a jídelních lístků. Upravuje se v ní:
- **Aktuality** – akce: název, datum, čas, místo, krátký popis, podrobnosti a plakát (nepovinný; nahraje se rovnou z počítače nebo telefonu, velké fotky se samy zmenší). Proběhlé akce se skryjí samy.
- **Pořad měsíce** – přehled bohoslužeb po dnech: nadpis, nepovinné oznámení a dny s bohoslužbami (čas, místo, událost, liturgický kalendář). Proběhlé dny se skryjí samy, návštěvníci si mohou vyfiltrovat místo. Tlačítko „Smazat proběhlé dny“ udělá pořádek.
- **Poutě** – stejný princip: nadpis, nepovinné oznámení a jednotlivé poutě (název, datum, čas, místo, popis a program, nepovinný plakát). Proběhlé poutě se skryjí samy, návštěvníci si mohou vyfiltrovat místo. Stránka je `poute.html` (v menu „Poutě“, fotka `assets/img/poute.jpg`).
- **Místa** – seznam kostelů a dalších míst s adresami. Při psaní místa u aktualit, ohlášek (Pořad měsíce) i poutí se nabízejí a po výběru se adresa vyplní sama (dá se i přepsat). Nové místo napsané ručně i s adresou se při uložení samo přidá do seznamu. Na webu je adresa odkazem do Google map.
Po kliknutí na **Uložit na web** se změny ukážou na webu hned (není potřeba nové nasazení).

**Heslo** si nastavuje majitelka sama: Netlify → projekt farnost-web → Project configuration → Environment variables → proměnná `ADMIN_PASSWORD`. Po změně hesla je potřeba Deploys → Trigger deploy, změnou se všichni odhlásí. Přihlášení vydrží 12 hodin; po 8 špatných pokusech se přihlášení na 15 minut zablokuje.

Technicky: funkce `netlify/functions/api.mjs` (Netlify Functions) ukládá data do Netlify Blobs (úložiště `obsah`, plakáty `soubory`, každá předchozí verze se schová do `historie`). Web čte `/api/data/akce`, `/api/data/porad` a `/api/data/poute` (a seznam míst `/api/data/mista`); když tam ještě nic uloženo není, použije výchozí `content/akce.json`, `content/porad.json` a `content/poute.json`, `content/mista.json`. Přihlášky na tábor chodí na detskytaborslunicko@gmail.com (Netlify → Forms → Notifications).

## Spuštění na Netlify (jednorázově)
Repozitář: https://github.com/farnostkraslice/farnost-web (veřejný, účet `farnostkraslice`). Projekt na Netlify: `farnost-web` v týmu moera-cz. Doména je u WEDOS a už je přepnutá (A → 75.2.60.5, www → CNAME farnost-web.netlify.app).
1. **Netlify účet:** app.netlify.com → Sign up → „Continue with GitHub“ účtem farnostkraslice.
2. **Web:** Add new site → Import an existing project → GitHub → `farnost-web`. Build command nechat prázdné, Publish directory `.` → Deploy.
3. **Přihláška na tábor:** Site configuration → Forms → Enable form detection, pak znovu nasadit (Deploys → Trigger deploy). Ve Forms → Form notifications → Add notification → Email → `detskytaborslunicko@gmail.com`, formulář `prihlaska-tabor`.
4. **Heslo do administrace:** Project configuration → Environment variables → Add a variable → `ADMIN_PASSWORD` (heslo zadá majitelka sama), pak Deploys → Trigger deploy.
5. **Doména:** Domain management → Add a domain → `farnostkraslice.cz`. U registrátora domény změnit jen záznamy pro web (A / CNAME) podle Netlify, záznamy pro e-mail (MX) nechat. HTTPS zapne Netlify sám.
6. Starý WordPress hosting nechat ještě pár týdnů, stáhnout zálohu a pak zrušit.

## Jak upravit
- **Texty stránek:** uprav v `tools/build.py` a spusť `python3 tools/build.py`. HTML soubory needituj ručně, další sestavení by úpravu přepsalo.
- **Akce (Aktuality) a Pořad měsíce:** v administraci. Uložená data jsou v Netlify Blobs; `content/*.json` jsou jen výchozí hodnoty, dokud se v administraci poprvé neuloží (pak už se jejich úprava na webu neprojeví).
- **Cena tábora:** v `tools/build.py` proměnná `TABOR_CENA` (teď 5000). Platí se na účet farnosti 860622379/0800, QR kód na stránce tábora se podle ceny vytvoří sám. Variabilní symbol je datum narození dítěte (DDMMRRRR), rodič ho napíše do políčka u QR kódu. Specifický symbol je pevný 1821 (`data-ss` v `tools/build.py`). Termín platby se neuvádí.
- **Online přihláška na tábor:** formulář `prihlaska-tabor` na stránce Dětský tábor (texty v `tools/build.py`). Odesílá se přes **Netlify Forms**, funguje tedy až na Netlify (v náhledu na počítači skončí chybou). V Netlify je potřeba v Forms → Form notifications nastavit e-mail **detskytaborslunicko@gmail.com**. Platba je splatná do 31. 5. 2027 (je i v QR kódu).
- **Dokumenty k táboru:** `assets/docs/`, seznam je v `tools/build.py` (proměnná `DOCS`). Na webu se nabízí jen v upozornění uvnitř online přihlášky (posudek, prohlášení, souhlas s fotkami). Papírová přihláška se neodkazuje, nahrazuje ji online formulář.

## Vzhled
- Barvy z vizuálního stylu: kostelík #F8E9A4, text #182347, žlutá #F8DF5A, modrá #B3D3EF a #E3EFFA, šedomodrá #4E5D6B.
- Písma: Adorage (název „Římskokatolická“ a nadpisy, písmo z loga) a Raleway (text), uložená přímo na webu v `assets/fonts/`.
- Kostelík z loga je v `tools/build.py` (proměnné `CHURCH_D` a `WINDOWS_D`). Okna jsou průhledná.

## Interaktivní prvek
Na konci každé podstránky (sekce s `data-line="end"`) se díly kostelíka přikutálí z okrajů a složí do loga. Kód je v `main.js`.
Kostelík má vlastní vyhrazené místo (`.church-spot`), takže ho nic nepřekrývá. Adresa s `?kostel=hotovo` ukáže kostelík rovnou složený.
Po složení přiběhne zprava modrý farář z geometrických tvarů, otevřou se před ním dveře ve věži a vběhne dovnitř (třída `.farar` ve `style.css`, funkce `playPriest` v `main.js`). Když se vyjede nahoru a znovu dolů, zopakuje se to.

## Právní stránky
`ochrana-osobnich-udaju.html` a `cookies.html` (texty v `tools/build.py`, odkazy v patičce spolu s „© 2026 Římskokatolická farnost Kraslice. Všechna práva vyhrazena.“). Web nepoužívá sledovací cookies, proto nemá lištu se souhlasem. Doby uchování údajů z přihlášky jsou navržené – farnost by je měla potvrdit.

## Přesměrování ze starého webu
Soubor `_redirects` (čte ho Netlify) posílá staré adresy z WordPressu (např. `/o-nas/`, `/historie-2/`, `/event/…`, staré PDF ve `/wp-content/uploads/…`) na nové stránky. Na konci je „záchranná síť“: každá jiná adresa, která na novém webu neexistuje, vede na úvodní stránku (proto se stránka 404 prakticky nezobrazí). Začne fungovat po nasazení na Netlify. Přesměrování z `www.` a z `http://` na `https://` zařídí Netlify sám po přidání domény.

## Spuštění na počítači
Ve složce farnost-kraslice spusť `python3 -m http.server 8732 --directory web` a otevři http://localhost:8732
