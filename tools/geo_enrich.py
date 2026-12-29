"""
GEO (Generative Engine Optimization) — enriquece as paginas de tour e as homes.

O que faz (idempotente, pode correr-se varias vezes):
  1. Paginas de tour (7 tours x 5 linguas):
     - bloco visivel "Em resumo" com os factos que um motor de IA cita
       (preco por grupo, duracao, paragens, linguas, pick-up, cancelamento);
     - FAQ propria do tour (accordion visivel + FAQPage em JSON-LD);
     - JSON-LD TouristTrip rico (itinerario, oferta por grupo, @id do provider).
  2. Homes (5 linguas): liga a TravelAgency a Susane (Person), areaServed,
     knowsLanguage, oferta de pagamento.

Os factos vem da pagina (h1, paragens, descricao) e da tabela TOURS abaixo, que
e lida de supabase/functions/_shared/pricing.ts (tools/pricing_source.py).

Uso:  python tools/geo_enrich.py
"""
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://lisbontuk4u.com"
LANGS = ["pt", "en", "es", "it", "fr"]

# Precos e duracoes lidos de supabase/functions/_shared/pricing.ts (fonte unica)
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pricing_source import load_tours

TOURS = load_tours()

T = {
    "pt": {
        "hours": lambda h: "1h30" if h == 1.5 else f"{int(h)} hora" + ("s" if h > 1 else ""),
        "alc_dur": "1 a 5 horas, à escolha",
        "alc_price": "de €120 (1 hora) a €360 (5 horas)",
        "summary_title": "Em resumo",
        "summary": "<strong>{name}</strong> é um passeio <strong>privado</strong> de tuk-tuk 100% elétrico em Lisboa, organizado pela LisbonTuk4U e guiado pela Susane, guia certificada. Dura <strong>{dur}</strong> e custa <strong>{price} por grupo</strong> (até 5 pessoas por tuk-tuk — o preço não é por pessoa).",
        "summary_stops": " O roteiro tem {n} paragens, incluindo {top}.",
        "summary_alc": " O roteiro é desenhado à medida: escolhe os bairros, miradouros e monumentos que quer ver.",
        "summary_tail": " Inclui pick-up gratuito no hotel em Lisboa (ou encontro junto ao Hard Rock Café), comentários em português, inglês, espanhol, italiano, francês e alemão, e cancelamento gratuito até 48 horas antes.",
        "facts": [("Duração", "{dur}"), ("Preço", "{price} por grupo (até 5 pessoas)"), ("Tipo", "Privado, só o seu grupo"), ("Veículo", "Tuk-tuk 100% elétrico"), ("Línguas", "PT · EN · ES · IT · FR · DE"), ("Início", "Pick-up no hotel ou Hard Rock Café"), ("Cancelamento", "Grátis até 48h antes")],
        "faq_title": "Perguntas frequentes",
        "q_price": "Quanto custa o tour {name}?",
        "a_price": "Custa {price} por grupo, não por pessoa. Cada tuk-tuk leva até 5 pessoas. Para grupos de 6 a 10 pessoas são reservados 2 tuk-tuks e o preço duplica ({double}). O pagamento é feito online com cartão (Stripe), sem taxas escondidas.",
        "q_dur": "Quanto tempo dura e o que se visita?",
        "a_dur": "Dura {dur}. As paragens são: {stops}.",
        "a_dur_alc": "Pode escolher entre 1 e 5 horas. A Susane desenha o roteiro consigo antes do passeio — por exemplo Alfama, miradouros, Belém ou bairros menos turísticos.",
        "q_start": "Onde começa o passeio?",
        "a_start": "A recolha no seu hotel ou alojamento em Lisboa é gratuita e a entrega no fim também. Se preferir, o ponto de encontro é junto ao Hard Rock Café, no centro de Lisboa.",
        "q_kids": "É adequado para crianças e pessoas com pouca mobilidade?",
        "a_kids": "Sim. O tour é adequado para todas as idades: o tuk-tuk sobe as colinas de Lisboa por si, por isso anda-se muito pouco a pé. Como é privado, o ritmo e as paragens adaptam-se ao grupo.",
        "q_cancel": "Posso cancelar ou mudar a data?",
        "a_cancel": "Sim. O cancelamento é gratuito até 48 horas antes do passeio. Para mudar a data, fale com a Susane pelo WhatsApp (+351 966 697 738).",
        "job": "Guia turística local certificada em Lisboa",
    },
    "en": {
        "hours": lambda h: "1.5 hours" if h == 1.5 else f"{int(h)} hour" + ("s" if h > 1 else ""),
        "alc_dur": "1 to 5 hours, your choice",
        "alc_price": "from €120 (1 hour) to €360 (5 hours)",
        "summary_title": "At a glance",
        "summary": "<strong>{name}</strong> is a <strong>private</strong> 100% electric tuk-tuk tour of Lisbon run by LisbonTuk4U and guided by Susane, a certified guide. It lasts <strong>{dur}</strong> and costs <strong>{price} per group</strong> (up to 5 people per tuk-tuk — the price is not per person).",
        "summary_stops": " The route has {n} stops, including {top}.",
        "summary_alc": " The route is tailor-made: you choose the neighbourhoods, viewpoints and monuments you want to see.",
        "summary_tail": " It includes free hotel pick-up in Lisbon (or meet at the Hard Rock Café), commentary in English, Portuguese, Spanish, Italian, French and German, and free cancellation up to 48 hours before.",
        "facts": [("Duration", "{dur}"), ("Price", "{price} per group (up to 5 people)"), ("Type", "Private, your group only"), ("Vehicle", "100% electric tuk-tuk"), ("Languages", "EN · PT · ES · IT · FR · DE"), ("Start", "Hotel pick-up or Hard Rock Café"), ("Cancellation", "Free up to 48h before")],
        "faq_title": "Frequently asked questions",
        "q_price": "How much does the {name} tour cost?",
        "a_price": "It costs {price} per group, not per person. Each tuk-tuk takes up to 5 people. Groups of 6 to 10 get 2 tuk-tuks and the price doubles ({double}). Payment is online by card (Stripe), with no hidden fees.",
        "q_dur": "How long is it and what will we see?",
        "a_dur": "It lasts {dur}. The stops are: {stops}.",
        "a_dur_alc": "You choose between 1 and 5 hours. Susane plans the route with you before the tour — for example Alfama, viewpoints, Belém or less touristy neighbourhoods.",
        "q_start": "Where does the tour start?",
        "a_start": "Pick-up and drop-off at your hotel or accommodation in Lisbon are free. If you prefer, the meeting point is next to the Hard Rock Café in central Lisbon.",
        "q_kids": "Is it suitable for children and people with limited mobility?",
        "a_kids": "Yes. The tour suits all ages: the tuk-tuk climbs Lisbon's hills for you, so there is very little walking. Because it is private, the pace and stops adapt to your group.",
        "q_cancel": "Can I cancel or change the date?",
        "a_cancel": "Yes. Cancellation is free up to 48 hours before the tour. To change the date, message Susane on WhatsApp (+351 966 697 738).",
        "job": "Certified local tour guide in Lisbon",
    },
    "es": {
        "hours": lambda h: "1h30" if h == 1.5 else f"{int(h)} hora" + ("s" if h > 1 else ""),
        "alc_dur": "de 1 a 5 horas, a elegir",
        "alc_price": "de 120 € (1 hora) a 360 € (5 horas)",
        "summary_title": "En resumen",
        "summary": "<strong>{name}</strong> es un tour <strong>privado</strong> en tuk-tuk 100% eléctrico por Lisboa, organizado por LisbonTuk4U y guiado por Susane, guía certificada. Dura <strong>{dur}</strong> y cuesta <strong>{price} por grupo</strong> (hasta 5 personas por tuk-tuk — el precio no es por persona).",
        "summary_stops": " La ruta tiene {n} paradas, entre ellas {top}.",
        "summary_alc": " La ruta es a medida: tú eliges los barrios, miradores y monumentos que quieres ver.",
        "summary_tail": " Incluye recogida gratuita en el hotel en Lisboa (o encuentro junto al Hard Rock Café), explicaciones en español, portugués, inglés, italiano, francés y alemán, y cancelación gratuita hasta 48 horas antes.",
        "facts": [("Duración", "{dur}"), ("Precio", "{price} por grupo (hasta 5 personas)"), ("Tipo", "Privado, solo tu grupo"), ("Vehículo", "Tuk-tuk 100% eléctrico"), ("Idiomas", "ES · PT · EN · IT · FR · DE"), ("Inicio", "Recogida en el hotel o Hard Rock Café"), ("Cancelación", "Gratis hasta 48h antes")],
        "faq_title": "Preguntas frecuentes",
        "q_price": "¿Cuánto cuesta el tour {name}?",
        "a_price": "Cuesta {price} por grupo, no por persona. Cada tuk-tuk lleva hasta 5 personas. Para grupos de 6 a 10 personas se reservan 2 tuk-tuks y el precio se duplica ({double}). El pago es online con tarjeta (Stripe), sin tasas ocultas.",
        "q_dur": "¿Cuánto dura y qué se visita?",
        "a_dur": "Dura {dur}. Las paradas son: {stops}.",
        "a_dur_alc": "Puedes elegir entre 1 y 5 horas. Susane diseña la ruta contigo antes del tour — por ejemplo Alfama, miradores, Belém o barrios menos turísticos.",
        "q_start": "¿Dónde empieza el tour?",
        "a_start": "La recogida y la vuelta a tu hotel o alojamiento en Lisboa son gratuitas. Si lo prefieres, el punto de encuentro está junto al Hard Rock Café, en el centro de Lisboa.",
        "q_kids": "¿Es adecuado para niños y personas con movilidad reducida?",
        "a_kids": "Sí. El tour es apto para todas las edades: el tuk-tuk sube las colinas de Lisboa por ti, así que se camina muy poco. Al ser privado, el ritmo y las paradas se adaptan al grupo.",
        "q_cancel": "¿Puedo cancelar o cambiar la fecha?",
        "a_cancel": "Sí. La cancelación es gratuita hasta 48 horas antes del tour. Para cambiar la fecha, escribe a Susane por WhatsApp (+351 966 697 738).",
        "job": "Guía turística local certificada en Lisboa",
    },
    "it": {
        "hours": lambda h: "1h30" if h == 1.5 else (f"{int(h)} ore" if h > 1 else "1 ora"),
        "alc_dur": "da 1 a 5 ore, a scelta",
        "alc_price": "da 120 € (1 ora) a 360 € (5 ore)",
        "summary_title": "In breve",
        "summary": "<strong>{name}</strong> è un tour <strong>privato</strong> in tuk-tuk 100% elettrico a Lisbona, organizzato da LisbonTuk4U e guidato da Susane, guida certificata. Dura <strong>{dur}</strong> e costa <strong>{price} a gruppo</strong> (fino a 5 persone per tuk-tuk — il prezzo non è a persona).",
        "summary_stops": " Il percorso ha {n} tappe, tra cui {top}.",
        "summary_alc": " Il percorso è su misura: scegli tu i quartieri, i belvedere e i monumenti da vedere.",
        "summary_tail": " Include il ritiro gratuito in hotel a Lisbona (o incontro vicino all'Hard Rock Café), spiegazioni in italiano, portoghese, inglese, spagnolo, francese e tedesco, e cancellazione gratuita fino a 48 ore prima.",
        "facts": [("Durata", "{dur}"), ("Prezzo", "{price} a gruppo (fino a 5 persone)"), ("Tipo", "Privato, solo il tuo gruppo"), ("Veicolo", "Tuk-tuk 100% elettrico"), ("Lingue", "IT · PT · EN · ES · FR · DE"), ("Partenza", "Ritiro in hotel o Hard Rock Café"), ("Cancellazione", "Gratuita fino a 48h prima")],
        "faq_title": "Domande frequenti",
        "q_price": "Quanto costa il tour {name}?",
        "a_price": "Costa {price} a gruppo, non a persona. Ogni tuk-tuk porta fino a 5 persone. Per gruppi da 6 a 10 persone si prenotano 2 tuk-tuk e il prezzo raddoppia ({double}). Il pagamento è online con carta (Stripe), senza costi nascosti.",
        "q_dur": "Quanto dura e cosa si visita?",
        "a_dur": "Dura {dur}. Le tappe sono: {stops}.",
        "a_dur_alc": "Puoi scegliere tra 1 e 5 ore. Susane progetta il percorso con te prima del tour — ad esempio Alfama, belvedere, Belém o quartieri meno turistici.",
        "q_start": "Dove inizia il tour?",
        "a_start": "Il ritiro e il ritorno al tuo hotel o alloggio a Lisbona sono gratuiti. Se preferisci, il punto d'incontro è vicino all'Hard Rock Café, nel centro di Lisbona.",
        "q_kids": "È adatto a bambini e persone con mobilità ridotta?",
        "a_kids": "Sì. Il tour è adatto a tutte le età: il tuk-tuk sale le colline di Lisbona al posto tuo, quindi si cammina pochissimo. Essendo privato, ritmo e tappe si adattano al gruppo.",
        "q_cancel": "Posso cancellare o cambiare data?",
        "a_cancel": "Sì. La cancellazione è gratuita fino a 48 ore prima del tour. Per cambiare data, scrivi a Susane su WhatsApp (+351 966 697 738).",
        "job": "Guida turistica locale certificata a Lisbona",
    },
    "fr": {
        "hours": lambda h: "1h30" if h == 1.5 else f"{int(h)} heure" + ("s" if h > 1 else ""),
        "alc_dur": "de 1 à 5 heures, au choix",
        "alc_price": "de 120 € (1 heure) à 360 € (5 heures)",
        "summary_title": "En bref",
        "summary": "<strong>{name}</strong> est une balade <strong>privée</strong> en tuk-tuk 100 % électrique dans Lisbonne, organisée par LisbonTuk4U et guidée par Susane, guide certifiée. Elle dure <strong>{dur}</strong> et coûte <strong>{price} par groupe</strong> (jusqu'à 5 personnes par tuk-tuk — le prix n'est pas par personne).",
        "summary_stops": " L'itinéraire compte {n} arrêts, dont {top}.",
        "summary_alc": " L'itinéraire est sur mesure : vous choisissez les quartiers, belvédères et monuments à voir.",
        "summary_tail": " Prise en charge gratuite à l'hôtel à Lisbonne (ou rendez-vous près du Hard Rock Café), commentaires en français, portugais, anglais, espagnol, italien et allemand, et annulation gratuite jusqu'à 48 heures avant.",
        "facts": [("Durée", "{dur}"), ("Prix", "{price} par groupe (jusqu'à 5 personnes)"), ("Type", "Privée, votre groupe uniquement"), ("Véhicule", "Tuk-tuk 100 % électrique"), ("Langues", "FR · PT · EN · ES · IT · DE"), ("Départ", "Prise en charge à l'hôtel ou Hard Rock Café"), ("Annulation", "Gratuite jusqu'à 48h avant")],
        "faq_title": "Questions fréquentes",
        "q_price": "Combien coûte la balade {name} ?",
        "a_price": "Elle coûte {price} par groupe, pas par personne. Chaque tuk-tuk accueille jusqu'à 5 personnes. Pour les groupes de 6 à 10 personnes, 2 tuk-tuks sont réservés et le prix double ({double}). Le paiement se fait en ligne par carte (Stripe), sans frais cachés.",
        "q_dur": "Combien de temps dure-t-elle et que visite-t-on ?",
        "a_dur": "Elle dure {dur}. Les arrêts sont : {stops}.",
        "a_dur_alc": "Vous choisissez entre 1 et 5 heures. Susane prépare l'itinéraire avec vous avant la balade — par exemple l'Alfama, les belvédères, Belém ou des quartiers moins touristiques.",
        "q_start": "Où commence la balade ?",
        "a_start": "La prise en charge et le retour à votre hôtel ou logement à Lisbonne sont gratuits. Si vous préférez, le point de rendez-vous est près du Hard Rock Café, au centre de Lisbonne.",
        "q_kids": "Est-ce adapté aux enfants et aux personnes à mobilité réduite ?",
        "a_kids": "Oui. La balade convient à tous les âges : le tuk-tuk gravit les collines de Lisbonne pour vous, on marche donc très peu. Comme elle est privée, le rythme et les arrêts s'adaptent au groupe.",
        "q_cancel": "Puis-je annuler ou changer de date ?",
        "a_cancel": "Oui. L'annulation est gratuite jusqu'à 48 heures avant la balade. Pour changer de date, écrivez à Susane sur WhatsApp (+351 966 697 738).",
        "job": "Guide touristique locale certifiée à Lisbonne",
    },
}

