# BRCHINA

Site open source de cooperação Brasil-China via comércio exterior e expedições de negócios. GPL-3.0. Resgatado do repositório original nomaderafa/BRCHINA (junho de 2026) e reconstruído aqui com escopo definido.

## Escopo (v1)

- Informativo primeiro, plataforma depois: cadastro e matchmaking de empresas entram na fase 2.
- Calendário de feiras e eventos pertinentes ao grupo: China continental, Taiwan, Macau e Hong Kong. Megaport não entra na lista de eventos de negócios (salvo o ângulo de membros da indústria musical).
- Espaço para divulgação das expedições anuais à Feira do Cantão (Canton Fair), organizadas por Rafaela Modesto, e da possibilidade de contratação de expedições privadas.
- Foco local: Salvador-BA e Camaçari. Inscrições abertas a todo o Brasil; as expedições partem de Salvador.
- Línguas: PT-BR primeiro, EN e 中文 a seguir, multilíngue desde o desenho, com espaço para as demais línguas BRICS.

## Notícias e newsletter (spec v4, dez 2026)

- Reportagem própria sobre cada evento ANTES de redirecionar ao site do evento: o detalhe do calendário traz o texto, embutido quando a fonte permite, com fallback ao site oficial (muitas feiras bloqueiam iframe).
- As reportagens alimentam uma aba de notícias no site. Em produção de conteúdo elas vivem como markdown em
  `content/noticias/*.md` (front-matter: titulo, evento, local, datas, fontes; `idioma: en-US` para versões em inglês) e o `tools/build_noticias.py`
  as compila em `content/noticias/index.json`. No protótipo, a aba busca o index.json (raw do GitHub, sem cache)
  e, em português, exibe título, resumo e corpo com a linha de fontes; sem rede ou em EN/中文, cai nas reportagens
  embutidas em `prototype/data.js` (EXTRA/ARTIGO).
- O `index.json` é regenerado automaticamente no GitHub: o workflow `.github/workflows/atualiza-index.yml`
  roda o `tools/build_noticias.py` a cada push que muda reportagens ou o build, e comita o index atualizado
  (autor github-actions[bot]). Localmente, o comando continua sendo `python3 tools/build_noticias.py`.
- Newsletter por e-mail, com inscrição no site, e site atualizado diariamente. Cobertura: China, Taiwan, Macau, Hong Kong e Brasil — Salvador, São Paulo, Recife, Brasília e Minas Gerais (onde há Institutos Confúcio, embaixadas, câmaras de comércio e concentrações de chineses, ex. Camaçari).
- A cada 6 e-mails, 1 menciona as expedições, com a chamada: "quer ir mas a barreira linguistica te assusta? se junte à expedição e seja acompanhado por tradutores chinesas e brasileiras".

## Arquitetura

Fase 1: site estático orientado a dados. O calendário vive em data/events.json e qualquer motor (Astro, Jekyll, Hugo) o renderiza, então o site cresce sem trocar de base.

Fase 2: plataforma (cadastro, matching) sobre backend FOSS quando a demanda existir; os mesmos dados migram, sem reescrita.

Infra da newsletter (formulário + base + autoresposta + envio) planejada na pilha gratuita Google Forms + Sheets + Apps Script, pendente de go-ahead.

## Estrutura

- `data/` — calendário e dados estruturados (esquema em data/README.md)
- `prototype/` — protótipo navegável do site (atual: v5, aba de notícias incluída, Megaport removido)
- `content/` — guias de comex e textos; `content/noticias/*.md` guarda as reportagens por evento
- `tools/` — ferramentas de build de conteúdo (build_noticias.py compila as reportagens em index.json)
- `.github/` — CI: workflow que regenera o index.json das notícias a cada push
- `expedicoes/` — páginas das expedições anuais à Feira do Cantão e da contratação de expedições privadas

## Licença

GPL-3.0 (arquivo LICENSE). Conteúdo textual dos guias segue a mesma licença, com atribuição mantida.
