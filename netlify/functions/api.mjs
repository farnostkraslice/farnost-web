// Farnost Kraslice – data webu a administrace (Netlify Functions v2 + Netlify Blobs).
// Veřejné: GET  /api/data/akce | porad | poute | mista | galerie – aktuální obsah (404 = web použije content/*.json)
//          GET  /api/soubor/<klic>                 – nahraný plakát
// Admin:   POST /api/admin/login {heslo}           – heslo (proměnná ADMIN_PASSWORD) -> cookie
//          POST /api/admin/logout, GET /api/admin/check
//          PUT  /api/admin/data/… (stejné klíče) – uložit obsah (předchozí verze se uchovávají)
//          POST /api/admin/upload                  – nahrát obrázek (multipart, pole "soubor")
import { getStore } from "@netlify/blobs";
import { createHash, createHmac, randomUUID, timingSafeEqual } from "node:crypto";

export const config = { path: "/api/*" };

const MAX_JSON = 1024 * 1024;
const MAX_IMG = 6 * 1024 * 1024;
const IMG_TYPES = { "image/jpeg": "jpg", "image/png": "png", "image/webp": "webp" };
const SESSION_HOURS = 12;

const obsah = () => getStore({ name: "obsah", consistency: "strong" });
const historie = () => getStore({ name: "historie", consistency: "strong" });
const soubory = () => getStore({ name: "soubory", consistency: "strong" });
const meta = () => getStore({ name: "meta", consistency: "strong" });

const json = (data, status = 200, headers = {}) =>
  new Response(JSON.stringify(data), {
    status,
    headers: { "Content-Type": "application/json; charset=utf-8", "Cache-Control": "no-store", ...headers },
  });
const env = (k) => (globalThis.Netlify?.env?.get(k) ?? process.env[k] ?? "").trim();

/* ---------- přihlášení ---------- */
function secret() {
  const pw = env("ADMIN_PASSWORD");
  if (!pw) return null;
  return env("SESSION_SECRET") || createHash("sha256").update("farnost-kraslice|" + pw).digest("hex");
}
const b64 = (s) => Buffer.from(s).toString("base64url");
function sign(payload) {
  const body = b64(JSON.stringify(payload));
  return body + "." + createHmac("sha256", secret()).update(body).digest("base64url");
}
function verify(token) {
  const key = secret();
  if (!key || !token || !token.includes(".")) return false;
  const [body, sig] = token.split(".");
  const good = createHmac("sha256", key).update(body).digest("base64url");
  if (sig.length !== good.length || !timingSafeEqual(Buffer.from(sig), Buffer.from(good))) return false;
  try { return JSON.parse(Buffer.from(body, "base64url").toString()).exp > Date.now(); } catch { return false; }
}
const cookieOf = (req) => (req.headers.get("cookie") || "").split(/;\s*/).find((c) => c.startsWith("fk_admin="))?.slice(9);
const cookie = (val, maxAge) => `fk_admin=${val}; Path=/api/admin; HttpOnly; Secure; SameSite=Strict; Max-Age=${maxAge}`;
function samePw(a, b) {
  const x = createHash("sha256").update(a).digest(), y = createHash("sha256").update(b).digest();
  return timingSafeEqual(x, y);
}
// 8 špatných hesel za 15 minut zablokuje přihlášení na 15 minut
async function loginBlocked() {
  const s = (await meta().get("login", { type: "json" })) || { fails: [] };
  return s.fails.filter((t) => t > Date.now() - 15 * 60e3).length >= 8;
}
async function noteFail() {
  const m = meta();
  const s = (await m.get("login", { type: "json" })) || { fails: [] };
  s.fails = [...s.fails.filter((t) => t > Date.now() - 15 * 60e3), Date.now()];
  await m.setJSON("login", s);
}

