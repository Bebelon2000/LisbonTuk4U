# Instagram @lisbontuk4u: pacote de arranque

**Data:** 2026-12-06. O que fazer já, tirado do [plano](REDES-SOCIAIS-PLANO.md) e do [estudo dos concorrentes](CONCORRENTES-INSTAGRAM.md). Simples de propósito: 4 formatos que se repetem, 2 publicações por semana, stories nos dias de tour.
Quem publica é o Bernardo ou a Susane: o Claude não entra na conta.

## 1. Perfil em 10 minutos (copiar e colar)

| Campo | Hoje | Passa a |
|---|---|---|
| Nome | vazio | `LisbonTuk4U \| Tuk tuk tours Lisbon` (o Instagram só deixa mudar o nome 2 vezes em 14 dias) |
| Foto | logótipo | a Susane no tuk (como no topo do site) |
| Bio | só em português | `Private electric tuk-tuk tours in Lisbon with Susane, certified guide 🌸 PT EN ES IT FR \| Hotel pickup \| 5.0★ on Google` (118 caracteres) |
| Links | site e Facebook | 1. "Book a tour": `https://lisbontuk4u.com/en/`  2. "Reservar": `https://lisbontuk4u.com/`  3. "WhatsApp Susane": `https://wa.me/351966697738?text=Ol%C3%A1%20%2F%20Hi%20Susane!%20(ref.%20IG)`  4. Facebook (fica) |
| Botões | a confirmar | WhatsApp, e-mail e telefone |

**Destaques** (capas prontas em `modelos/exemplos/destaque-*.png`):

| Capa | Nome no perfil | O que lá pôr |
|---|---|---|
| Tours | Tours & prices | um story por tour, com duração e preço (modelo `feed-tour`); "desde 120 € por tuk, até 5 pessoas" |
| Susane | Susane | quem é, as 5 línguas, a Susane ao volante |
| Reviews | Reviews | avaliações do Google (modelo `story-avaliacao`) e stories de clientes que nos marcaram |
| Pickup | Pickup & FAQ | o tuk à porta do hotel; recolha grátis em Lisboa e no terminal de cruzeiros; cancelamento grátis até 48 h |
| Lisboa | Lisbon | junta o que está hoje em "landscapes🌅" e "Lisbon" |

"Our Tuor" sai: o conteúdo passa para "Tours & prices".

**Fixados** (3, por esta ordem): o Reel do passeio (secção 4), um post de tour com preço e uma avaliação.

## 2. Os 4 formatos da casa

| Formato | Como | Duração | Quem | Vem de |
|---|---|---|---|---|
| **Uma frase** | clipe de telemóvel + uma frase numa caixa de texto + áudio em tendência | 5–15 s | a Susane filma, o Bernardo monta (Edits ou CapCut) | o Reel de 213 mil da @lisboabesttuk |
| **Curiosidade da Susane** | a Susane ao volante ou num miradouro conta uma curiosidade; título grande no início; legendas no ecrã | 20–40 s | a Susane (alguém segura o telemóvel) | @lost_in_world_tour |
| **📍 Lugar** | um sítio com o nome no ecrã e uma dica prática | Reel de 10 s ou carrossel | qualquer um | o Reel mais visto da @colourtriplisbon |
| **Clientes da semana** | o formato de hoje (selfie e história do grupo), agora com uma linha em inglês e **Collab** com o cliente | foto ou carrossel | a Susane | o que a conta já faz bem, e o Collab da @eco.tuktuk |

**Frases para o formato "Uma frase"** (só com imagens verdadeiras daquele momento):
- "POV: the tour starts at your hotel door 🌸"
- "Your guide speaks 5 languages. Which one is yours? 🇵🇹🇬🇧🇪🇸🇮🇹🇫🇷"
- "Lisbon, seen from a tuk-tuk with flowers"
- "Tell me you're in Lisbon without telling me" (com o elétrico 28)
- "Winter in Lisbon 😅" (só num dia de chuva ou vento a sério)
- "How many viewpoints fit in 3 hours?" (tour Lisboa Miradouros)

