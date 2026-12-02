# BRCHINA

Site open source de cooperação Brasil-China via comércio exterior e expedições de negócios. GPL-3.0. Resgatado do repositório original nomaderafa/BRCHINA (junho de 2026) e reconstruído aqui com escopo definido.

## Escopo (v1)

- Informativo primeiro, plataforma depois: cadastro e matchmaking de empresas entram na fase 2.
- Calendário de feiras e eventos pertinentes ao grupo: China continental, Taiwan, Macau e Hong Kong.
- Espaço para divulgação das expedições anuais à Feira do Cantão (Canton Fair), organizadas por Rafaela Modesto, e da possibilidade de contratação de expedições privadas.
- Foco local: Salvador-BA e Camaçari. Inscrições abertas a todo o Brasil; as expedições partem de Salvador.
- Línguas: PT-BR primeiro, EN e 中文 a seguir, multilíngue desde o desenho, com espaço para as demais línguas BRICS.

## Arquitetura

Fase 1: site estático orientado a dados. O calendário vive em data/events.json e qualquer motor (Astro, Jekyll, Hugo) o renderiza, então o site cresce sem trocar de base.

Fase 2: plataforma (cadastro, matching) sobre backend FOSS quando a demanda existir; os mesmos dados migram, sem reescrita.

## Estrutura

- `data/` — calendário e dados estruturados (esquema em data/README.md)
- `content/` — guias de comex e textos
- `expedicoes/` — páginas das expedições anuais à Feira do Cantão e da contratação de expedições privadas

## Licença

GPL-3.0 (arquivo LICENSE). Conteúdo textual dos guias segue a mesma licença, com atribuição mantida.
