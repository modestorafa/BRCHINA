#!/usr/bin/env python3
"""Verifica se as fontes citadas nas reportagens ainda respondem.

Lê o campo fontes: do front-matter de cada content/noticias/*.md, extrai os
domínios/URLs citados e testa cada um (HEAD com fallback GET), reportando o
status HTTP. Domínio sem protocolo é testado como https://dominio.

Uso: python3 tools/checar_fontes.py   (a partir da raiz do repo)

O que uma linha FALHA significa: nem sempre a fonte morreu — 403 e conexão
cortada costumam ser bloqueio de acesso automatizado (bot wall) de site grande
(Canton Fair e cia.), e erro de certificado pode ser do ambiente onde rodou.
Trate FALHA como sinal para conferir a fonte à mão, não como sentença.
"""
import glob, os, re, sys, urllib.error, urllib.request

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIR = os.path.join(RAIZ, "content", "noticias")
UA = {"User-Agent": "Mozilla/5.0 (compatible; BRCHINA-checar-fontes/1.0)"}
DOM = re.compile(r"(?:https?://)?([A-Za-z0-9](?:[A-Za-z0-9-]*\.)+[A-Za-z]{2,}(?:/[^\s,;)\"']*)?)")


def extrair(linha_fontes):
    vistos, urls = set(), []
    for m in DOM.finditer(linha_fontes):
        u = m.group(1)
        if not u.startswith("http"):
            u = "https://" + u
        if u not in vistos:
            vistos.add(u)
            urls.append(u)
    return urls


def checa(url):
    for metodo in ("HEAD", "GET"):
        try:
            req = urllib.request.Request(url, headers=UA, method=metodo)
            with urllib.request.urlopen(req, timeout=20) as r:
                return r.status
        except urllib.error.HTTPError as e:
            if metodo == "GET":
                return e.code
        except Exception as e:
            if metodo == "GET":
                return str(e)[:60]
    return "inacessivel"


def main():
    falhas = 0
    for caminho in sorted(glob.glob(os.path.join(DIR, "*.md"))):
        linha_fontes = ""
        with open(caminho, encoding="utf-8") as f:
            for linha in f:
                if linha.startswith("fontes:"):
                    linha_fontes = linha
                    break
        urls = extrair(linha_fontes)
        if not urls:
            print(f"SEM URL   {os.path.basename(caminho)}")
            continue
        for u in urls:
            r = checa(u)
            ok = r == 200
            falhas += 0 if ok else 1
            print(f"{'OK    ' if ok else 'FALHA '} {str(r):<46} {os.path.basename(caminho):<42} {u}")
    print(f"\nresumo: {falhas} fonte(s) com problema")
    sys.exit(1 if falhas else 0)


if __name__ == "__main__":
    main()
