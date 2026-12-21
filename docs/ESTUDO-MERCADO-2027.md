# Estudo de mercado e plano para 2027 — resumo

Data: 2026-12-21. Documento completo: https://claude.ai/artifact/5acYoK4udJ7EH3nXczYArk
Só estudo: nada no código do site foi alterado.

## Onde estamos

- Melhor produto do nicho (Google 5,0, guia certificada, tuk elétrico privado, 5 línguas), mas 120+ avaliações contra 2.000 a 12.000 dos líderes nas OTAs.
- Preço: 180 € por tuk (2 h, até 5 pessoas). Concorrentes: 130 € por tuk (City Tuk, 1–4 pessoas) ou 64,50–80 € por pessoa (I Took a Tuk Tuk, Eco Tuk Tours, Eco Wheels). Para casais ficamos 15–30% acima; para 4–5 pessoas ficamos abaixo dos modelos por pessoa. Fonte: Viator a 2026-12-07, via vacationinportugal.com.
- Quase todos os concorrentes anunciam preço por pessoa e tours curtos de entrada (30 min a 14 €; Luzes de Natal 1 h a 28 €).
- Google Ads: CPA 163 € para um teto de 50 €; 56 contactos por medir.
- WhatsApp: perdem-se clientes quando a Susane está em tour e demora a responder.
- Regulação: 337 ruas proibidas desde 2025-04-01, ~250 lugares em 51 locais; rascunho (não confirmado) com teto de 500 veículos, horário 09:00–19:00 e fim da combustão a 2026-12-31.

## As duas falhas da reserva

1. Duração do à la carte deduzida do valor pago: com desconto ou preços novos bloqueia 5 h. **Continua a ser preciso corrigir** antes do XMAS15 e dos preços de 2027.
2. Checkout sem verificação do horário no servidor: deixa de ser problema com o reencaminhamento de tours a outros drivers; basta um aviso imediato à Susane.

## 5 prioridades para 2027

1. Responder no WhatsApp em < 1 min (automático) e < 30 min (pessoa), mesmo durante os tours.
2. Contar tudo: reservas de 2026 por mês e canal (ponto de partida em falta) e cada contacto do WhatsApp.
3. Avaliações: pedido em todos os tours, Google e OTAs, +8 por mês.
4. Mostrar também o preço por pessoa ("desde 36 €/pessoa, grupo de 5") e rever a subida de 2027 com a tabela dos concorrentes.
5. Nunca recusar uma reserva: o que não cabe na agenda passa a um driver parceiro com comissão.

## Automações por ordem de prioridade

1. WhatsApp Business (grátis): mensagem de ausência nos tours em 5 línguas com link de reserva, boas-vindas, respostas rápidas, etiquetas, catálogo, Bernardo como dispositivo associado.
2. Aviso imediato à Susane de cada reserva paga, com opção "passar a outro driver".
3. Medir contactos: "(ref. G)" / "(ref. IG)" na mensagem pré-escrita e folha de contactos.
4. E-mails ao cliente (confirmação, lembrete na véspera, pedido de avaliação) — precisa do domínio verificado no Resend.
5. Follow-up de orçamentos às 24 h e 72 h.
6. Agente de IA no WhatsApp (WhatsApp Business Platform via respond.io/Trengo/WATI) com disponibilidade e link Stripe, antes de abril. Permitido pela Meta desde 2026-01-15 por ser bot de reservas, não genérico. Custo PT: recebidas grátis, 1.000 respostas de serviço/mês grátis, depois ~0,014 €/msg.
7. Painel semanal único (Stripe, Supabase, Ads, contactos).
8. Reservas das OTAs a bloquear o calendário, só enquanto não houver drivers parceiros.

## Fase futura (não planeada em detalhe)

A. Formalizar o reencaminhamento (3–5 drivers de confiança, regra de comissão, registo de cada tour) → B. carteira de drivers com o padrão da marca → C. atribuição automática → D. app de drivers. Cada passo só avança quando o anterior funciona. A confirmar antes de B: faturação da comissão, RNAAT/agência, responsabilidade perante o cliente, efeito do regulamento nas licenças.
