// Worker da votação (votos.ge2gether.app): um arquivo por pessoa no R2, em votos/<enquete>/<id>.json
const ORIGENS = ["https://ge2gether.app", "https://www.ge2gether.app"];
const ENQUETES = { previa: 20 };

function cors(req) {
  const o = req.headers.get("Origin") || "";
  return {
    "Access-Control-Allow-Origin": ORIGENS.includes(o) || o.startsWith("http://localhost") ? o : ORIGENS[0],
    "Access-Control-Allow-Methods": "GET, PUT, OPTIONS",
    "Access-Control-Allow-Headers": "Content-Type",
    "Vary": "Origin",
  };
}
const json = (req, d, s = 200) =>
  new Response(JSON.stringify(d), { status: s, headers: { ...cors(req), "Content-Type": "application/json", "Cache-Control": "no-store" } });
const txt = (v, n) => String(v ?? "").replace(/[\u0000-\u001f]/g, " ").trim().slice(0, n);

export default {
  async fetch(req, env) {
    if (req.method === "OPTIONS") return new Response(null, { headers: cors(req) });
    const url = new URL(req.url);
    const m = url.pathname.match(/^\/api\/([a-z]+)$/);
    const enq = m && m[1];
    if (!enq || !ENQUETES[enq]) return json(req, { erro: "não encontrado" }, 404);
    const max = ENQUETES[enq];

    if (req.method === "GET") {
      const eu = url.searchParams.get("id") || "";
      const votos = [];
      let cursor;
      do {
        const l = await env.BUCKET.list({ prefix: `votos/${enq}/`, cursor, limit: 1000 });
        const lidos = await Promise.all(l.objects.map(async (o) => {
          const r = await env.BUCKET.get(o.key);
          if (!r) return null;
          const v = await r.json();
          const id = o.key.split("/").pop().replace(".json", "");
          return { nome: v.nome, picks: v.picks, nota: v.nota, at: v.at, eu: id === eu };
        }));
        votos.push(...lidos.filter(Boolean));
        cursor = l.truncated ? l.cursor : undefined;
      } while (cursor);
      votos.sort((a, b) => a.at - b.at);
      return json(req, { votos });
    }

    if (req.method === "PUT") {
      let d;
      try { d = await req.json(); } catch { return json(req, { erro: "json" }, 400); }
      const id = String(d.id || "");
      if (!/^[A-Za-z0-9]{16,64}$/.test(id)) return json(req, { erro: "id" }, 400);
      const picks = Array.isArray(d.picks) ? [...new Set(d.picks.map(Number))].filter((n) => Number.isInteger(n) && n >= 1 && n <= max).slice(0, 3) : [];
      const v = { nome: txt(d.nome, 40), picks, nota: txt(d.nota, 300), at: Date.now() };
      if (!v.nome) return json(req, { erro: "nome" }, 400);
      const key = `votos/${enq}/${id}.json`;
      if (!v.picks.length && !v.nota) await env.BUCKET.delete(key);
      else await env.BUCKET.put(key, JSON.stringify(v), { httpMetadata: { contentType: "application/json" } });
      return json(req, { ok: true });
    }
    return json(req, { erro: "método" }, 405);
  },
};
