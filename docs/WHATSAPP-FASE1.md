# WhatsApp Business, fase 1: resumo

Data: 2026-12-21. Textos completos e guia passo a passo: https://claude.ai/artifact/JNRpzbWVPLECrdowJeENv6
Vem da prioridade 1 do estudo de mercado de 2027. Nada no site foi alterado. Falta instalar no telemóvel da Susane.

## Configuração proposta

- **Mensagem de ausência:** "Enviar sempre", só para quem não está nos contactos. Um texto em 5 línguas (EN, PT, ES, FR, IT) que diz que a Susane deve estar em tour, pede data, hora, pessoas e hotel, e dá o link de `tours.html` em cada língua.
- **Mensagem de saudação:** desligada, para o cliente novo não receber duas mensagens.
- **Respostas rápidas:** 8 temas em 5 línguas, 40 no total (a app aceita 50). Atalho `<língua>-<tema>`: `precos`, `dados`, `reservar`, `recolha`, `cancelar`, `grupo`, `cruzeiro`, `seguimento`.
- **Etiquetas:** Novo, À espera do cliente, Reservado, Outro driver, Sem interesse.
- **PC do Bernardo:** dispositivo associado, para responder durante os tours.

## Regras usadas nos textos

- Preços, durações e 1 tuk por 5 pessoas: `supabase/functions/_shared/pricing.ts`. Se mudarem, atualizar também a mensagem de ausência e as respostas `precos` e `grupo`.
- Cancelamento: 48 h nas reservas do site; quem reservou numa plataforma segue as condições dela (a ficha do GetYourGuide diz 24 h).
- Recolha grátis em Lisboa, como na home. A página de contacto diz "sob consulta prévia": por confirmar com a Susane.
