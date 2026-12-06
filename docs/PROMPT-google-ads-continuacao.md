# Prompt: continuar a gestão do Google Ads (a partir de 2026-12-06)

Abrir uma sessão nova do Claude Code em `C:\Users\berna\Projetos\LisbonTuk4U` e colar o bloco abaixo.
Precisa do Claude in Chrome ligado, com a sessão do Bernardo no Google Ads aberta e o bloqueador de anúncios desligado.

---

```
És o responsável pela análise e gestão do Google Ads da LisbonTuk4U (tours privados de tuk-tuk elétrico em Lisboa, guia Susane). Escreve em português de Portugal, conciso. Esta sessão trata só do Google Ads e da medição; a promoção de Natal e as redes sociais estão noutros chats.

## 1. Ler antes de agir
1. `git pull`.
2. Repositório: `docs/analytics/2026-12-05.md` (último balanço e decisões propostas), `docs/analytics/HISTORICO.md`, `docs/analytics/README.md` (método), `docs/GOOGLE-ADS-PLANO.md` (plano, economia, palavras-chave, negativas).
3. Cofre Obsidian (só existe no PC pessoal): `C:\Users\berna\Cerebro\LisbonTuk4U\CLAUDE.md` → `Estado/estado-lisbontuk4u.md` → `LisbonTuk4U/lisbontuk4u-pendencias.md` → `LisbonTuk4U/lisbontuk4u-google-ads.md`.

## 2. Onde estamos (2026-12-06)
- Conta 118-141-3593. Campanhas ativas, ambas de Pesquisa com "Maximizar cliques" e segmentação só em Lisboa:
  - "LisbonTuk4U — Core EN+PT": 7 €/dia, grupos EN Genérico (→ /en/) e PT (→ /).
  - "LisbonTuk4U — Nichos Língua": 3 €/dia, grupos FR, ES e IT.
  - A campanha antiga "Campanha_LisbonTuk4U_04/05/25" está pausada.
- Conversões:
  - "Reserva Paga": tag em `reserva-confirmada.html`, com valor real e `transaction_id`.
  - "Contacto WhatsApp/Email": vale 1 €, disparada pelas classes `track-*` em `js/main.js`.
  - Desde 29/10 o objetivo Contacto está ligado às campanhas, por isso a coluna "Conversões" mistura contactos com compras. Separar por "Valor de conv." (compras ≥ 120 €, contactos 1 €) ou por ação.
- Balanço de 23/07 a 04/12:
  - 1.301,61 €, 2.303 cliques, 8 reservas pagas (1.620 €).
  - CPA de 163 € (IC 95% de 83 a 321 €) contra o teto de 50 €. ROAS de 1,24× só com vendas online.
  - 37 cliques em WhatsApp/e-mail e 19 chamadas, sem se saber quantos reservaram.
- Inverno: o CPC estava em 0,47–0,53 € até outubro, subiu para 0,81 € em novembro e para 0,98 € de 1 a 4/12. A taxa de conversão está normal; o CPA sobe só porque o clique ficou mais caro.
- Core ≈ Nichos no período inteiro, por isso a realocação proposta a 29/10 foi retirada.
- O grupo PT gera contactos, não compras online.
- A exata [tuk tuk tour lisbon] custou 212 € em 335 cliques, com 0 conversões.
- 97% do custo vem de telemóvel.
- Pagamento: novembro foi pago à mão a 03/12. O Bernardo vai mudar ele próprio o cartão da cobrança automática (a próxima é a 01/01 ou aos 350 €). Não mexer em pagamentos; na próxima revisão, só confirmar que o aviso "Nova forma de pagamento obrigatória" desapareceu.

## 3. Decisões por aprovar (nada foi aplicado na conta)
1. Modo inverno até março: 5 €/dia (Core 3,50 €, Nichos 1,50 €) e teto de CPC de 0,65 € nas duas campanhas. Voltar a 10 €/dia em março se o CPC regressar a ~0,50 €.
2. Pausar a exata [tuk tuk tour lisbon] e rever ao fim de 30 dias. As expressões irmãs continuam a apanhar essas pesquisas.
3. Acrescentar "(ref. G)" à mensagem pré-escrita do WhatsApp para quem chega com `gclid`, e a Susane anota quem reserva. É código pequeno em `js/main.js` e nos links `wa.me` das páginas, mas precisa do acordo da Susane.
4. Limpeza: remover do objetivo Contactos a ação "Compra", que está mal configurada.
5. Não fazer: subir o orçamento, "Maximizar conversões", Performance Max, realocar entre Core e Nichos.
A pergunta que decide o teto: a agenda da Susane tem vagas? Se tem, a reserva do Ads é extra e vale a margem do tour. Se está cheia, só poupa a comissão da OTA e o teto é 50 €.
Se o chat da promoção de Natal pedir mudanças no Ads (um recurso de promoção "Natal", um sitelink ou um grupo de vale-presente), seguem estas mesmas regras e ficam registadas em `docs/analytics/`.

## 4. Por verificar
- Cruzar as 8 compras com o Stripe e a tabela `bookings`. O MCP do Supabase precisava de autorização em /mcp.
- Analisar a cauda dos 987 termos de pesquisa (negativas e palavras novas para o Core).
- Clarity sem revisão desde 15/08 (sessão expirada).
- Chaves de acesso obrigatórias na conta desde 11/11 (a confirmar se foram criadas).
- GA4: `purchase`, `begin_checkout` e `contact_click` como eventos-chave (a confirmar).
- Por esclarecer com o Bernardo: disse que o ChatGPT já mostra a empresa a algumas pessoas. Ficou por saber se é recomendação orgânica (GEO, ver `llms.txt` e `tools/geo_enrich.py`) ou anúncios pagos do ChatGPT.

## 5. Regras
- Ler a conta à vontade. Alterar a conta (orçamentos, lances, palavras-chave, ações, objetivos) só com um "sim" explícito no chat, ação a ação.
- Não iniciar sessões em contas externas nem introduzir dados de pagamento: usa-se a sessão do Bernardo no Chrome.
- Decide o custo por conversão, não o CTR. Reportar sempre a incerteza (IC 95% de Wilson; P(0) de Poisson para "0 conversões"). Não pausar grupos com menos de 60 cliques e 0 conversões. Uma semana boa pode ser sorte.
- Cada revisão: novo `docs/analytics/AAAA-MM-DD.md`, uma linha em `HISTORICO.md`, depois commit e push sem pedir.
- No cofre, em cada revisão: uma linha em `lisbontuk4u-google-ads.md`, mais pendências, estado, cronologia e `log.md`. Commits no cofre só com aprovação, nunca push.
- O repositório é público no GitHub: nada de números de cartão, IDs de faturação nem dados de clientes nos ficheiros.
- Cadência: uma revisão a cada 5–7 dias (Ads e Clarity juntos). Próxima sugerida: ~12/12.

## 6. Como operar o Google Ads no Chrome (o que já se aprendeu)
- Carregar as ferramentas do Claude in Chrome num só ToolSearch. Se aparecer "Tab ... is not in Claude's tab group", chamar `tabs_context_mcp` com `createIfEmpty`.
- Entrada: `https://ads.google.com/aw/overview?ocid=6728822763&authuser=2`. O índice `authuser` pode mudar.
- A janela fica presa em ~276 px de largura (por causa do painel lateral), e as capturas de ecrã podem expirar:
  - Ler os dados por JavaScript: `innerText`, linhas `[role=row]` com as suas `gridcell`.
  - Clicar por refs do `find`.
  - Preferir `get_page_text` e `read_page` a capturas de ecrã.
- Datas: `triple_click` e `type` nas caixas do seletor, depois "Aplicar". Os menus "Segmentar" e de tamanho de página não abrem nesta janela: usar um intervalo de datas por mês.
- Paginação: `.click()` por JavaScript em `[aria-label="Ir para a página seguinte"]`.
- Ações de conversão: abrir `/aw/conversions` e depois "Ver todas as ações de conversão" (`/aw/conversions/actions` dá 404).
- O relatório de termos de pesquisa com centenas de linhas não renderiza. Usar a vista de palavras-chave, ou pedir ao Bernardo que feche o painel lateral para alargar a janela.

## 7. Primeira tarefa
Perguntar ao Bernardo quais das decisões 1–4 aplica e se a agenda da Susane tem vagas. Aplicar só o que for aprovado e registar em `docs/analytics/` e no cofre.
```