INLANG = {"pt": "pt-PT", "en": "en", "es": "es", "it": "it", "fr": "fr"}


def eur(lang, v):
    return f"€{v}" if lang in ("pt", "en") else f"{v} €"


def join_list(lang, items):
    last = {"pt": " e ", "en": " and ", "es": " y ", "it": " e ", "fr": " et "}[lang]
    if len(items) == 1:
        return items[0]
    return ", ".join(items[:-1]) + last + items[-1]


def strip_tags(s):
    return re.sub(r"<[^>]+>", "", s)


def tour_page(lang, slug):
    rel = os.path.join("tours", slug + ".html") if lang == "pt" else os.path.join(lang, "tours", slug + ".html")
    return os.path.join(ROOT, rel), f"{BASE}/{'' if lang == 'pt' else lang + '/'}tours/{slug}.html"


# Avaliacoes nas paginas de tour. O texto, a nota e o numero vem da home da mesma
# lingua (fonte unica): mudar la e voltar a correr este script.
REV = {
    "pt": ("O que dizem os clientes", "avaliações no Google", "Ver todas no Google", "Avaliação no Google", "5 de 5 estrelas"),
    "en": ("What guests say", "reviews on Google", "See all on Google", "Google review", "5 out of 5 stars"),
    "es": ("Lo que dicen los clientes", "reseñas en Google", "Ver todas en Google", "Reseña en Google", "5 de 5 estrellas"),
    "it": ("Cosa dicono gli ospiti", "recensioni su Google", "Vedi tutte su Google", "Recensione su Google", "5 stelle su 5"),
    "fr": ("Ce que disent nos clients", "avis sur Google", "Voir tous les avis sur Google", "Avis sur Google", "5 étoiles sur 5"),
}
# Fora das paginas de tour ate o Bernardo confirmar que nao e da familia (partilha o apelido).
REV_SKIP = {"CARLA VIAN MAZOTTI"}
GOOGLE_URL = "https://www.google.com/maps/place/?q=place_id:ChIJeeURJo8zGQ0RWeTL8MF73v4"