/* ---------- kontrola dat ---------- */
const t = (v, max = 300) => String(v ?? "").replace(/[\u0000-\u0008\u000b\u000c\u000e-\u001f\u007f]/g, "").trim().slice(0, max);
const datum = (v) => (/^\d{4}-\d{2}-\d{2}$/.test(String(v || "")) ? String(v) : "");
const obrazek = (v) => { const s = t(v, 300); return /^\/(uploads|api\/soubor)\/[\w.\-\/]+$/.test(s) ? s : ""; };

function cistiAkce(d) {
  const akce = (Array.isArray(d?.akce) ? d.akce : []).slice(0, 200).map((a) => ({
    nazev: t(a.nazev, 200), datum: datum(a.datum), cas: t(a.cas, 60), misto: t(a.misto, 200), adresa: t(a.adresa, 200),
    perex: t(a.perex, 500), popis: t(a.popis, 8000), plakat: obrazek(a.plakat),
  })).filter((a) => a.nazev && a.datum);
  akce.forEach((a) => { if (!a.plakat) delete a.plakat; if (!a.adresa) delete a.adresa; });
  return { akce };
}
function cistiPorad(d) {
  const dny = (Array.isArray(d?.dny) ? d.dny : []).slice(0, 400).map((x) => ({
    datum: datum(x.datum), svatek: t(x.svatek, 200),
    bohosluzby: (Array.isArray(x.bohosluzby) ? x.bohosluzby : []).slice(0, 30)
      .map((b) => { const o = { cas: t(b.cas, 20), misto: t(b.misto, 120), udalost: t(b.udalost, 200) || "mše svatá", adresa: t(b.adresa, 200) }; if (!o.adresa) delete o.adresa; return o; })
      .filter((b) => b.cas || b.misto),
  })).filter((x) => x.datum && x.bohosluzby.length);
  return { nazev: t(d?.nazev, 200) || "Pořad bohoslužeb", poznamka: t(d?.poznamka, 2000), dny };
}

function cistiPoute(d) {
  const poute = (Array.isArray(d?.poute) ? d.poute : []).slice(0, 200).map((a) => ({
    nazev: t(a.nazev, 200), datum: datum(a.datum), cas: t(a.cas, 60), misto: t(a.misto, 200), adresa: t(a.adresa, 200),
    popis: t(a.popis, 8000), plakat: obrazek(a.plakat),
  })).filter((a) => a.nazev && a.datum);
  poute.forEach((a) => { if (!a.plakat) delete a.plakat; if (!a.adresa) delete a.adresa; });
  return { nazev: t(d?.nazev, 200) || "Poutě", poznamka: t(d?.poznamka, 2000), poute };
}
function cistiMista(d) {
  const mista = (Array.isArray(d?.mista) ? d.mista : []).slice(0, 300)
    .map((m) => ({ nazev: t(m.nazev, 120), adresa: t(m.adresa, 200) })).filter((m) => m.nazev);
  return { mista };
}
// fotka z galerie: nahraná v administraci (/api/soubor/…) nebo součást webu (/assets/img/galerie/…)
const fotka = (v) => { const s = t(v, 300); return /^\/(assets\/img\/galerie|api\/soubor)\/[\w.\-]+$/.test(s) ? s : ""; };
const rozmer = (v) => Math.min(20000, Math.max(0, Math.round(Number(v)) || 0));
function cistiGalerie(d) {
  const galerie = (Array.isArray(d?.galerie) ? d.galerie : []).slice(0, 300).map((a) => ({
    nazev: t(a.nazev, 200), datum: datum(a.datum), misto: t(a.misto, 200), popis: t(a.popis, 1000),
    fotky: (Array.isArray(a.fotky) ? a.fotky : []).slice(0, 200)
      .map((f) => ({ url: fotka(f.url), mala: fotka(f.mala), w: rozmer(f.w), h: rozmer(f.h), popis: t(f.popis, 200) })).filter((f) => f.url),
  })).filter((a) => a.nazev && a.datum);
  return { galerie };
}
const CISTI = { akce: cistiAkce, porad: cistiPorad, poute: cistiPoute, mista: cistiMista, galerie: cistiGalerie };

