# Auditoria do site — UI, bugs e propostas (2026-12)

Sessão do Claude Code (Opus 5.5) de 2026-12-06 a 2026-12-07, a partir de `docs/PROMPT-auditoria-site-opus.md`.
Estado: **fases 1, 2 e 3 concluídas.**

- **Fase 2:** 17 bugs corrigidos e mais 1 correção num gerador, em 19 commits. Cada commit teve push e foi confirmado em `https://lisbontuk4u.com` com `?_cb=`.
- **Fase 3:** 11 propostas de UI, nenhuma aplicada. As maquetes antes/depois estão no artifact [Propostas UI LisbonTuk4U](https://claude.ai/artifact/6L6WQeqZZP3mwaEmBA6FDs). É privado: partilha-se a partir do claude.ai.
- **Decisões pendentes:** D1 a D6 (fim do documento).

## Como foi testado

- **Pré-visualização local e Playwright (Chromium), com scripts próprios:**
  - `python -m http.server 8123`;
  - 70 páginas (5 línguas, blog e confirmação) a 375 e 1280 px;
  - as 13 páginas principais também a 320, 414 e 768 px.
- **Fluxo de reserva completo nas 5 línguas:**
  - tours à la carte, Belém e Half Day, a 375 e 1280 px;
  - `create-checkout-session` **intercetado** no browser, por isso nunca chegou à Stripe;
  - contacto com `send-contact-message` intercetado, nos casos de sucesso e de erro;
  - nada foi publicado nem escrito na base de dados.
- **WebKit com perfil de iPhone 13**, como aproximação ao Safari iOS.
- **Fase 2:**
  - cada bug foi reproduzido com um script antes da correção e verificado com o mesmo script depois;
  - depois do push, o script correu de novo contra o site real.
- **Fase 3:** as maquetes são CSS e JS injetados nas páginas locais (375 × 812, DPR 2). O repositório não foi alterado. Script: `maquetes.py`, na pasta temporária da sessão.
- **Não testado:**
  - Safari num iPhone real;
  - LCP numa rede real (só local);
  - dados do Clarity e do GA4 (sem acesso nesta sessão).
- **Hits de teste no GA4:** a primeira passagem enviou ~170 pedidos a partir de `localhost` (`page_view`, `view_item`, `begin_checkout`, `add_payment_info`), com o consentimento recusado. Se aparecerem no GA4, filtrar por hostname `localhost`. As passagens seguintes bloquearam o GA4, o Ads e o Clarity.

## O que está bem (verificado)

- **Erros e links:** 0 erros de consola, 76 links internos e todas as âncoras `#` válidos. 0 recursos 404/5xx, exceto o `google-reviews` (502, causa conhecida).
- **SEO técnico:** `canonical`, `hreflang` e `x-default` coerentes e recíprocos nas 70 páginas. JSON-LD válido em todas.
- **Reserva nas 5 línguas:**
  - calendário e meses traduzidos;
  - o pedido leva os campos certos: tour, duração, data, hora, passageiros, recolha (`"Hotel or accommodation in Lisbon: Hotel Teste"`), país, `tourLanguage` e `lang`;
  - trocar a data depois de escolher a hora limpa a hora.
- **Seletor "Língua do tour":** está **ligado** desde `6892bab` e funciona ao toque. O prompt da auditoria dizia que estava desligado; essa nota está desatualizada.
- **Contacto nas 5 línguas:** validação nativa, mensagens de sucesso e erro traduzidas, corpo do pedido certo.
- **Galeria e lightbox:** setas, teclado, Escape, swipe e contador corretos.
- **WebKit/iPhone:**
  - o header esconde-se e volta;
  - o CTA fixo acompanha a barra do Safari;
  - os campos têm 16 px, por isso não há zoom ao focar.
- **`reserva-confirmada.html`:** traduzida por `?lang=`. A conversão `purchase` só dispara com sessão paga e tem deduplicação.

## Bugs encontrados (fase 1)

Gravidade: **B** = bloqueia reserva · **P** = prejudica conversão · **C** = cosmético / acessibilidade.
Nenhum bug bloqueia a reserva.

| # | Grav. | Onde | O que acontece → o que devia acontecer | Prova |
|---|---|---|---|---|
| 1 | P | Overlay de reserva, 5 línguas, 375 e 1280 | Mudar os passageiros (ou a duração, ou o mês) depois de abrir o último passo esconde o formulário e **apaga nome, apelido, e-mail, telefone, recolha e país**. Devia manter o passo aberto e os dados. | `pax_after_checkout`: `checkoutStillVisible=false`, `#bk-name=""`. Causa: `renderSteps()` refaz o `innerHTML` todo com o passo final em `display:none` (`js/main.js:1112`). |
| 2 | P | 40 páginas de tour + 10 do blog (todas as larguras); galeria no desktop | **Não há seletor de língua visível.** Só têm `#lang-dropdown`, que está `display:none` em todas as larguras (`index.css:2976` e `:3855`); não têm `.lang-selector-desktop` nem línguas no menu. Além disso, o dropdown escondido leva das tours PT à home da outra língua e dos cruzeiros EN/ES/IT/FR à página de Belém (herdado de `tools/build_cruise_page.py`). | `getComputedStyle(#lang-dropdown).display = none` a 375 e 1280; captura `tour_belem_1280_top.png`. |
| 3 | P | Quick picker (CTA do hero e CTA fixo da home), título e resumo do overlay, mensagem de WhatsApp; EN/ES/IT/FR | Nomes e durações em português: "Lisboa Autêntica", "Centro Histórico", "Lisboa Miradouros", "2 horas", "4 horas". Devia usar os nomes das páginas traduzidas ("Authentic Lisbon", "2 hours"…). | Quick picker FR: `Belém \| 2 horas \| €180 par groupe`; captura `quickpicker_fr.png`. Fonte: `TOUR_DATA.name/duration` só em PT. |
| 4 | P | Último passo da reserva, 5 línguas | A caixa "Concordo com os termos" tem **18×18 px** e o texto é um `<span>`: tocar no texto não marca a caixa. | `#bk-terms` 18×18; clique no texto → `checked=false`. |
| 5 | P | Home, 5 línguas, 768–~1000 px (iPad vertical, portáteis pequenos) | **Scroll horizontal**: a página tem 959 px de largura. A grelha de avaliações (`repeat(3, 1fr)`) não encolhe abaixo do nome mais comprido. | `scrollWidth=959` a 768, 820 e 900 px; elemento `.gr-card-name` "daniela del carlo gonçalves". |
| 6 | P | Home no desktop, 5 línguas | A página salta 24 px quando o JS acrescenta `has-promo` (`padding-top: 7.5rem`) depois da 1.ª pintura. CLS **0,30 em EN** ("fraco"), 0,04 em PT, até 0,10 em FR. | `PerformanceObserver` com o `main.js` a chegar 600 ms depois: deslocamento de 0,237 em `.hero-container` @706 ms. |
| 7 | P | Calendário de disponibilidade da home | Tocar num dia abre a escolha do tour, mas **a data não passa para a reserva**: o cliente escolhe-a outra vez. | Clique em 2026-12-09 → overlay sem `.calendar-day.selected`. |
| 8 | P | Erro ao iniciar o pagamento, EN/ES/IT/FR | A mensagem do servidor aparece tal como vem, em PT ("Tour inválido.", "Dados da reserva em falta."); se a resposta não for JSON (502/504), aparece texto técnico (`Unexpected token '<'…`). | `js/main.js:1451-1465`; mensagens em `create-checkout-session/index.ts`. |
| 9 | C | Overlay de reserva | Não é um diálogo acessível: sem `role="dialog"`/`aria-modal`, o foco fica na página de trás (o Tab vai para os cartões por trás), Escape não fecha. Botões ‹ › do calendário e − + dos passageiros sem `aria-label`; Nome, Apelido, Email, Telemóvel e País com `<label>` sem `for`. | `bookingOverlayA11y`: `focusInside=false`, Tab → `.td-related-card`. |
| 10 | C | Menu móvel, todas as páginas | Fechado, continua focável (`aria-hidden="true"` com 7–13 links): no desktop o Tab passa por 13 links invisíveis antes do botão do hero. Escape não fecha o menu. | Sequência de Tab na home EN; `drawerFocusableWhenClosed`. |
| 11 | C | Todo o site | Nenhuma regra `prefers-reduced-motion`: animações infinitas (`bestSellerPulse`, `liveDotPulse`), `scroll-behavior: smooth` e `scrollIntoView` suaves. | `grep` sem resultados em CSS, HTML e JS. |
| 12 | C | Páginas EN/ES/IT/FR | Textos de acessibilidade em PT: "Fechar Menu", "Abrir Menu", "Navegação Principal/Móvel" (about e contact), "Instagram/Facebook/WhatsApp da LisbonTuk4U" (~40 páginas), `alt="Guia certificada Susane"` (about), placeholders "Ex: Maria Silva" (contact). | Lista de `aria-label` por língua. |
| 13 | C | Calendário de disponibilidade; eyebrows e contadores | Contraste abaixo de AA: "Disponível" #12A77B sobre branco 3,07:1; rosa #C9327B sobre fundos claros 4,43–4,44:1 (mínimo 4,5). | Cálculo WCAG sobre `getComputedStyle`. |
| 14 | C | Overlay, banners, calendário, breadcrumbs | Alvos de toque < 44 px: fechar overlay 40×40, "Voltar" 36 de altura, botões de cookies 40, fechar banner 40, dias do calendário 38×38, breadcrumbs 21. | `getBoundingClientRect`. |
| 15 | C | Último passo da reserva | Ao abrir, o scroll deixa o título do passo e "Língua do tour" debaixo do cabeçalho fixo do overlay. | Captura `booking_en_belem_375_checkout.png`. |
| 16 | C | Home, about, contact, galeria (5 línguas) | Títulos saltam de H1 para H3. | Ordem dos títulos. |
| 17 | C | 20 páginas de tour EN/ES/IT/FR; `it/about.html` | Encontrado na fase 2. O resumo do itinerário dizia "Itinerário · N paragens" em português, e o h1 italiano do about também estava em português. | Texto das páginas. |

### Correções às medições da fase 1

- **Bug 5:** também havia scroll horizontal entre 300 e 344 px. O detector da fase 1 não testou essas larguras. O commit corrige as duas faixas.
- **Bug 6:** o CLS de 0,30 em EN estava inflacionado. Medido de novo, com só o `main.js` atrasado 1,5 s, o deslocamento é de 0,016. A causa era a mesma e foi corrigida. Com rede limitada (1,6 Mbps, 150 ms), o CLS da home ficou entre 0,002 e 0,047. O que sobra é a troca de fontes no título do hero.
- **Bug 15:** o título do último passo é "Finalizar Reserva" ("Complete Booking" em EN). A mensagem do commit `660f598` diz "Os seus dados" por engano. O commit já tinha push e não foi reescrito.

## Fase 2 — correções

Um commit por correção, cada um com push e confirmado no site real com `?_cb=`. Versões no fim: `index.css?v=4.21.0`, `js/main.js?v=3.25.0`, `tours/tour-detail.css?v=1.9.0`.

| Bug | Commit | O que mudou |
|---|---|---|
| 1 | `00be194` | Mudar os passageiros (ou a duração, ou o mês) no último passo já não apaga os dados nem fecha o passo. |
| 2 | `b65cf7a` | Seletor de língua visível nos tours, no blog e na galeria. Links corrigidos a partir do `hreflang`. `tools/build_cruise_page.py` reescreve os links copiados de Belém. |
| 3 | `e278720` | Nomes e durações dos tours na língua da página (quick picker, overlay, mensagem de WhatsApp). |
| 4 | `91d8db0` | Tocar no texto dos termos marca a caixa. |
| 5 | `ec974b6` | As avaliações já não alargam a página (300–344 px e 772–958 px). |
| 6 | `d33c560` | `has-promo` vem no HTML e o hero já não salta quando o `main.js` chega. |
| 6b | `3fdddbf` | Fechar o banner no X leva o header ao topo. |
| 7 | `d2b1634` | O dia tocado no calendário de disponibilidade chega à reserva. |
| 8 | `f2921d3` | O erro ao iniciar o pagamento aparece sempre traduzido e sem texto técnico. Só muda o browser; a Edge Function fica igual. |
| 9 | `0ae7e60` | O overlay de reserva passa a ser um diálogo acessível: `role="dialog"`, foco preso, Escape e rótulos. |
| 10 | `6317d9f` | O menu móvel fechado deixa de ser focável e o Escape fecha-o. |
| 11 | `f7c7c04` | O site respeita `prefers-reduced-motion`. |
| 12 | `9d19b13` | Textos de acessibilidade traduzidos nas páginas EN/ES/IT/FR. |
| 13 | `8892e81` | Contraste AA: `--color-accent-text` #BF2F75 e `--color-electric-text` #0B7D5B; estado `.avail-day--low` a #946C08. |
| 17 | `e02cb13` | Resumo do itinerário traduzido em 20 páginas de tour e h1 italiano do about corrigido. |
| 14 | `e295439` | Alvos de toque com pelo menos 44 px no telemóvel: overlay, banner, cookies, calendário, rodapé, breadcrumbs, FAQ e relacionados do blog. |
| 15 | `660f598` | `scroll-margin-top: 88px` em `.booking-step`: o título "Finalizar Reserva" já não fica debaixo do cabeçalho. |
| — | `c374448` | `tools/geo_enrich.py` deixa de baixar o `?v=` do `tour-detail.css`. Repunha a 1.8.0 em 35 páginas. |
| 16 | `ebe5b83` | Títulos do rodapé (70 ficheiros) e da banda USP passam de H3 a H2; o ponto de encontro do contacto também. O aspeto fica igual. |

Depois de cada alteração ao HTML dos tours, correr `tools/geo_enrich.py` e `tools/build_cruise_page.py` não muda mais nada (md5 do `git diff` igual).

### O que ficou de fora (não são bugs, ou ficam para decisão)

- **Dias do calendário de reserva:** ficam com ~42 px de largura a 360 px e ~36 px a 320 px. Sete colunas não cabem a 44 px nessas larguras. A altura é de 44 px.
- **Dias esgotados:** estão a 60% de opacidade, com contraste de 2,58:1. A WCAG não o exige a componentes inativos → proposta P10.
- **Breadcrumb do blog** (8 artigos PT/EN): fica debaixo do cabeçalho fixo e não se consegue tocar. O blog só carrega `index.css` → proposta P11 / D5.
- **Contacto:** no primeiro ecrã, o botão "Enviar Pedido" fica debaixo do CTA fixo. Com scroll fica visível, o que é normal.
- **Banda USP:** passa a largura abaixo de 320 px. Fica fora das larguras-alvo.
- **CLS do banner de consentimento (~0,06):** é intencional, porque o banner aparece por cima do conteúdo.
- **Foco depois de fechar o overlay:** quando o overlay foi aberto a partir do quick picker, o foco volta ao `body` e não ao botão.
- **Formatos FR e IT:** "€180" em vez de "180 €" em francês (em `fr/tours/belem.html` convivem 5 × "180 €" e 3 × "€180"), e meses com maiúscula em italiano → proposta P09.

## Fase 3 — propostas (não aplicadas)

Por ordem de impacto nas reservas. As maquetes, com capturas antes/depois a 375 px, estão no artifact [Propostas UI LisbonTuk4U](https://claude.ai/artifact/6L6WQeqZZP3mwaEmBA6FDs).

Esforço: **S** = até meio dia · **M** = 1 a 2 dias · **L** = vários dias (estimativas).

Eventos GA4 que já existem e servem de métrica:
- `view_item` (página de tour);
- `begin_checkout` (overlay aberto);
- `add_payment_info` (último passo);
- `purchase` (sessão paga);
- `contact_click` (com o `method`).

### P01 — Último passo com 9 campos em vez de 14 · M · risco médio

**Problema:**
- O passo onde se paga mede 1.563 px a 375 px.
- Abre com "Língua do tour" em 6 botões e duas filas.
- "País" é um campo à parte, depois da recolha e sem valor por omissão.
- O telemóvel é texto livre, com o exemplo "+1 555 000 0000".
- O total só aparece no resumo, por baixo do botão.

**Maqueta:**
- a língua passa a um seletor já preenchido com a língua da página;
- o país passa a indicativo ao lado do telemóvel;
- 14 → 9 campos, 1.563 → 1.426 px.

**Risco:**
- Mexe em `#booking-*`.
- O pedido tem de continuar a levar `country` (tirado do indicativo) e `tourLanguage`. A Edge Function não muda.

**Medir:**
- GA4: `add_payment_info` → `purchase`, 4 semanas antes e depois.
- Clarity: scroll e cliques mortos em `#booking-step-checkout`.

### P02 — Botão "Continuar para o pagamento" · S · risco baixo

**Problema:**
- O botão diz "CONFIRMAR RESERVA — €180".
- Nada avisa que a seguir vem a página de cartão da Stripe, nem que o valor é o total do grupo.
- A pista "falta segurança junto ao botão" confirma-se só em parte: a linha "Reserva segura · Cancelamento gratuito até 48h antes" já existe.

**Maqueta:** "Continue to payment — €180" e, por baixo, uma linha a explicar o pagamento na Stripe e o total do grupo.

**Risco:** só texto em `T.confirm` e `T.secure` nas 5 línguas.

**Medir:**
- GA4: hoje não há evento no clique do botão. Acrescentar um (ex.: `checkout_submit`) e medir clique → `purchase`.
- Clarity: tempo entre marcar os termos e clicar.

### P03 — Avaliações nas páginas de tour · M · risco baixo

**Problema:** as 40 páginas de tour não mostram estrelas, nota nem avaliações (0 ocorrências). Quem chega de anúncios ou do Google entra direto num tour.

**Maqueta:** "★★★★★ 5.0 on Google · +800 happy travellers" e 3 cartões da home numa fila horizontal, logo depois de `.td-quick-details`. Usa os números que a home já mostra.

**Como aplicar:**
- Bloco estático gerado pelo `tools/geo_enrich.py`.
- Sem `id` `#gr-*` duplicados.

**Medir:**
- GA4: `view_item` → `begin_checkout`.
- Clarity: % de sessões que chegam ao bloco.

### P04 — Home: avaliações logo a seguir aos tours, cartões compactos · M · risco médio

**Problema:**
- A home tem 10.247 px.
- Os 7 cartões ocupam 2.763 px, cada um com descrição e a mesma linha de garantia.
- As avaliações começam a 4.184 px, ou seja, 5,2 ecrãs.

**Maqueta:**
- avaliações a seguir aos tours, numa fila horizontal;
- cartões sem descrição nem garantia, com imagem 16:7;
- home 8.747 px, tours 1.940 px, avaliações a 3,6 ecrãs.

**Risco:** a descrição sai dos cartões, mas continua na página do tour.

**Medir:**
- GA4: `begin_checkout` por sessão na home.
- Clarity: scroll e % que vê `#reviews`.

### P05 — Língua visível no cabeçalho do telemóvel; `x-default` → /en/ · S · risco médio (SEO)

**Problema:**
- A 375 px, as línguas só aparecem dentro do menu.
- O `x-default` aponta para a home PT.

**Maqueta:** botão "🌐 EN ▾" de 44 px ao lado do menu, na home e nos tours.

**Risco:**
- O `x-default` é `hreflang` → D4.
- Confirmar que tudo cabe a 320 px.

**Medir:**
- GA4: sessões de países não lusófonos em páginas PT e um evento `language_switch`.
- Clarity: toques no botão.

### P06 — Contacto deixa de parecer uma reserva · S · risco baixo

**Problema:** o título "Reserve a sua Aventura" e o botão "Enviar Pedido" estão num formulário que só envia uma mensagem.

**Maqueta:**
- título "Fale com a Susane";
- botões "Ver tours e reservar online →" e "Falar no WhatsApp";
- o formulário passa a terminar em "Enviar mensagem".

**Risco:** o botão de WhatsApp tem de manter a classe `track-whatsapp-click`.

**Medir:** GA4 `begin_checkout` e `contact_click` vindos de /contact.

### P07 — Rodapé em duas colunas no telemóvel · S · risco baixo

**Problema:** o rodapé ocupa 1.817 px de uma página de tour com 5.697 px.

**Maqueta:**
- duas colunas;
- só o primeiro parágrafo de apresentação;
- plataformas numa linha;
- links a 44 px;
- 1.817 → 1.408 px.

**Risco:** só CSS. O link "Discovering Lisbon's History" sai do rodapé no telemóvel.

**Medir:** Clarity: os cliques no rodapé não devem baixar.

### P08 — Uma só fonte para rodapé, cabeçalho e CTA fixo · L · risco médio

**Problema:**
- O rodapé tem 5 variantes em PT e EN e 4 em ES, IT e FR.
- Os bugs 2, 12 e 16 obrigaram a editar 50, 43 e 70 ficheiros.

**Proposta:**
- Marcadores `<!-- partial:footer -->…<!-- /partial:footer -->` em cada página.
- Um `tools/sync_partials.py` que os reescreve a partir de `tools/partials/<bloco>.<língua>.html`, com o prefixo de caminho certo para cada profundidade.
- O HTML continua estático: sem JS, sem CLS e sem mudanças de SEO.
- Fica dentro de `tools/`, que o `.htaccess` já fecha.

**Risco:** a primeira corrida tem de reproduzir as variantes atuais sem nenhuma diferença.

**Medir:** ficheiros tocados por correção.

### P09 — Preço e data no formato de cada língua · S · risco baixo

**Problema:** em FR, "€180 par groupe"; em IT, "23 Dicembre 2026".

**Maqueta:** "180 € par groupe" e "23 dicembre 2026".

**Como aplicar:**
- Um formatador com `Intl.NumberFormat` e `Intl.DateTimeFormat` em `main.js`.
- Alinhar também o HTML estático FR.

**Risco:** só muda o formato; os valores dos 4 sítios dos preços ficam iguais.

### P10 — Dias esgotados legíveis · S · risco baixo

**Maqueta:**
- sem opacidade;
- fundo #F3F5F8 com borda tracejada;
- número riscado a #5B6B79 (5,03:1);
- estado a #9C2F14 (6,79:1);
- `aria-disabled`.

**Medir:** Clarity: toques em `.avail-day--full`.

### P11 — Breadcrumb tocável no blog · S · risco baixo

**Maqueta:**
- o breadcrumb passa para dentro do hero, a 76 px do topo, em branco;
- `elementFromPoint` passa a devolver o link (antes devolvia o cabeçalho).

**Medir:** GA4: navegação blog → tours.

## Decisões para o Bernardo (não aplicar sem "sim")

- **D1 — Recolha no hotel:** contact e about dizem "Ponto de encontro: Hard Rock Café" e "recolha no hotel **sob consulta prévia**". A home, a lista "incluído" e a reserva dizem "Pick-up no hotel" e "Recolha grátis". Qual é a regra?
- **D2 — Checkout sem verificação no servidor:**
  - `create-checkout-session` não confirma que a data e a hora ainda estão livres nem que não passaram; só o browser filtra.
  - Dois clientes podem pagar o mesmo horário.
  - A correção é na Edge Function e não foi publicada.
- **D3 — GetYourGuide 24 h vs site 48 h:** já está nas pendências.
- **D4 — `x-default` → `/en/` (P05):** mexe em `hreflang`. Recomendado.
- **D5 — Breadcrumb do blog (P11):** é quase um bug. Com "sim", aplica-se como as correções da fase 2.
- **D6 — Como unificar rodapé e cabeçalho (P08):** marcadores e script em `tools/` (recomendado), ou continuar a editar à mão.
- **Fechada — antiga D4 (bug 8):** feita em `f2921d3`; só mexe no browser.
