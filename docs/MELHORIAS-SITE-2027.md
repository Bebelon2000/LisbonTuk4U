# Melhorias do site para vender mais (2026-12-29)

Comparação feita a 2026-12-29 com Eco Tuk Tours, tuktuktourlisbon.com, I Took a Tuk Tuk, Headout e o nosso próprio anúncio no GetYourGuide. Preços vistos nesse dia; podem mudar.

## O que os outros mostram

| Site | Preço | Cancelamento | Outros |
|---|---|---|---|
| Eco Tuk Tours | Belém 2 h desde 134 €; 1h30 desde 88 €; "desde 38,50 €" | não registado | até 6 pessoas; recolha no hotel paga à parte |
| tuktuktourlisbon.com | 1 h 90 €; 1h30 120 €; Belém 2 h 150 € | grátis até 24 h | até 6; recolha só nos tours de 3h30 e 4 h |
| I Took a Tuk Tuk | não registado | grátis até 24 h | prémios, avaliações e equipa logo no topo |
| Headout | 87,50 € | grátis até 24 h | reservar agora, pagar depois |
| GetYourGuide (o nosso anúncio) | desde 140 € por grupo | grátis até 24 h | reservar agora, pagar depois |
| **lisbontuk4u.com** | Belém 2 h 180 €; 1 h 120 € | **grátis até 48 h** | até 5; **recolha grátis em todos**; pagamento total na reserva |

Referência de checkout (Baymard): 7 a 8 campos é o ideal, a média é 14,88. <https://baymard.com/blog/cart-abandonment-rate>, <https://baymard.com/blog/reduce-cart-abandonment>

## Feito, por ordem de impacto

1. **Último passo da reserva:** de 14 para 9 campos (P01), com resumo e total no topo no telemóvel. O botão diz "Continuar para o pagamento" e explica a Stripe antes (P02).
2. **Voltar da Stripe sem pagar:** a reserva reabre na página e na língua certas, com os dados preenchidos (só nesse separador, até 60 minutos). Antes ia parar à home portuguesa, vazia. Se a hora já foi ocupada, avisa.
3. **Avaliações do Google** nas 40 páginas de tour, geradas por `tools/geo_enrich.py` a partir da home (P03), e logo a seguir aos tours na home.
4. **Preço por pessoa** ao lado do preço por grupo nas páginas de tour (para duas e para cinco pessoas).
5. **Sugestão de língua** no cabeçalho do telemóvel, para quem chega à língua errada.
6. **Frases que não eram verdade:** "sem compromisso" (há pagamento total), avaliações "sincronizadas automaticamente" (paradas desde setembro) e "resposta em minutos".
7. Home mais curta no telemóvel, contacto com botões de reserva e WhatsApp (P06), dias esgotados legíveis (P10).

Eventos novos no GA4: `checkout_redirect`, `checkout_resume`, `language_switch`. Comparar `checkout_redirect` com `purchase` mostra quantos desistem na Stripe.

## Por decidir (Bernardo e Susane)

1. **Cancelamento grátis até 24 h**, como no GetYourGuide e nos concorrentes. Hoje o nosso site é pior do que o nosso anúncio.
2. **Sinal em vez de pagamento total**, ou reservar agora e pagar depois.
3. **Preço para casais e tour curto**, onde estamos mais caros.

## Manutenção

- Para mudar as avaliações: editar a home de cada língua e correr `python tools/geo_enrich.py` e `python tools/build_cruise_page.py`.
- Uma avaliação está excluída das páginas de tour (`REV_SKIP`) até se confirmar que não é de família.