def home_reviews(lang):
    home = open(os.path.join(ROOT, "index.html" if lang == "pt" else os.path.join(lang, "index.html")), encoding="utf-8").read()
    rating = re.search(r'id="gr-rating">([^<]+)<', home).group(1).strip()
    if lang == "en":
        rating = rating.replace(",", ".")
    count = re.search(r'id="gr-count"><strong>([^<]+)</strong>', home).group(1).strip()
    out = []
    for card in re.findall(r'<article class="gr-card.*?</article>', home, re.S):
        name = re.search(r'gr-card-name">([^<]+)<', card).group(1).strip()
        text = re.search(r'gr-card-text">(.*?)</p>', card, re.S).group(1).strip()
        tr = re.search(r'gr-card-translated">([^<]+)<', card)
        if name not in REV_SKIP:
            out.append((name, text, tr.group(1).strip() if tr else ""))
    assert len(out) >= 3, f"poucas avaliacoes na home {lang}"
    return rating, count, out[:3]


def add_reviews(html, lang):
    title, count_label, see_all, source, stars_label = REV[lang]
    rating, count, items = home_reviews(lang)
    stars = f'<span class="td-stars" role="img" aria-label="{stars_label}">★★★★★</span>'
    cards = "\n".join(
        f'                    <figure class="td-review">{stars}<blockquote>{text}</blockquote>'
        f'<figcaption><strong>{name}</strong> · {source}{" · " + tr if tr else ""}</figcaption></figure>'
        for name, text, tr in items
    )
    hero = f"""<!-- REV-HERO:start --><a class="td-hero-rating" href="#td-reviews"><span class="td-stars" aria-hidden="true">★</span> {rating} · {count} {count_label}</a><!-- REV-HERO:end -->"""
    block = f"""<!-- REV:start (gerado por tools/geo_enrich.py — nao editar a mao) -->
            <section class="td-reviews" id="td-reviews" aria-labelledby="td-reviews-title">
                <h2 id="td-reviews-title" class="td-reviews-title">{title}</h2>
                <div class="td-reviews-row" tabindex="0" role="group" aria-labelledby="td-reviews-title">
{cards}
                </div>
                <a class="td-reviews-all track-google-click" href="{GOOGLE_URL}" target="_blank" rel="noopener noreferrer">{see_all} →</a>
            </section>
            <!-- REV:end -->"""
    html = re.sub(r"\s*<!-- REV-HERO:start.*?REV-HERO:end -->", "", html, flags=re.S)
    html = re.sub(r"\s*<!-- REV:start.*?<!-- REV:end -->", "", html, flags=re.S)
    html, n = re.subn(r'(<p class="td-hero-subtitle">.*?</p>)', lambda m: m.group(1) + "\n            " + hero, html, count=1, flags=re.S)
    assert n == 1, "td-hero-subtitle nao encontrado"
    # nas paginas de tour, antes do itinerario; na dos cruzeiros, antes do primeiro titulo
    html, n = re.subn(r'\n\s*<(?:div class="td-accordions"|h2 class="td-port-h2")>', lambda m: "\n            " + block + "\n\n" + m.group(0).lstrip("\n"), html, count=1)
    assert n == 1, "sitio das avaliacoes nao encontrado"
    return html


