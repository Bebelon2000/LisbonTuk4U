# Plano de redes sociais: Instagram e Facebook @lisbontuk4u

**Data:** 2026-12-06. **Horizonte:** 90 dias, de 07/12/2026 a 07/03/2027.
**Quem faz:** o Bernardo prepara e agenda, a Susane grava stories e responde. O Claude não entra nas contas (Instagram, Meta, Google).
**Kit de modelos:** [`modelos/`](modelos/) (HTML/CSS → PNG, secção 9).
**Para começar já:** [INSTAGRAM-ARRANQUE.md](INSTAGRAM-ARRANQUE.md) (perfil, 4 formatos, primeiras 6 semanas). **Concorrentes:** [CONCORRENTES-INSTAGRAM.md](CONCORRENTES-INSTAGRAM.md).

## Resumo

- Objetivo: mais **reservas diretas e conversas de WhatsApp** vindas das redes. Seguidores e gostos não são o objetivo.
- A Susane é a marca: as pessoas reservam pela pessoa. Ela aparece em mais de um terço do conteúdo.
- O Instagram está parado desde 1 de agosto (secção 1). Ritmo que cabe na vida da Susane: **2 publicações por semana** preparadas pelo Bernardo de uma vez por mês, e stories dela nos dias de tour.
- Tudo o que leva ao site tem **UTM**; o WhatsApp leva "(ref. IG)". Assim sabe-se o que dá reservas.
- No fim de cada tour, a Susane **pede a avaliação no Google** com o QR que já está no tuk.
- Dezembro usa os materiais da campanha de Natal (outra sessão, também em `docs/marketing/`). Este plano é a base para depois do Natal.

## 1. Ponto de partida

**O que já se sabe:** Google 5,0 com 120+ avaliações; 81–93% das visitas ao site são no telemóvel; 61–70% dos turistas reservam a menos de 7 dias, muitos já em Lisboa; quem fala português prefere o WhatsApp; o Google Ads custa 163 € por reserva (teto: 50 €); dezembro a fevereiro é época baixa. O site liga para `instagram.com/lisbontuk4u` e `facebook.com/lisbontuk4u` no rodapé.

### Instagram visto a 2026-12-06 (perfil público)

