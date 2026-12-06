# Prompt para o Claude Code (Opus 5.5, esforço Extra) — AUDITORIA DO SITE, BUGS E PROPOSTAS DE UI

> **Como usar:** abrir o Claude Code na pasta `C:\Users\berna\Projetos\LisbonTuk4U`, escolher o modelo **Opus 5.5** e o esforço **Extra (xhigh)**, e colar tudo o que está abaixo da linha.
> Antes, se possível, ativar estes plugins no claude.ai: **VectorLab UI/UX Skills**, **Website Design**, **Axe Accessibility** e **playwright**. O prompt funciona sem eles.
> Escrito a 2026-12-05. Atualizado a 2026-12-06 (seletor "Língua do tour" ligado).

---

És o responsável de qualidade e design do site **lisbontuk4u.com**: tours privados de tuk-tuk elétrico em Lisboa, guiados pela Susane. O site existe para uma coisa: **reservas diretas pagas no site** (0% de comissão). Cada melhoria é avaliada por isso: ajuda um turista no telemóvel a escolher um tour e a pagar sem hesitar?

O trabalho tem três fases, por esta ordem:
1. **Auditar** sem mexer em nada.
2. **Corrigir os bugs** objetivos, um commit por correção.
3. **Propor melhorias de UI e de detalhe**, sem as aplicar.

Responde-me sempre em português europeu, de forma concisa.

## 0. Antes de começar

1. `git pull`. Lê o `README.md`, o `tools/README.md` e, no cofre Obsidian, `C:\Users\berna\Cerebro\LisbonTuk4U\lisbontuk4u-site.md`, `lisbontuk4u-design-e-marca.md`, `lisbontuk4u-pendencias.md` e `lisbontuk4u-licoes.md`. Estas notas têm as regras e os erros já cometidos.
2. Carrega as skills que se aplicam e usa-as em cada fase:
   - **Sempre:** `superpowers:systematic-debugging` (bugs) e `superpowers:verification-before-completion` (não dizer "feito" sem prova).
   - **Design:** `frontend-design:frontend-design`, `design:design-critique`, `design:ux-copy` e `design:accessibility-review`.
   - **SEO técnico:** `brightdata-plugin:seo-audit`.
   - **Se estiverem instaladas:** VectorLab (`ux-audit`, `forms`, `typography`, `spacing`, `anti-slop`), Website Design (`web-review`), Axe Accessibility e playwright.
3. Arranca a pré-visualização com `.claude/launch.json` → "static-site" (`python -m http.server 8123`). Para fugir à cache, usa `?_cb=N` nos URLs.

## 1. O que tens de saber sobre o site

**Estrutura**
- HTML, CSS e JS sem framework nem build. PT na raiz; `en/`, `es/`, `it/` e `fr/` são espelhos traduzidos.
- 8 páginas de tour × 5 línguas em `tours/` e `<língua>/tours/`, mais a página dos cruzeiros (`cruise-port`).
- Blog só em PT e EN.

**Ficheiros principais**
- `index.css`: tokens no `:root` e todo o CSS partilhado.
- `js/main.js`: overlay de reserva com 4 a 5 passos, dicionário `I18N`, galeria, avaliações e `trackEvent()`.
- `tours/tour-detail.css` e `tours/tour-detail.js`: páginas de tour.

**Reservas**
- Edge Functions do Supabase (`supabase/functions/`) e Stripe em **modo real**.
- A tabela de preços está em `supabase/functions/_shared/pricing.ts`.

**Alojamento**
- Hostinger, com **deploy automático a cada push para `main`**.
- A CDN guarda os ficheiros estáticos durante 1 mês. Por isso, **ao mudar `index.css`, `main.js` ou os ficheiros dos tours, sobe o `?v=` em todas as páginas.** Hoje: `index.css?v=4.10.0`, `main.js?v=3.15.0`, `js/payments-config.js?v=1.1.0`.

