"""Publica o Worker da votação em https://votos.ge2gether.app (votos guardados no R2).

Uso: python3 tools/publicar_votos.py [caminho do .env]
O .env padrão é o do projeto Bonecas com Malas (CLOUDFLARE_API_TOKEN, CLOUDFLARE_ACCOUNT_ID, CLOUDFLARE_ZONE_ID).
"""
import json
import sys
from pathlib import Path

import httpx

ENVF = Path(sys.argv[1] if len(sys.argv) > 1 else Path.home() / "Bonecas com Malas/.env")
ENV = dict(l.split("=", 1) for l in ENVF.read_text().splitlines() if "=" in l and not l.startswith("#"))
TOKEN, CONTA, ZONA = (ENV[k].strip() for k in ("CLOUDFLARE_API_TOKEN", "CLOUDFLARE_ACCOUNT_ID", "CLOUDFLARE_ZONE_ID"))
API, H = "https://api.cloudflare.com/client/v4", {"Authorization": f"Bearer {TOKEN}"}
BUCKET = SCRIPT = "g2g-votos"
HOST = "votos.ge2gether.app"


def ok(r, etapa):
    d = r.json()
    if not d.get("success"):
        sys.exit(f"ERRO em {etapa}: {json.dumps(d.get('errors'), ensure_ascii=False)}")
    return d["result"]


r = httpx.post(f"{API}/accounts/{CONTA}/r2/buckets", headers=H, json={"name": BUCKET})
if not r.json().get("success") and "already" not in r.text.lower():
    ok(r, "criar bucket")

meta = {"main_module": "worker.js", "compatibility_date": "2026-11-01",
        "bindings": [{"type": "r2_bucket", "name": "BUCKET", "bucket_name": BUCKET}]}
codigo = (Path(__file__).parent / "votos_worker.js").read_text()
ok(httpx.put(f"{API}/accounts/{CONTA}/workers/scripts/{SCRIPT}", headers=H, timeout=120,
             files={"metadata": (None, json.dumps(meta), "application/json"),
                    "worker.js": ("worker.js", codigo, "application/javascript+module")}), "publicar Worker")
ok(httpx.put(f"{API}/accounts/{CONTA}/workers/domains", headers=H,
             json={"hostname": HOST, "service": SCRIPT, "zone_id": ZONA, "environment": "production"}), "ligar domínio")
print(f"Pronto: https://{HOST}/api/previa")
