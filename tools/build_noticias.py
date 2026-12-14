#!/usr/bin/env python3
"""Gera content/noticias/index.json a partir dos markdowns de reportagem.
A aba de notícias do protótipo busca este arquivo e exibe as reportagens
reais (em pt) no lugar dos textos de exemplo embutidos em data.js.
Uso: python3 tools/build_noticias.py  (a partir da raiz do repo)
"""
import json, os, re, glob, html, datetime

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIR = os.path.join(RAIZ, "content", "noticias")

# mapa evento (data/events.json) -> id do evento no protótipo (EV em prototype/data.js)
MAPA_EV = {
    "canton-fair-f1-2027": "canton-f1",
    "canton-fair-f2-2027": "canton-f2",
    "canton-fair-f3-2027": "canton-f3",
    "dg-taiwan-2027": "dg-taiwan",
    "hk-book-fair-2027": "hkbd",
    "mif-2027": "mif",
    "intertextile-shanghai-spring-2027": "intertextile-spring",
    "chic-2027-spring": "chic",
    "ciff-guangzhou-2027-fase1": "ciff-gz-f1",
    "cinte-techtextil-2027": "cinte-techtextil",
}

def parse_md(caminho):
    s = open(caminho, encoding="utf-8").read()
    m = re.match(r"^(?:---\s*\n)?(.*?)\n---\s*\n?(.*)$", s, re.S)
    if not m:
        raise SystemExit(f"front-matter ausente em {caminho}")
    fm, corpo = m.group(1), m.group(2).strip()
    meta = {}
    for linha in fm.splitlines():
        if ":" in linha:
            k, v = linha.split(":", 1)
            meta[k.strip()] = v.strip().strip('"')
    paras = [html.escape(p.strip()) for p in re.split(r"\n\s*\n", corpo) if p.strip()]
    return meta, paras

def main():
    reportagens = []
    for caminho in sorted(glob.glob(os.path.join(DIR, "*.md"))):
        meta, paras = parse_md(caminho)
        ev_raw = meta.get("evento", "").split("(")[0].strip()
        ev = MAPA_EV.get(ev_raw)
        if not ev:
            raise SystemExit(f"evento sem mapa para EV: {ev_raw!r} em {caminho}")
        reportagens.append({
            "arquivo": "content/noticias/" + os.path.basename(caminho),
            "evento": ev_raw,
            "ev": ev,
            "titulo": meta.get("titulo", ""),
            "local": meta.get("local", ""),
            "datas": meta.get("datas", ""),
            "fontes": meta.get("fontes", ""),
            "lang": {"pt-BR": "pt", "en-US": "en", "zh-CN": "zh"}.get(meta.get("idioma", "pt-BR"), "pt"),
            "resumo": paras[0] if paras else "",
            "corpo_html": "<br><br>".join(paras),
        })
    dados = {
        "gerado_em": datetime.date.today().isoformat(),
        "origem": "content/noticias/*.md (tools/build_noticias.py)",
        "reportagens": reportagens,
    }
    saida = os.path.join(DIR, "index.json")
    with open(saida, "w", encoding="utf-8") as f:
        json.dump(dados, f, ensure_ascii=False, separators=(",", ":"))
    print(f"{len(reportagens)} reportagens -> {saida} ({os.path.getsize(saida)} bytes)")
    for r in reportagens:
        print(f"  {r['ev']:<22} <- {os.path.basename(r['arquivo'])}")

if __name__ == "__main__":
    main()