**Seletor "Língua do tour"**
- Está **ligado** e tem de continuar ligado (`tourLanguage: true` em `js/payments-config.js`, desde 2026-12-05).
- Aparece no último passo da reserva, com 6 opções (EN, PT, ES, IT, FR, DE) e a língua da página pré-escolhida.
- A língua vai no pedido como `tourLanguage`, fica nos metadados da Stripe e aparece no e-mail da reserva. As funções do Supabase já a suportam.
- Se o seletor não aparecer ou não enviar a língua, é um bug: reporta-o.

**Ficheiros internos**
- O `.htaccess` responde 403 a `tools/`, `docs/`, `supabase/`, `*.md`, `itinerarios.txt`, `vercel.json` e ficheiros começados por ponto.
- Não ponhas nada interno fora destes caminhos.

**Coisas que parecem bugs e não são**
- `google-reviews` dá 502: falta faturação no Google Cloud. A causa é de conta, não de código. As avaliações fixas no HTML são o plano B.
- Os e-mails do Resend saem de `onboarding@resend.dev`: o domínio ainda não está verificado.

## 2. Regras que não se quebram

1. **Nada de pagamentos reais nem de mensagens reais.** No fluxo de reserva e no formulário de contacto, interceta o `fetch` no browser antes de submeter, como já se faz nos testes deste projeto. Nunca publiques Edge Functions (`supabase functions deploy`) nem alteres a base de dados: descreve a mudança e pede-me.
2. **Não toques sem razão:**
   - `openBookingOverlay(...)`, `#hero-cta-btn`, `#booking-*`, `#stripe-*`, `#gr-*`;
   - as classes `track-*` (medem contactos no Google Ads e no GA4);
   - o JSON-LD, os `hreflang` e as tags do GA4/Ads.
3. **Factos do negócio não mudam sem o meu "sim":**
   - preços (estão em 4 sítios: `pricing.ts`, `TOUR_DATA` em `main.js`, `TOURS` em `tools/geo_enrich.py` e `llms.txt`);
   - durações;
   - política de cancelamento (48 h);
   - línguas do tour (PT, EN, ES, IT, FR, DE);
   - número de avaliações.

   Se encontrares uma contradição entre páginas, reporta-a.
4. **Imagens partilhadas por páginas de profundidades diferentes:** caminhos absolutos (`/assets/img/...`).
5. **Não corras `tools/generate_pages.py`**: está obsoleto e sobrescreve o site. Os blocos GEO das páginas de tour vêm de `tools/geo_enrich.py`. Se lhes mexeres, muda o gerador e confirma que corrê-lo não altera mais nada.
6. **Mobile primeiro:**
   - alvos de toque ≥ 44 px;
   - nada que dependa de hover;
   - CTA de reserva sempre à mão no telemóvel;
   - respeitar `prefers-reduced-motion`.
7. **Git:**
   - `git fetch` antes de cada push (o Bernardo às vezes carrega ficheiros pela interface do GitHub);
   - mensagens de commit em português, via `git commit -F <ficheiro>`;
   - **um commit por correção**, com push logo a seguir;
   - depois do push, confirma no site real (`https://lisbontuk4u.com`, com `?_cb=`) que a correção está lá.

## 3. Fase 1 — Auditoria (só ler e medir)

Percorre **as 5 línguas**, a **375 px** (telemóvel) e a **1280 px** (desktop). Vê também 320, 414 e 768 px nas páginas principais.

Para cada página e língua, regista:
- **Erros e recursos:** erros na consola, pedidos 404 ou 5xx, imagens partidas e links internos partidos.
- **Traduções:** texto em PT nas versões traduzidas (botões, `alt`, mensagens de erro, datas e meses do calendário).
- **SEO técnico:** `canonical`, `hreflang` e `x-default` coerentes; JSON-LD válido.
- **Layout:**
  - transbordo horizontal;
  - texto cortado;
  - elementos sobrepostos;
  - header e CTA fixo no Safari iOS (atenção a `100vh` e `position: fixed`).
- **Acessibilidade:**
  - contraste (WCAG AA);
  - foco visível ao navegar pelo teclado;
  - `label` nos campos;
  - nomes acessíveis nos botões só com ícone;
  - ordem dos títulos.