export default async (req) => {
  const url = new URL(req.url);
  const path = url.pathname.replace(/\/+$/, "");
  const m = req.method;

  // veřejná data
  let r = path.match(/^\/api\/data\/(akce|porad|poute|mista|galerie)$/);
  if (r && m === "GET") {
    const d = await obsah().get(r[1], { type: "json" });
    return d ? json(d) : json({ error: "Zatím nic uloženo." }, 404);
  }
  r = path.match(/^\/api\/soubor\/([\w.\-]+)$/);
  if (r && m === "GET") {
    const f = await soubory().getWithMetadata(r[1], { type: "arrayBuffer" });
    if (!f) return json({ error: "Soubor nenalezen." }, 404);
    return new Response(f.data, { headers: {
      "Content-Type": f.metadata?.type || "application/octet-stream",
      "Cache-Control": "public, max-age=31536000, immutable", "X-Content-Type-Options": "nosniff" } });
  }

  if (!path.startsWith("/api/admin/")) return json({ error: "Nenalezeno." }, 404);
  if (!secret()) return json({ error: "Administrace není nastavená: v Netlify chybí proměnná ADMIN_PASSWORD." }, 503);

  if (path === "/api/admin/login" && m === "POST") {
    if (await loginBlocked()) return json({ error: "Příliš mnoho pokusů. Zkuste to znovu za 15 minut." }, 429);
    let body = {};
    try { body = await req.json(); } catch {}
    if (!samePw(String(body.heslo || ""), env("ADMIN_PASSWORD"))) {
      await noteFail();
      await new Promise((res) => setTimeout(res, 700));
      return json({ error: "Nesprávné heslo." }, 401);
    }
    const token = sign({ exp: Date.now() + SESSION_HOURS * 3600e3 });
    return json({ ok: true }, 200, { "Set-Cookie": cookie(token, SESSION_HOURS * 3600) });
  }
  if (path === "/api/admin/logout" && m === "POST") return json({ ok: true }, 200, { "Set-Cookie": cookie("", 0) });

  if (!verify(cookieOf(req))) return json({ error: "Nejste přihlášená." }, 401);
  if (path === "/api/admin/check") return json({ ok: true });

  r = path.match(/^\/api\/admin\/data\/(akce|porad|poute|mista|galerie)$/);
  if (r && m === "PUT") {
    const raw = await req.text();
    if (raw.length > MAX_JSON) return json({ error: "Obsah je moc velký." }, 413);
    let d;
    try { d = JSON.parse(raw); } catch { return json({ error: "Data se nepodařilo přečíst." }, 400); }
    const cisto = CISTI[r[1]](d);
    const store = obsah();
    const pred = await store.get(r[1], { type: "json" });
    if (pred) await historie().setJSON(`${r[1]}/${new Date().toISOString()}`, pred); // pojistka: předchozí verze
    await store.setJSON(r[1], cisto);
    const back = await store.get(r[1], { type: "json" });
    if (JSON.stringify(back) !== JSON.stringify(cisto)) return json({ error: "Uložení se nepodařilo ověřit. Zkuste to znovu." }, 500);
    return json({ ok: true, data: cisto });
  }

  if (path === "/api/admin/upload" && m === "POST") {
    let fd;
    try { fd = await req.formData(); } catch { return json({ error: "Soubor se nepodařilo přečíst." }, 400); }
    const f = fd.get("soubor");
    if (!f || typeof f === "string") return json({ error: "Chybí soubor." }, 400);
    const ext = IMG_TYPES[f.type];
    if (!ext) return json({ error: "Nahrajte obrázek JPG, PNG nebo WEBP." }, 415);
    if (f.size > MAX_IMG) return json({ error: "Obrázek je větší než 6 MB." }, 413);
    const key = `${Date.now()}-${randomUUID().slice(0, 8)}.${ext}`;
    await soubory().set(key, await f.arrayBuffer(), { metadata: { type: f.type, name: t(f.name, 120) } });
    return json({ ok: true, url: `/api/soubor/${key}` });
  }

  return json({ error: "Nenalezeno." }, 404);
};