**Curiosidade da Susane, estrutura:** pergunta (3 s) → resposta em 2 ou 3 frases → "Follow for more Lisbon stories". A Susane escolhe o tema entre os sítios do percurso (Sé, Santa Luzia, Graça, Senhora do Monte, São Vicente, Panteão, Jerónimos…) e confirma os factos. Uma língua por vídeo, com legendas em inglês.

**Collab, como se faz:** ao publicar, "Identificar pessoas" > "Convidar colaborador" > o @ do cliente. Se ele aceitar, o post aparece também no perfil dele. Só com autorização, pedida no tour.

## 3. Legenda-modelo

```
[1 frase em inglês que puxa: o que se vê ou a pergunta]
[1–2 frases: onde é, o que a Susane conta]
Private tuk-tuk tours with Susane, hotel pickup included. Book: link in bio.

🇵🇹 [1–2 frases em português]. Fale com a Susane no WhatsApp (link na bio).

📍 [lugar]
#lisbon #lisboa #tuktuklisbon #lisbontravel #[lugar]
```

Factos para as legendas: tours e preços em `supabase/functions/_shared/pricing.ts` (120–360 € por tuk, até 5 pessoas); recolha grátis em Lisboa; cancelamento grátis até 48 h; Google 5,0 com 120+ avaliações.

## 4. As primeiras 6 semanas

Segunda e quinta. Em dezembro, as quintas são da campanha de Natal (materiais da outra sessão em `docs/marketing/`); as segundas são dos formatos da casa.

| Data | Formato | Material | No ecrã |
|---|---|---|---|
| seg 07/12 | Uma frase | **pronto**: `modelos/saida/reel-01-passeio-de-tuk.mp4` (26 s, fora do git): a Susane a subir com o tuk, ponto de vista com flores, elétrico 28, azulejo, Panteão | "Lisbon, seen from a tuk-tuk with flowers 🌸" |
| qui 10/12 | Natal | campanha de Natal | |
| seg 14/12 | Curiosidade da Susane n.º 1 | gravar (30 s) | a pergunta |
| qui 17/12 | Natal | campanha de Natal | |
| seg 21/12 | Avaliações (carrossel de 3) | `modelos/exemplos/feed-avaliacao.png` e mais 2 com o mesmo modelo | |
| qui 24/12 | Natal | campanha de Natal | |
| seg 28/12 | 📍 Lugar | clipe de 10 s nas Portas do Sol ou `modelos/exemplos/feed-postal.png` | "📍 Miradouro das Portas do Sol" |
| qui 31/12 | Clientes da semana | foto de um tour recente, com autorização e Collab | |
| seg 04/01 | Uma frase | clipe novo da Susane | uma das frases da secção 2 |
| qui 07/01 | Tour com preço | `modelos/exemplos/feed-tour.png` (Lisboa Miradouros, 240 €) | |
| seg 11/01 | Curiosidade da Susane n.º 2 | gravar | a pergunta |
| qui 14/01 | Dicas (carrossel) | modelo `feed-dica` + 3 fotos da galeria | |

## 5. Para a Susane: os planos a filmar

Telemóvel na vertical, 5 a 10 s cada, uns 10 por semana nos tours:
1. o tuk a chegar ao hotel (recolha);
2. ponto de vista pelas ruas, com as flores em primeiro plano;
3. o elétrico 28 a passar;
4. a vista de cada miradouro, 5 s com o telemóvel parado;
5. ela a explicar ou a rir (alguém filma);
6. clientes a reagir, só com autorização;
7. chuva, vento ou ruas vazias no inverno, com humor e sem encenar.

**Stories nos dias de tour** (3, menos de 10 minutos): a recolha, uma vista com o autocolante de localização, e os clientes (com autorização) ou uma sondagem. Partilhar sempre os stories em que os clientes nos marcam.

**Não fazer:** comprar seguidores; seguir contas só para ganhar seguidores; usar vídeos ou músicas de outros (só os áudios da biblioteca do Instagram); IA a acrescentar cenas, pessoas ou decorações.