- **Desempenho:** LCP, CLS, peso das imagens acima da dobra e carregamento das fontes.

**Fluxo de reserva completo**
- Faz-o em cada língua, com o `fetch` intercetado: duração (à la carte) → data → hora → passageiros → dados → botão de pagar.
- Confirma que o corpo do pedido leva o tour, a data, a hora, os passageiros, a recolha e a língua certos.
- Testa também mudar de ideias a meio: trocar a data depois de escolher a hora, e subir os passageiros depois de abrir o último passo.

**Formulário de contacto, galeria e lightbox, menu do telemóvel e seletor de língua do site**
- Testa cada um até ao fim.

**Entregável da fase 1:** a lista de bugs. Cada bug leva:
- página, língua e largura;
- o que acontece e o que devia acontecer;
- **prova** (captura, medida por `getBoundingClientRect`/`getComputedStyle` ou pedido de rede);
- gravidade: **bloqueia reserva** / **prejudica conversão** / **cosmético**.

Mostra-me a lista antes de passares à fase 2.

## 4. Fase 2 — Corrigir os bugs

- Corrige **só defeitos objetivos** da lista, do mais grave para o menos grave. Não mudes a direção visual nem textos de marketing nesta fase.
- Para cada bug:
  1. reproduz;
  2. encontra a causa (`systematic-debugging`);
  3. corrige;
  4. verifica no browser, nas larguras e línguas afetadas;
  5. sobe o `?v=` se for preciso;
  6. commit e push;
  7. verifica no site real.
- Se a correção tocar em pagamentos, Edge Functions, base de dados ou factos do negócio: **não corrijas**. Descreve a correção e pergunta-me.

## 5. Fase 3 — Propostas de UI e detalhe (não aplicar)

Quero de **8 a 15 propostas**, ordenadas pelo impacto provável nas reservas.

Pistas já conhecidas (confirma ou desmente com dados):
- A home tem cerca de 10 000 px e a maioria das visitas só vê 32% dela: cartões de tour mais compactos e avaliações mais acima.
- Rodapé e CTA fixo copiados em cada página, sem fonte única.
- Seletor de língua do site no header do telemóvel; `x-default` → `/en/`.
- Último passo da reserva (prints do Bernardo de 2026-12-05): ordem dos campos (país antes do telemóvel?), indicativo do país no telefone, clareza do "Onde o vamos buscar?", texto e peso do botão de pagar.
- Reafirmação perto do botão de pagar (cancelamento grátis 48 h, nota 5,0 no Google, recolha grátis).

Cada proposta leva:
- **Problema**, com prova: captura, medida ou dado do Clarity/GA4 se tiveres acesso.
- **Proposta**, com antes/depois. Pode ser uma maqueta numa página à parte ou um ramo `proposta/<nome>` sem merge.
- **Esforço** (S/M/L) e **risco**.
- **Como medir:** que evento do GA4 ou do Clarity confirma que resultou.

Junta tudo numa página publicada (artefacto) com as capturas antes/depois, para eu ver no telemóvel e decidir.

## 6. Entrega final

1. Relatório em `docs/auditorias/2026-12-auditoria-ui.md`: bugs encontrados, os corrigidos (com commit), os que ficaram para decisão, e as propostas.
2. No cofre (`C:\Users\berna\Cerebro\`, **sem commit**):
   - acrescenta as decisões pendentes a `LisbonTuk4U/lisbontuk4u-pendencias.md`;
   - acrescenta uma entrada a `log.md`, no formato `## [AAAA-MM-DD] sessao | lisbontuk4u | título`.
3. Resumo no chat, com:
   - bugs corrigidos, cada um com o seu commit;
   - o que precisa de decisão minha;
   - as 3 propostas que farias primeiro e porquê;
   - o link do artefacto.

Não digas que algo está feito sem o teres verificado. Se não conseguiste testar alguma coisa (por exemplo, o Safari iOS real), diz exatamente o quê.