def enrich_tour(lang, slug):
    path, url = tour_page(lang, slug)
    html = add_reviews(open(path, encoding="utf-8").read(), lang)
    t = T[lang]
    data = TOURS[slug]

    name = strip_tags(re.search(r'<h1 class="td-hero-title">(.*?)</h1>', html, re.S).group(1)).strip()
    desc = strip_tags(re.search(r'<p class="td-description">(.*?)</p>', html, re.S).group(1)).strip()
    m = re.search(r'<ol class="td-itinerary-list">(.*?)</ol>', html, re.S)
    stops = [strip_tags(s).strip() for s in re.findall(r"<li>(.*?)</li>", m.group(1), re.S)] if m else []
    img_m = re.search(r'id="td-hero-img"[^>]*src="\.\./(?:\.\./)?([^"]+)"', html)
    image = f"{BASE}/{img_m.group(1)}" if img_m else f"{BASE}/assets/img/hero-main.webp"

    alc = data["price"] is None
    dur = t["alc_dur"] if alc else t["hours"](data["hours"])
    price = t["alc_price"] if alc else eur(lang, data["price"])
    double = "" if alc else eur(lang, data["price"] * 2)

    # ── Texto visivel ──────────────────────────────────────────
    summary = t["summary"].format(name=name, dur=dur, price=price)
    if stops:
        summary += t["summary_stops"].format(n=len(stops), top=join_list(lang, stops[:3]))
    else:
        summary += t["summary_alc"]
    summary += t["summary_tail"]

    facts_rows = "".join(
        f"<div><dt>{k}</dt><dd>{v.format(dur=dur, price=price)}</dd></div>" for k, v in t["facts"]
    )

    a_price = t["a_price"].format(price=price, double=double)
    if alc:
        # a_price tem "(…)" com o dobro; para o a la carte explica-se sem numero fixo
        a_price = re.sub(r" \(\)", "", a_price)
    faqs = [
        (t["q_price"].format(name=name), a_price),
        (t["q_dur"], t["a_dur_alc"] if alc else t["a_dur"].format(dur=dur, stops=join_list(lang, stops))),
        (t["q_start"], t["a_start"]),
        (t["q_kids"], t["a_kids"]),
        (t["q_cancel"], t["a_cancel"]),
    ]
    chevron = '<svg class="td-accordion-chevron" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="6 9 12 15 18 9"/></svg>'
    faq_items = "\n".join(
        f'                    <details class="td-faq-item"><summary>{q}</summary><p>{a}</p></details>' for q, a in faqs
    )

    block = f"""<!-- GEO:start (gerado por tools/geo_enrich.py — nao editar a mao) -->
            <section class="td-geo-summary" aria-labelledby="td-geo-summary-title">
                <h2 id="td-geo-summary-title" class="td-geo-title">{t["summary_title"]}</h2>
                <p class="td-geo-text">{summary}</p>
                <dl class="td-geo-facts">{facts_rows}</dl>
            </section>
            <details class="td-accordion td-faq" open>
                <summary>{t["faq_title"]} {chevron}</summary>
                <div class="td-accordion-body">
{faq_items}
                </div>
            </details>
            <!-- GEO:end -->"""

    # Remove bloco anterior (idempotencia) e insere depois das accordions
    html = re.sub(r"\s*<!-- GEO:start.*?<!-- GEO:end -->", "", html, flags=re.S)
    aside = html.index('<aside class="td-checkout-sidebar">')
    close = html.rindex("</div>", 0, aside)  # fecha .td-content
    html = html[:close] + block + "\n        " + html[close:]

    # ── JSON-LD ────────────────────────────────────────────────
    agency = {"@type": "TravelAgency", "@id": f"{BASE}/#agency", "name": "LisbonTuk4U", "url": BASE, "telephone": "+351966697738"}
    if alc:
        offers = {
            "@type": "AggregateOffer",
            "lowPrice": str(min(data["options"].values())),
            "highPrice": str(max(data["options"].values())),
            "offerCount": str(len(data["options"])),
            "priceCurrency": "EUR",
            "availability": "https://schema.org/InStock",
            "url": url,
            "offers": [
                {"@type": "Offer", "name": t["hours"](h), "price": str(p), "priceCurrency": "EUR", "url": url}
                for h, p in data["options"].items()
            ],
        }
    else:
        offers = {
            "@type": "Offer",
            "price": str(data["price"]),
            "priceCurrency": "EUR",
            "availability": "https://schema.org/InStock",
            "url": url,
            "eligibleQuantity": {"@type": "QuantitativeValue", "minValue": 1, "maxValue": 5, "unitText": "people"},
            "description": strip_tags(t["facts"][1][1].format(price=price)) + f" · {dur}",
        }
    trip = {
        "@type": "TouristTrip",
        "@id": f"{url}#trip",
        "name": f"{name} — LisbonTuk4U",
        "description": desc,
        "url": url,
        "image": image,
        "inLanguage": INLANG[lang],
        "touristType": ["Sightseeing", "Cultural tourism", "Families", "Couples"],
        "provider": agency,
        "offers": offers,
    }
    if stops:
        trip["itinerary"] = {
            "@type": "ItemList",
            "numberOfItems": len(stops),
            "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "item": {"@type": "TouristAttraction", "name": s}}
                for i, s in enumerate(stops)
            ],
        }
    faq_ld = {
        "@type": "FAQPage",
        "@id": f"{url}#faq",
        "mainEntity": [
            {"@type": "Question", "name": strip_tags(q), "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}}
            for q, a in faqs
        ],
    }
    ld = json.dumps({"@context": "https://schema.org", "@graph": [trip, faq_ld]}, ensure_ascii=False, indent=2)

    # Substitui o primeiro bloco JSON-LD (o TouristTrip); o Breadcrumb fica
    pat = re.compile(r'<script type="application/ld\+json">\s*\{\s*"@context": "https://schema.org",\s*("@type": "TouristTrip"|"@graph": \[\s*\{\s*"@type": "TouristTrip").*?</script>', re.S)
    assert pat.search(html), f"TouristTrip nao encontrado em {path}"
    html = pat.sub(lambda _: f'<script type="application/ld+json">\n{ld}\n    </script>', html, count=1)

    # Cache-bust do CSS dos tours: garante pelo menos a versao com os estilos GEO
    # (1.8.0), sem nunca baixar uma versao mais recente. Antes forcava 1.8.0 e,
    # depois de o ?v= subir noutro commit, correr este script desfazia essa subida.
    def _min_ver(m):
        cur = tuple(int(x) for x in m.group(1).split("."))
        return m.group(0) if cur >= (1, 8, 0) else "tour-detail.css?v=1.8.0"
    html = re.sub(r"tour-detail\.css\?v=([0-9.]+)", _min_ver, html)

    open(path, "w", encoding="utf-8", newline="\n").write(html)


# Perguntas da home que os assistentes de IA mais recebem ("quanto custa um tuk-tuk em Lisboa?")
HOME_FAQ = {
    "pt": [
        ("Quanto custa um passeio de tuk-tuk em Lisboa?", "Na LisbonTuk4U o preço é por grupo (até 5 pessoas por tuk-tuk), não por pessoa: de €120 por 1 hora a €360 por 5 horas. Os tours de Belém e do Centro Histórico (2 horas) custam €180 e o Half Day (4 horas) custa €300. Pick-up no hotel e guia certificada incluídos."),
        ("Qual é o melhor tour de tuk-tuk para uma primeira visita a Lisboa?", "O Half Day (4 horas, €300 por grupo) é o mais escolhido: junta Alfama, Graça, Chiado, Bairro Alto e Belém num só passeio. Com pouco tempo, o Centro Histórico (2 horas, €180) cobre Alfama e os principais miradouros."),
    ],
    "en": [
        ("How much does a tuk-tuk tour in Lisbon cost?", "At LisbonTuk4U the price is per group (up to 5 people per tuk-tuk), not per person: from €120 for 1 hour to €360 for 5 hours. The Belém and Historic Centre tours (2 hours) cost €180 and the Half Day (4 hours) costs €300. Hotel pick-up and a certified guide are included."),
        ("What is the best tuk-tuk tour for a first visit to Lisbon?", "The Half Day (4 hours, €300 per group) is the most popular: it combines Alfama, Graça, Chiado, Bairro Alto and Belém in one trip. If you are short on time, the Historic Centre tour (2 hours, €180) covers Alfama and the main viewpoints."),
    ],
    "es": [
        ("¿Cuánto cuesta un tour en tuk-tuk por Lisboa?", "En LisbonTuk4U el precio es por grupo (hasta 5 personas por tuk-tuk), no por persona: de 120 € por 1 hora a 360 € por 5 horas. Los tours de Belém y del Centro Histórico (2 horas) cuestan 180 € y el Half Day (4 horas) cuesta 300 €. Incluye recogida en el hotel y guía certificada."),
        ("¿Cuál es el mejor tour en tuk-tuk para una primera visita a Lisboa?", "El Half Day (4 horas, 300 € por grupo) es el más elegido: combina Alfama, Graça, Chiado, Bairro Alto y Belém en un solo paseo. Con poco tiempo, el Centro Histórico (2 horas, 180 €) cubre Alfama y los principales miradores."),
    ],
    "it": [
        ("Quanto costa un tour in tuk-tuk a Lisbona?", "Con LisbonTuk4U il prezzo è a gruppo (fino a 5 persone per tuk-tuk), non a persona: da 120 € per 1 ora a 360 € per 5 ore. I tour di Belém e del Centro Storico (2 ore) costano 180 € e l'Half Day (4 ore) costa 300 €. Ritiro in hotel e guida certificata inclusi."),
        ("Qual è il miglior tour in tuk-tuk per una prima visita a Lisbona?", "L'Half Day (4 ore, 300 € a gruppo) è il più scelto: unisce Alfama, Graça, Chiado, Bairro Alto e Belém in un solo giro. Con poco tempo, il Centro Storico (2 ore, 180 €) copre Alfama e i principali belvedere."),
    ],
    "fr": [
        ("Combien coûte une balade en tuk-tuk à Lisbonne ?", "Chez LisbonTuk4U, le prix est par groupe (jusqu'à 5 personnes par tuk-tuk), pas par personne : de 120 € pour 1 heure à 360 € pour 5 heures. Les balades Belém et Centre historique (2 heures) coûtent 180 € et le Half Day (4 heures) coûte 300 €. Prise en charge à l'hôtel et guide certifiée incluses."),
        ("Quelle est la meilleure balade en tuk-tuk pour une première visite à Lisbonne ?", "Le Half Day (4 heures, 300 € par groupe) est le plus choisi : il réunit l'Alfama, Graça, le Chiado, le Bairro Alto et Belém en une seule balade. Si vous avez peu de temps, le Centre historique (2 heures, 180 €) couvre l'Alfama et les principaux belvédères."),
    ],
}


def enrich_home(lang):
    path = os.path.join(ROOT, "index.html" if lang == "pt" else os.path.join(lang, "index.html"))
    html = open(path, encoding="utf-8").read()
    m = re.search(r'(<script type="application/ld\+json">)(.*?)(</script>)', html, re.S)
    data = json.loads(m.group(2))
    graph = data["@graph"]
    agency = next(n for n in graph if n.get("@id") == f"{BASE}/#agency")

    person_id = f"{BASE}/#susane"
    agency["employee"] = {"@id": person_id}
    agency["areaServed"] = {"@type": "City", "name": "Lisboa", "sameAs": "https://www.wikidata.org/wiki/Q597"}
    agency["knowsLanguage"] = ["pt", "en", "es", "it", "fr", "de"]
    agency["currenciesAccepted"] = "EUR"
    agency["paymentAccepted"] = "Credit card, Debit card"
    agency["slogan"] = "Discovering Lisbon's History"
    agency["knowsAbout"] = ["Tuk-tuk tours", "Lisbon history", "Alfama", "Belém", "Lisbon viewpoints (miradouros)", "Fado"]

    person = {
        "@type": "Person",
        "@id": person_id,
        "name": "Susane",
        "jobTitle": T[lang]["job"],
        "worksFor": {"@id": f"{BASE}/#agency"},
        "knowsLanguage": ["pt", "en", "es", "it", "fr", "de"],
        "knowsAbout": ["Lisbon history", "Alfama", "Belém", "Fado", "Portuguese gastronomy"],
        "image": f"{BASE}/assets/img/guia-susane-mobile.webp",
        "homeLocation": {"@type": "City", "name": "Lisboa"},
    }
    graph[:] = [n for n in graph if n.get("@id") != person_id]
    graph.insert(graph.index(agency) + 1, person)

    faq = next(n for n in graph if n.get("@type") == "FAQPage")
    for q, a in reversed(HOME_FAQ[lang]):
        if not any(e["name"] == q for e in faq["mainEntity"]):
            faq["mainEntity"].insert(0, {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}})

    out = json.dumps(data, ensure_ascii=False, indent=2)
    html = html[: m.start(2)] + "\n" + out + "\n    " + html[m.end(2):]

    # FAQ visivel: as mesmas perguntas no topo da lista
    if f'<summary class="faq-question">{HOME_FAQ[lang][0][0]}</summary>' not in html:
        items = "".join(
            f'\n                <details class="faq-item">\n                    <summary class="faq-question">{q}</summary>\n                    <p class="faq-answer">{a}</p>\n                </details>'
            for q, a in HOME_FAQ[lang]
        )
        html = html.replace('<div class="faq-list">', '<div class="faq-list">' + items, 1)
    open(path, "w", encoding="utf-8", newline="\n").write(html)


if __name__ == "__main__":
    for lang in LANGS:
        for slug in TOURS:
            enrich_tour(lang, slug)
        enrich_home(lang)
    print("GEO: 35 paginas de tour + 5 homes atualizadas.")