| O que se vê | Leitura |
|---|---|
| **98 publicações, 372 seguidores, 348 a seguir** | conta pequena |
| Últimas publicações: 19/06, 01/07, 20/07 e **01/08/2026**; nada há 18 semanas | no verão, cerca de 2 por mês; depois parou. É o primeiro problema a resolver |
| Formato habitual: foto ou selfie da Susane com o grupo e uma legenda a contar a história desse grupo | é exatamente o pilar "a Susane visível": manter |
| Bio e legendas recentes só em português do Brasil ("em nosso TukTuk", "entre em contato"), com 4 hashtags genéricas (#tuktuk, #passeiotuktuk, #tuktuklovers, #tuktuklisbon) | a maioria dos turistas não lê português; faltam palavras que se pesquisam ("tuk tuk tour Lisbon", "private", "electric") |
| **10 Reels com 237 a 771 visualizações** (mediana ~470, ~5.000 no total) | cada Reel chega a mais gente do que os 372 seguidores: é o formato que traz gente nova, mas só 10 em 98 publicações |
| Sem nome de perfil (só o @); a foto de perfil é o logótipo | o nome conta na pesquisa do Instagram; as pessoas reservam pela Susane, não pelo logótipo |
| Links da bio: o site e a página do Facebook; sem WhatsApp | quem fala português prefere o WhatsApp |
| O link do site já leva `utm_source=ig&utm_medium=social&utm_content=link_in_bio` (o Instagram junta-o sozinho) | já há visitas da bio medidas no GA4 com a origem `ig` |
| Destaques: "landscapes🌅", "Lisbon", "Our Tuor" | "Tuor" tem um erro; faltam Tours, Susane e Avaliações |
| 3 publicações fixadas, duas delas de 2025 | trocar pelas 3 mais úteis (secção 5) |
| Existe uma conta no Threads | fica de fora deste plano |

As estatísticas internas (alcance, horários, público) e o Facebook não são públicos: vêm das capturas do Bernardo.

### Capturas que faltam (Bernardo, no telemóvel, 5 minutos)

| # | Onde | O que mostrar |
|---|---|---|
| 1 | Painel profissional > Estatísticas, últimos 90 dias | visualizações, contas alcançadas (seguidores e não seguidores), interações, toques no link, visitas ao perfil |
| 2 | Estatísticas > Seguidores | crescimento, principais cidades e países, idades, **horários mais ativos** |
| 3 | Estatísticas > Conteúdo com melhor desempenho | os 5 primeiros por visualizações, com o formato (Reel, carrossel, foto) |
| 4 | Facebook (Meta Business Suite) > Estatísticas | seguidores da Página, alcance de 90 dias, publicações recentes, recomendações |
| 5 | Central de Contas da Meta | se o Instagram partilha sozinho para o Facebook; quem é administrador (Susane, Bernardo) |

### Linha de base (preencher com as capturas)

| Métrica | Dia 0 | Dia 30 | Dia 60 | Dia 90 |
|---|---|---|---|---|
| Seguidores Instagram / Facebook | 372 / a confirmar | | | |
| Contas alcançadas (30 dias), % não seguidores | a confirmar | | | |
| Toques no link (30 dias) | a confirmar | | | |
| Sessões no site com origem `ig` ou `facebook` (GA4) | a confirmar no GA4 (o link da bio já leva UTM) | | | |
| Conversas de WhatsApp com "(ref. IG)" | 0 | | | |
| Avaliações novas no Google (mês) | a confirmar | | | |

## 2. Métricas

| Métrica | Onde se vê | Para quê |
|---|---|---|
| **Reservas e contactos vindos das redes** | GA4 > Aquisição de tráfego > "Origem/meio da sessão" = `ig / social` ou `facebook / social`, eventos `purchase` e `contact_click`; WhatsApp com "(ref. IG)"; a Susane pergunta "como nos conheceu?" | é a métrica que manda |
| Toques no link (bio e autocolantes) e visitas ao perfil | Estatísticas do Instagram | mostra se o conteúdo leva ao site |
| Alcance de não seguidores | Estatísticas, por Reel | é assim que turistas novos nos encontram |
| Partilhas e guardados por publicação | Estatísticas, por publicação | sinal de conteúdo útil (dicas guardam-se) |
| Avaliações novas no Google por mês | perfil do Google | mede o pedido no fim do tour |
| Seguidores | perfil | secundária |
| Gostos | perfil | vaidade, como o CTR no Google Ads: não decidir por eles |

- **Revisão:** 10 minutos por semana (Bernardo). Uma vez por mês, um resumo curto em `docs/analytics/redes-AAAA-MM.md`, sem dados de clientes.
- **Metas:** definem-se ao dia 30, com a linha de base. Meta de partida: ao dia 90, pelo menos 1 reserva direta por mês atribuída às redes (UTM, "(ref. IG)" ou resposta do cliente).

## 3. Pilares de conteúdo

| Pilar | Peso | Ideias | Modelo do kit |
|---|---|---|---|
| **A Susane visível** | 35% | uma curiosidade de Lisboa por semana contada por ela (Reel de 20–40 s, a falar para a câmara); "olá" nas 5 línguas que fala (PT, EN, ES, IT, FR); bastidores: carregar o tuk, pôr as flores, esperar no hotel | `story-foto`, Reels |
| **O tuk de azulejo com flores** | 20% | detalhes do tuk; recolha à porta do alojamento; elétrico e silencioso nas ruas de Alfama; "cabem 5" | `feed-postal`, `feed-tour` |
| **Lisboa e os miradouros** | 30% | carrosséis de dicas que se guardam (miradouros, pôr do sol, o que ver em 2 horas); um lugar por publicação, sempre com localização | `feed-dica`, `feed-postal` |
| **Avaliações reais** | 15% | avaliações do Google copiadas tal e qual (cortes marcados com "(…)"), com nome próprio e inicial; fotos de clientes partilhadas com autorização | `feed-avaliacao`, `story-avaliacao` |

- O tuk é branco, com painéis de azulejo azul e flores: descrevê-lo assim.
- Os factos (preços, durações, recolha, cancelamento de 48 h) vêm de `supabase/functions/_shared/pricing.ts` e do `llms.txt`. A ficha da GetYourGuide diz 24 h: não copiar de lá.

## 4. Ritmo realista

| Quando | O quê | Quem | Tempo |
|---|---|---|---|
| Uma vez por mês | preparar 8 publicações (4 Reels, 4 carrosséis ou fotos) com o kit e agendá-las no Meta Business Suite | Bernardo | ~2 h |
| Segunda-feira | Reel | agendado | 0 |
| Quinta-feira | carrossel ou foto (postal, dica, tour, avaliação) | agendado | 0 |
| Dias de tour | 3 a 5 stories (vista, tuk, Susane a explicar, clientes que autorizaram) | Susane | ~10 min |
| Dias sem tour | 1 story reaproveitada (avaliação, sondagem "já conhece este miradouro?") | agendado ou Susane | ~2 min |
| Todos os dias | responder a mensagens e comentários (máx. 24 h) | Susane | ~10 min |
| Facebook | partilha automática do Instagram (Central de Contas); responder ao Messenger | automático | 0 |

- Horário: o que as Estatísticas disserem ("horários mais ativos"). Até lá, entre as 18:00 e as 20:00 de Lisboa.
- A época baixa é a altura de gravar com calma: **10 clipes verticais novos por semana** durante os tours (5–10 s cada, telemóvel na vertical, em 4K).

## 5. Formatos e o arquivo de fotos

**Arquivo** (fora do git, nunca no repositório): `original_photos/galeria-tuk-tuk/`
- `Susane_fotos_tuk/`: 152 fotos e 2 vídeos verticais em baixa resolução (28 s e 12 s, ~480×850).
- `videos-Iphone17/`: 5 vídeos **verticais em 4K** (3,5 a 11 s, 36 s no total). São o melhor material para Reels.

**Reels a partir do arquivo (primeiro mês)**
1. "Um passeio de tuk-tuk em 30 segundos": os 5 clipes do iPhone 17 seguidos, com música da biblioteca do Instagram.
2. "Lisboa vista do tuk": 8 a 10 fotos de miradouros, 1,5 s cada, com zoom lento.
3. "Um Half Day pela ordem certa": fotos pela ordem do percurso (Sé, Santa Luzia, Portas do Sol, Graça, Senhora do Monte, São Vicente, Panteão).
4. "Conheça a Susane": o vídeo de 28 s, se a qualidade aguentar; senão, gravar de novo (30 s a falar para a câmara).
5. "O que dizem de nós": uma avaliação real escrita por cima de um clipe do tuk.
6. "Pôr do sol no Tejo" (foto `por-do-sol-tejo`): liga ao Tour das Luzes de Natal em dezembro.

**Regras**
- Montar no Edits (a app de vídeo do Instagram) ou no CapCut. Música só da biblioteca do Instagram.
- **IA só para retocar**: luz, cor, endireitar, recortar, ruído. Nunca acrescentar pessoas, decorações (por exemplo, luzes de Natal no tuk), céus ou lugares.
- **Caras de clientes só com autorização**, pedida no tour ("Posso partilhar esta foto no Instagram da LisbonTuk4U?"). Fotos com clientes não vão para o repositório.
- **Legendas:** inglês primeiro (a maioria dos turistas), português a seguir. Dois apelos: "Book: link in bio" e "Fale com a Susane no WhatsApp". De vez em quando, um Reel da Susane em ES, FR ou IT.
- O Instagram pesquisa por texto: pôr "tuk tuk tour Lisbon", "Lisboa" e o nome do lugar na legenda; 3 a 5 hashtags específicas; localização sempre.

### Perfil (semana 1)

Textos prontos a copiar em [INSTAGRAM-ARRANQUE.md](INSTAGRAM-ARRANQUE.md), secção 1.


- **Nome** (hoje vazio): `LisbonTuk4U | Tuk tuk tours Lisbon` (o campo "nome" conta na pesquisa).
- **Foto de perfil** (hoje é o logótipo): a Susane no tuk, como no topo do site.
- **Bio** (hoje só em português do Brasil): `Private electric tuk-tuk tours in Lisbon with Susane, certified guide 🌸 PT EN ES IT FR | Hotel pickup | 5.0★ on Google`
- **Links** (até 5; hoje: site e Facebook): "Book a tour" (`/en/`), "Reservar" (`/`), "WhatsApp Susane" (com "(ref. IG)"), Facebook.
- **Botões de contacto:** WhatsApp, e-mail e telefone.
- **Destaques:** Tours & prices, Susane, Reviews, Pickup & FAQ, Lisbon (capas no kit) e Natal em dezembro. "Our Tuor" sai.
- **Fixados:** trocar os de 2025 por um Reel de apresentação da Susane, um post de tour com preço e uma avaliação.
- **Facebook:** a mesma foto e descrição, link com `utm_source=facebook`, botão "Enviar mensagem" para o WhatsApp, cancelamento grátis até 48 h.

## 6. Ligação ao site com UTM

Regras: minúsculas e hífens; `utm_source` = `ig` (o mesmo que o Instagram já usa no link da bio) ou `facebook`; `utm_medium=social`; `utm_campaign` = `bio`, `story`, `reel`, `post`, ou o nome que a campanha de Natal usar; `utm_content` = `tema-aaaammdd`.

| Uso | Link |
|---|---|
| Bio, inglês | `https://lisbontuk4u.com/en/` (o Instagram junta sozinho `utm_source=ig&utm_medium=social&utm_content=link_in_bio`) |
| Bio, português | `https://lisbontuk4u.com/` (idem) |
| Autocolante de link num story sobre um tour | `https://lisbontuk4u.com/en/tours/miradouros.html?utm_source=ig&utm_medium=social&utm_campaign=story&utm_content=miradouros-20261210` |
| Facebook, botão e publicações | `https://lisbontuk4u.com/?utm_source=facebook&utm_medium=social&utm_campaign=pagina` |
| WhatsApp a partir do Instagram (PT) | `https://wa.me/351966697738?text=Ol%C3%A1%20Susane!%20Vi%20o%20Instagram%20(ref.%20IG)` |
| WhatsApp a partir do Instagram (EN) | `https://wa.me/351966697738?text=Hi%20Susane!%20I%20saw%20your%20Instagram%20(ref.%20IG)` |

- O browser do Instagram muitas vezes não diz de onde vem a visita: sem UTM, essas visitas aparecem como "direto".
- Depois do primeiro story com link, confirmar no GA4 que a visita aparece como `ig / social` com a `utm_campaign=story`.
- No GA4: Relatórios > Aquisição > Aquisição de tráfego, dimensão "Origem/meio da sessão", com os eventos `purchase` (reserva paga) e `contact_click`.

## 7. Pedido de avaliação no fim do tour

1. **Quando:** nos últimos 5 minutos, ainda no tuk, logo a seguir à foto do grupo.
2. **O que a Susane diz:**
   - PT: "Se gostaram, uma avaliação no Google ajuda-me imenso. Basta apontar a câmara aqui."
   - EN: "If you enjoyed it, a Google review helps me a lot. Just point your camera here."
   - ES: "Si les ha gustado, una reseña en Google me ayuda muchísimo. Solo tienen que apuntar la cámara aquí."
   - FR: "Si vous avez aimé, un avis sur Google m'aide énormément. Il suffit de scanner ici."
   - IT: "Se vi è piaciuto, una recensione su Google mi aiuta tantissimo. Basta inquadrare qui."
3. **O que mostra:** o QR que já está no tuk. Para stories, ou para mostrar no telemóvel, há `modelos/exemplos/story-obrigado-pt.png` e `-en.png`, com um QR para `https://search.google.com/local/writereview?placeid=ChIJeeURJo8zGQ0RWeTL8MF73v4`.
4. **No mesmo dia:** mensagem de WhatsApp com o link da avaliação, as fotos do grupo e "identifique @lisbontuk4u nas suas fotos".
5. **Regras do Google:** não oferecer descontos nem brindes em troca de avaliações; pedir a todos os clientes, não só aos que parecem satisfeitos.
6. A Susane responde a todas as avaliações; as melhores entram no modelo `feed-avaliacao`.

## 8. Calendário de 90 dias

| Período | Foco |
|---|---|
| **Semana 1** (07–13 dez) | capturas e linha de base; perfil arrumado (secção 5); links com UTM; partilha automática para o Facebook; 1.º Reel (os 5 clipes do iPhone 17) |
| **Natal** (14 dez–06 jan) | campanha de Natal com os materiais da outra sessão em `docs/marketing/` (vale-presente "Ofereça Lisboa" e "Tour das Luzes de Natal" ao pôr do sol); não se duplica aqui. Por cada publicação de Natal, uma dos pilares. O vale-presente vende-se a quem está em casa (portugueses, antigos clientes): no Facebook pesa mais |
| **Janeiro** (07 jan–02 fev) | época baixa: "Lisboa sem filas"; série semanal "Curiosidade da Susane"; carrosséis de dicas; avaliações; gravar o arquivo novo |
| **Fevereiro** (03 fev–02 mar) | São Valentim (14/02): passeio a dois ao fim da tarde com um tour que já existe (à la Carte), se a Susane quiser; Carnaval (09/02); começar a Páscoa (28/03/2027), que se reserva em fevereiro e março |
| **Semana 13** (03–07 mar) | balanço dos 90 dias com as métricas da secção 2; decidir se vale a pena impulsionar o melhor Reel com um orçamento fechado (por exemplo, 30 €), medido com UTM contra o teto de 50 € por reserva |

## 9. Kit de modelos

Ficheiros em [`modelos/`](modelos/): a mesma paleta e as mesmas fontes do site (Instrument Serif e Hanken Grotesk, servidas de `assets/fonts`). A faixa de azulejo repete os painéis do tuk.

| Modelo | Formato | Para quê | Campos |
|---|---|---|---|
| `feed-postal.html` | 1080×1350 | um lugar ou o tuk, com foto | `titulo`, `texto`, `foto`, `foco` |
| `feed-tour.html` | 1080×1350 | um tour com duração, preço e recolha | `titulo`, `facto1`–`facto3`, `botao`, `foto` |
| `feed-avaliacao.html` | 1080×1350 | avaliação do Google | `citacao`, `autor`, `origem` |
| `feed-dica.html` | 1080×1350 | slide de texto para carrosséis de dicas | `titulo`, `texto`, `contador` |
| `story-foto.html` | 1080×1920 | foto com título; o meio fica livre para o autocolante de link | `titulo`, `texto`, `foto`, `foco` |
| `story-avaliacao.html` | 1080×1920 | avaliação em story | `citacao`, `autor`, `origem` |
| `story-obrigado.html` | 1080×1920 | fim do tour: obrigado e QR para avaliar | `titulo`, `texto`, `legendaqr`, `fim` |
| `story-capa-destaque.html` | 1080×1920 | capa dos destaques (o Instagram mostra o círculo do centro) | `titulo` |

Exemplos prontos em [`modelos/exemplos/`](modelos/exemplos/), feitos só com fotos que já estão no site.

**Como fazer um post novo**
1. Copiar `exemplos.json` para `posts.json` e escrever uma entrada por post: `nome`, `modelo` e `campos`. `foto` é relativa à pasta `modelos/` (`../../../assets/img/gallery/…`) ou um caminho absoluto para uma foto do arquivo. `\n` muda de linha; um campo vazio esconde o elemento; `foco` posiciona a foto (ex.: `50% 30%`).
2. Na pasta `docs/marketing/modelos`, correr:
   ```powershell
   powershell -ExecutionPolicy Bypass -File .\render.ps1 -Lista posts.json -Saida saida
   ```
3. Os PNG ficam em `modelos/saida/`, que está no `.gitignore`: posts com fotos do arquivo ou de clientes não vão para o repositório.
4. Para conferir as zonas que o Instagram tapa, abrir o modelo no browser com `?guias=1` (topo de 250 px e fundo de 340 px nos stories; 34 px de cada lado no feed, que a grelha corta para 3:4).

O texto encolhe sozinho até caber, mas há um mínimo: se passar, encurtar o texto.

## 10. Próximos passos

- **Bernardo:** capturas (secção 1); perfil e links com UTM (secções 5 e 6); ativar a partilha para o Facebook; preparar e agendar o 1.º mês.
- **Susane:** aprovar o ritmo da secção 4; pedir a avaliação com o QR do tuk no fim dos tours; gravar clipes verticais; pedir autorização para partilhar as fotos dos clientes.
- **Por decidir:** impulsionar com dinheiro ao dia 90 (secção 8); quem responde às mensagens quando a Susane está a conduzir.
