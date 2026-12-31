"""
Gera a pagina "tuk-tuk a partir do terminal de cruzeiros" nas 5 linguas:
  /tours/cruise-port.html  e  /{en,es,it,fr}/tours/cruise-port.html

Reaproveita o header, footer, overlay de reserva e scripts da pagina de tour
Belem de cada lingua (para ficar identica ao resto do site) e escreve o miolo.
Factos confirmados pela Susane (24/09/2026): recolha no terminal de cruzeiros,
sem custo. Precos: tabela TOURS de tools/geo_enrich.py (espelha pricing.ts).

Uso:  python tools/build_cruise_page.py
"""
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://lisbontuk4u.com"
LANGS = ["pt", "en", "es", "it", "fr"]
SLUG = "cruise-port"
HERO = "tour-cruise-port.webp"
WA = "351966697738"
CHECK = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="20 6 9 17 4 12"/></svg>'

# (slug, horas, preco) — por grupo de ate 5 pessoas, lidos de pricing.ts
import sys as _sys
_sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pricing_source import load_tours as _load_tours
_T = _load_tours()
def _g(*slugs):
    return [(s, _T[s]["hours"], _T[s]["price"]) for s in slugs]
GROUPS = [
    ("short", _g("lisboa-autentica", "centro-historico", "belem")),
    ("mid", _g("miradouros", "half-day")),
    ("long", _g("full-lisboa", "a-la-carte")),
]

C = {
    "pt": {
        "locale": "pt_PT", "home": "Início", "tours": "Passeios", "crumb": "Terminal de cruzeiros",
        "title": "Tour de tuk-tuk a partir do terminal de cruzeiros de Lisboa | LisbonTuk4U",
        "desc": "Chegou a Lisboa de cruzeiro? Recolha gratuita no terminal, tour privado de tuk-tuk elétrico de 1h a 5h, desde €120 por grupo (até 5 pessoas) e regresso ao navio a tempo.",
        "h1": "Tuk-tuk a partir do terminal de cruzeiros",
        "sub": "Desça do navio e a Susane está à sua espera",
        "summary_title": "Em resumo",
        "summary": "A LisbonTuk4U recolhe passageiros de cruzeiro <strong>no terminal de cruzeiros de Lisboa, sem custo</strong>, para um tour <strong>privado</strong> de tuk-tuk 100% elétrico com a Susane, guia certificada. Os tours vão de <strong>1 a 5 horas</strong> e custam <strong>de €120 a €360 por grupo</strong> (até 5 pessoas por tuk-tuk, não por pessoa). O roteiro é planeado à volta da hora a que tem de estar a bordo e termina de volta ao terminal.",
        "facts": [("Recolha", "Terminal de cruzeiros, grátis"), ("Duração", "1h a 5h, à medida da escala"), ("Preço", "€120–€360 por grupo"), ("Grupo", "Até 5 pessoas por tuk-tuk"), ("Línguas", "PT · EN · ES · IT · FR"), ("Cancelamento", "Grátis até 48h antes")],
        "why_title": "Porque é que funciona numa escala",
        "why": [
            ("Sem perder tempo", "Se o navio atracar em Santa Apolónia ou no Jardim do Tabaco, Alfama fica mesmo ao lado. Se atracar noutro cais, combine o ponto de encontro com a Susane pelo WhatsApp."),
            ("Privado", "Só o seu grupo no tuk-tuk. As paragens e o ritmo adaptam-se a si — e à hora do navio."),
            ("De volta a tempo", "A Susane conhece bem a cidade e planeia o percurso para o deixar no terminal antes da hora de embarque."),
        ],
        "steps_title": "Como funciona",
        "steps": [
            "Reserve online o tour e a hora de início, deixando tempo para desembarcar.",
            "A Susane contacta-o por WhatsApp para combinar o ponto exato de encontro à saída do terminal.",
            "Faça o tour privado no tuk-tuk elétrico, com paragens para fotos.",
            "Regressa ao terminal de cruzeiros antes da hora de embarque.",
        ],
        "pick_title": "Que tour escolher, conforme o tempo em terra",
        "groups": {"short": "Menos de 4 horas em terra", "mid": "4 a 6 horas em terra", "long": "Dia inteiro no porto"},
        "hours": lambda h: "1h30" if h == 1.5 else f"{int(h)} hora" + ("s" if h > 1 else ""),
        "alc": ("Lisboa à la Carte", "1 a 5 horas", "desde €120"),
        "per_group": "por grupo",
        "faq_title": "Perguntas frequentes",
        "faq": [
            ("A recolha no terminal de cruzeiros tem custo?", "Não. A recolha e o regresso ao terminal de cruzeiros de Lisboa são gratuitos, em qualquer tour."),
            ("Vou chegar a tempo ao navio?", "O tour é planeado à volta da hora a que tem de estar a bordo e termina no terminal de cruzeiros. Ao reservar, escolha uma hora de início que deixe tempo para desembarcar e indique à Susane, por WhatsApp, a hora de embarque do navio."),
            ("E se o navio atracar mais tarde?", "Envie mensagem por WhatsApp para +351 966 697 738 assim que souber. Como o tour é privado, a Susane ajusta a hora de início sempre que a agenda o permita."),
            ("Quanto custa um tour de tuk-tuk a partir do porto?", "Entre €120 (1 hora, à la carte) e €360 (5 horas), por grupo de até 5 pessoas. Os tours de 2 horas pelo Centro Histórico ou por Belém custam €180. Grupos de 6 a 10 pessoas levam 2 tuk-tuks e o preço duplica."),
            ("Posso cancelar se a escala for cancelada?", "Sim. O cancelamento é gratuito até 48 horas antes do tour. Se o navio não fizer escala em Lisboa, fale com a Susane pelo WhatsApp."),
        ],
        "cta": "Reservar tour à medida da escala", "cta_wa": "Perguntar no WhatsApp",
        "wa_text": "Olá Susane! Chegamos a Lisboa de cruzeiro no dia ... Somos ... pessoas e temos de estar a bordo às ...",
        "mobile_from": "desde €120", "mobile_btn": "RESERVAR",
        "img_alt": "Grupo junto ao tuk-tuk florido no terminal de cruzeiros de Lisboa, com o navio atrás",
    },
    "en": {
        "locale": "en_GB", "home": "Home", "tours": "Tours", "crumb": "Cruise port",
        "title": "Lisbon Tuk-Tuk Tour from the Cruise Port — Free Pickup | LisbonTuk4U",
        "desc": "Arriving in Lisbon by cruise ship? Free pickup at the cruise terminal, private electric tuk-tuk tour from 1 to 5 hours, from €120 per group (up to 5 people), back on board in time.",
        "h1": "Tuk-tuk tour from the Lisbon cruise port",
        "sub": "Step off the ship and Susane is waiting for you",
        "summary_title": "At a glance",
        "summary": "LisbonTuk4U picks up cruise passengers <strong>at the Lisbon cruise terminal, free of charge</strong>, for a <strong>private</strong> 100% electric tuk-tuk tour with Susane, a certified guide. Tours last <strong>1 to 5 hours</strong> and cost <strong>€120 to €360 per group</strong> (up to 5 people per tuk-tuk, not per person). The route is planned around your all-aboard time and ends back at the terminal.",
        "facts": [("Pickup", "Cruise terminal, free"), ("Duration", "1 to 5 hours, to fit your port call"), ("Price", "€120–€360 per group"), ("Group", "Up to 5 people per tuk-tuk"), ("Languages", "EN · PT · ES · IT · FR"), ("Cancellation", "Free up to 48h before")],
        "why_title": "Why it works on a port day",
        "why": [
            ("No time wasted", "If your ship docks at Santa Apolónia or Jardim do Tabaco, Alfama is right next door. If it docks elsewhere, agree the meeting point with Susane on WhatsApp."),
            ("Private", "Only your group on board. Stops and pace adapt to you — and to your ship's schedule."),
            ("Back on time", "Susane knows the city inside out and plans the route to drop you at the terminal before all-aboard time."),
        ],
        "steps_title": "How it works",
        "steps": [
            "Book the tour and a start time online, leaving time to disembark.",
            "Susane messages you on WhatsApp to agree the exact meeting point at the terminal exit.",
            "Enjoy your private tour in the electric tuk-tuk, with photo stops.",
            "You are dropped back at the cruise terminal before all-aboard time.",
        ],
        "pick_title": "Which tour to choose for your time ashore",
        "groups": {"short": "Less than 4 hours ashore", "mid": "4 to 6 hours ashore", "long": "Full day in port"},
        "hours": lambda h: "1.5 hours" if h == 1.5 else f"{int(h)} hour" + ("s" if h > 1 else ""),
        "alc": ("Lisbon à la Carte", "1 to 5 hours", "from €120"),
        "per_group": "per group",
        "faq_title": "Frequently asked questions",
        "faq": [
            ("Is pickup at the cruise terminal free?", "Yes. Pickup and drop-off at the Lisbon cruise terminal are free on every tour."),
            ("Will I be back at the ship in time?", "The tour is planned around your all-aboard time and ends at the cruise terminal. When booking, pick a start time that leaves time to disembark, and send Susane your ship's all-aboard time on WhatsApp."),
            ("What if my ship docks late?", "Message +351 966 697 738 on WhatsApp as soon as you know. Because the tour is private, Susane adjusts the start time whenever the schedule allows."),
            ("How much is a tuk-tuk tour from the cruise port?", "Between €120 (1 hour, à la carte) and €360 (5 hours), per group of up to 5 people. The 2-hour Historic Centre or Belém tours cost €180. Groups of 6 to 10 people get 2 tuk-tuks and the price doubles."),
            ("Can I cancel if the port call is cancelled?", "Yes. Cancellation is free up to 48 hours before the tour. If your ship does not call in Lisbon, message Susane on WhatsApp."),
        ],
        "cta": "Book a tour that fits your port call", "cta_wa": "Ask on WhatsApp",
        "wa_text": "Hi Susane! We arrive in Lisbon by cruise ship on ... We are ... people and all-aboard is at ...",
        "mobile_from": "from €120", "mobile_btn": "BOOK NOW",
        "img_alt": "Group by the flower-decorated tuk-tuk at the Lisbon cruise terminal, with the ship behind",
    },
    "es": {
        "locale": "es_ES", "home": "Inicio", "tours": "Tours", "crumb": "Terminal de cruceros",
        "title": "Tour en tuk-tuk desde el puerto de cruceros de Lisboa | LisbonTuk4U",
        "desc": "¿Llegas a Lisboa en crucero? Recogida gratuita en la terminal, tour privado en tuk-tuk eléctrico de 1h a 5h, desde 120 € por grupo (hasta 5 personas) y vuelta al barco a tiempo.",
        "h1": "Tuk-tuk desde la terminal de cruceros de Lisboa",
        "sub": "Bajas del barco y Susane te está esperando",
        "summary_title": "En resumen",
        "summary": "LisbonTuk4U recoge a los pasajeros de crucero <strong>en la terminal de cruceros de Lisboa, sin coste</strong>, para un tour <strong>privado</strong> en tuk-tuk 100% eléctrico con Susane, guía certificada. Los tours duran <strong>de 1 a 5 horas</strong> y cuestan <strong>de 120 € a 360 € por grupo</strong> (hasta 5 personas por tuk-tuk, no por persona). La ruta se planifica según la hora de embarque y termina de vuelta en la terminal.",
        "facts": [("Recogida", "Terminal de cruceros, gratis"), ("Duración", "1h a 5h, según la escala"), ("Precio", "120–360 € por grupo"), ("Grupo", "Hasta 5 personas por tuk-tuk"), ("Idiomas", "ES · PT · EN · IT · FR"), ("Cancelación", "Gratis hasta 48h antes")],
        "why_title": "Por qué funciona en una escala",
        "why": [
            ("Sin perder tiempo", "Si tu barco atraca en Santa Apolónia o en Jardim do Tabaco, Alfama está justo al lado. Si atraca en otro muelle, acuerda el punto de encuentro con Susane por WhatsApp."),
            ("Privado", "Solo tu grupo en el tuk-tuk. Las paradas y el ritmo se adaptan a ti — y al horario del barco."),
            ("De vuelta a tiempo", "Susane conoce la ciudad a fondo y planifica la ruta para dejarte en la terminal antes de la hora de embarque."),
        ],
        "steps_title": "Cómo funciona",
        "steps": [
            "Reserva online el tour y la hora de inicio, dejando tiempo para desembarcar.",
            "Susane te escribe por WhatsApp para acordar el punto exacto de encuentro a la salida de la terminal.",
            "Disfruta del tour privado en el tuk-tuk eléctrico, con paradas para fotos.",
            "Vuelves a la terminal de cruceros antes de la hora de embarque.",
        ],
        "pick_title": "Qué tour elegir según tu tiempo en tierra",
        "groups": {"short": "Menos de 4 horas en tierra", "mid": "De 4 a 6 horas en tierra", "long": "Día completo en el puerto"},
        "hours": lambda h: "1h30" if h == 1.5 else f"{int(h)} hora" + ("s" if h > 1 else ""),
        "alc": ("Lisboa a la Carta", "de 1 a 5 horas", "desde 120 €"),
        "per_group": "por grupo",
        "faq_title": "Preguntas frecuentes",
        "faq": [
            ("¿La recogida en la terminal de cruceros tiene coste?", "No. La recogida y la vuelta a la terminal de cruceros de Lisboa son gratuitas en todos los tours."),
            ("¿Llegaré a tiempo al barco?", "El tour se planifica según la hora de embarque y termina en la terminal de cruceros. Al reservar, elige una hora de inicio que deje tiempo para desembarcar y envía a Susane por WhatsApp la hora de embarque del barco."),
            ("¿Y si el barco atraca más tarde?", "Escribe por WhatsApp al +351 966 697 738 en cuanto lo sepas. Como el tour es privado, Susane ajusta la hora de inicio siempre que la agenda lo permita."),
            ("¿Cuánto cuesta un tour en tuk-tuk desde el puerto?", "Entre 120 € (1 hora, a la carta) y 360 € (5 horas), por grupo de hasta 5 personas. Los tours de 2 horas por el Centro Histórico o Belém cuestan 180 €. Los grupos de 6 a 10 personas llevan 2 tuk-tuks y el precio se duplica."),
            ("¿Puedo cancelar si se cancela la escala?", "Sí. La cancelación es gratuita hasta 48 horas antes del tour. Si el barco no hace escala en Lisboa, escribe a Susane por WhatsApp."),
        ],
        "cta": "Reservar un tour a medida de la escala", "cta_wa": "Preguntar por WhatsApp",
        "wa_text": "¡Hola Susane! Llegamos a Lisboa en crucero el día ... Somos ... personas y el embarque es a las ...",
        "mobile_from": "desde 120 €", "mobile_btn": "RESERVAR",
        "img_alt": "Grupo junto al tuk-tuk con flores en la terminal de cruceros de Lisboa, con el barco detrás",
    },
    "it": {
        "locale": "it_IT", "home": "Home", "tours": "Tour", "crumb": "Terminal crociere",
        "title": "Tour in tuk-tuk dal porto crociere di Lisbona | LisbonTuk4U",
        "desc": "Arrivi a Lisbona in crociera? Ritiro gratuito al terminal, tour privato in tuk-tuk elettrico da 1 a 5 ore, da 120 € a gruppo (fino a 5 persone) e ritorno alla nave in tempo.",
        "h1": "Tuk-tuk dal terminal crociere di Lisbona",
        "sub": "Scendi dalla nave e Susane ti sta aspettando",
        "summary_title": "In breve",
        "summary": "LisbonTuk4U ritira i passeggeri delle crociere <strong>al terminal crociere di Lisbona, senza costi</strong>, per un tour <strong>privato</strong> in tuk-tuk 100% elettrico con Susane, guida certificata. I tour durano <strong>da 1 a 5 ore</strong> e costano <strong>da 120 € a 360 € a gruppo</strong> (fino a 5 persone per tuk-tuk, non a persona). Il percorso è pianificato in base all'orario di imbarco e termina di nuovo al terminal.",
        "facts": [("Ritiro", "Terminal crociere, gratuito"), ("Durata", "Da 1 a 5 ore, in base allo scalo"), ("Prezzo", "120–360 € a gruppo"), ("Gruppo", "Fino a 5 persone per tuk-tuk"), ("Lingue", "IT · PT · EN · ES · FR"), ("Cancellazione", "Gratuita fino a 48h prima")],
        "why_title": "Perché funziona durante uno scalo",
        "why": [
            ("Nessun tempo perso", "Se la nave attracca a Santa Apolónia o a Jardim do Tabaco, l'Alfama è proprio accanto. Se attracca altrove, concorda il punto d'incontro con Susane su WhatsApp."),
            ("Privato", "Solo il tuo gruppo sul tuk-tuk. Tappe e ritmo si adattano a te — e all'orario della nave."),
            ("Di ritorno in tempo", "Susane conosce la città a fondo e pianifica il percorso per riportarti al terminal prima dell'orario di imbarco."),
        ],
        "steps_title": "Come funziona",
        "steps": [
            "Prenota online il tour e l'orario di inizio, lasciando il tempo per sbarcare.",
            "Susane ti scrive su WhatsApp per concordare il punto d'incontro esatto all'uscita del terminal.",
            "Goditi il tour privato sul tuk-tuk elettrico, con soste per le foto.",
            "Torni al terminal crociere prima dell'orario di imbarco.",
        ],
        "pick_title": "Quale tour scegliere in base al tempo a terra",
        "groups": {"short": "Meno di 4 ore a terra", "mid": "Da 4 a 6 ore a terra", "long": "Giornata intera in porto"},
        "hours": lambda h: "1h30" if h == 1.5 else (f"{int(h)} ore" if h > 1 else "1 ora"),
        "alc": ("Lisbona à la Carte", "da 1 a 5 ore", "da 120 €"),
        "per_group": "a gruppo",
        "faq_title": "Domande frequenti",
        "faq": [
            ("Il ritiro al terminal crociere ha un costo?", "No. Il ritiro e il ritorno al terminal crociere di Lisbona sono gratuiti per ogni tour."),
            ("Tornerò alla nave in tempo?", "Il tour è pianificato in base all'orario di imbarco e termina al terminal crociere. Al momento della prenotazione scegli un orario di inizio che lasci il tempo per sbarcare e comunica a Susane su WhatsApp l'orario di imbarco della nave."),
            ("E se la nave attracca in ritardo?", "Scrivi su WhatsApp al +351 966 697 738 appena lo sai. Essendo un tour privato, Susane adatta l'orario di inizio quando l'agenda lo permette."),
            ("Quanto costa un tour in tuk-tuk dal porto?", "Tra 120 € (1 ora, à la carte) e 360 € (5 ore), a gruppo fino a 5 persone. I tour di 2 ore nel Centro Storico o a Belém costano 180 €. I gruppi da 6 a 10 persone usano 2 tuk-tuk e il prezzo raddoppia."),
            ("Posso cancellare se lo scalo viene annullato?", "Sì. La cancellazione è gratuita fino a 48 ore prima del tour. Se la nave non fa scalo a Lisbona, scrivi a Susane su WhatsApp."),
        ],
        "cta": "Prenota un tour su misura per lo scalo", "cta_wa": "Chiedi su WhatsApp",
        "wa_text": "Ciao Susane! Arriviamo a Lisbona in crociera il giorno ... Siamo ... persone e l'imbarco è alle ...",
        "mobile_from": "da 120 €", "mobile_btn": "PRENOTA",
        "img_alt": "Gruppo accanto al tuk-tuk fiorito al terminal crociere di Lisbona, con la nave alle spalle",
    },
    "fr": {
        "locale": "fr_FR", "home": "Accueil", "tours": "Balades", "crumb": "Terminal de croisière",
        "title": "Balade en tuk-tuk depuis le port de croisière de Lisbonne | LisbonTuk4U",
        "desc": "Vous arrivez à Lisbonne en croisière ? Prise en charge gratuite au terminal, balade privée en tuk-tuk électrique de 1h à 5h, dès 120 € par groupe (jusqu'à 5 personnes), retour au navire à l'heure.",
        "h1": "Tuk-tuk depuis le terminal de croisière de Lisbonne",
        "sub": "Descendez du navire, Susane vous attend",
        "summary_title": "En bref",
        "summary": "LisbonTuk4U prend en charge les passagers de croisière <strong>au terminal de croisière de Lisbonne, sans frais</strong>, pour une balade <strong>privée</strong> en tuk-tuk 100 % électrique avec Susane, guide certifiée. Les balades durent <strong>de 1 à 5 heures</strong> et coûtent <strong>de 120 € à 360 € par groupe</strong> (jusqu'à 5 personnes par tuk-tuk, pas par personne). L'itinéraire est organisé autour de l'heure de retour à bord et se termine au terminal.",
        "facts": [("Prise en charge", "Terminal de croisière, gratuite"), ("Durée", "1h à 5h, selon l'escale"), ("Prix", "120–360 € par groupe"), ("Groupe", "Jusqu'à 5 personnes par tuk-tuk"), ("Langues", "FR · PT · EN · ES · IT"), ("Annulation", "Gratuite jusqu'à 48h avant")],
        "why_title": "Pourquoi c'est idéal pendant une escale",
        "why": [
            ("Pas de temps perdu", "Si votre navire accoste à Santa Apolónia ou à Jardim do Tabaco, l'Alfama est juste à côté. S'il accoste ailleurs, convenez du point de rendez-vous avec Susane sur WhatsApp."),
            ("Privée", "Seulement votre groupe à bord. Les arrêts et le rythme s'adaptent à vous — et à l'horaire du navire."),
            ("De retour à l'heure", "Susane connaît la ville par cœur et prévoit l'itinéraire pour vous déposer au terminal avant l'heure de retour à bord."),
        ],
        "steps_title": "Comment ça marche",
        "steps": [
            "Réservez en ligne la balade et l'heure de départ, en laissant le temps de débarquer.",
            "Susane vous écrit sur WhatsApp pour convenir du point de rendez-vous exact à la sortie du terminal.",
            "Profitez de la balade privée en tuk-tuk électrique, avec des arrêts photo.",
            "Vous êtes déposé au terminal de croisière avant l'heure de retour à bord.",
        ],
        "pick_title": "Quelle balade choisir selon votre temps à terre",
        "groups": {"short": "Moins de 4 heures à terre", "mid": "De 4 à 6 heures à terre", "long": "Journée complète au port"},
        "hours": lambda h: "1h30" if h == 1.5 else f"{int(h)} heure" + ("s" if h > 1 else ""),
        "alc": ("Lisbonne à la Carte", "de 1 à 5 heures", "dès 120 €"),
        "per_group": "par groupe",
        "faq_title": "Questions fréquentes",
        "faq": [
            ("La prise en charge au terminal de croisière est-elle payante ?", "Non. La prise en charge et le retour au terminal de croisière de Lisbonne sont gratuits pour toutes les balades."),
            ("Serai-je de retour au navire à temps ?", "La balade est organisée autour de l'heure de retour à bord et se termine au terminal de croisière. En réservant, choisissez une heure de départ qui laisse le temps de débarquer et envoyez à Susane, sur WhatsApp, l'heure de retour à bord du navire."),
            ("Et si le navire accoste en retard ?", "Écrivez sur WhatsApp au +351 966 697 738 dès que vous le savez. La balade étant privée, Susane ajuste l'heure de départ dès que l'agenda le permet."),
            ("Combien coûte une balade en tuk-tuk depuis le port ?", "Entre 120 € (1 heure, à la carte) et 360 € (5 heures), par groupe jusqu'à 5 personnes. Les balades de 2 heures dans le Centre historique ou à Belém coûtent 180 €. Les groupes de 6 à 10 personnes ont 2 tuk-tuks et le prix double."),
            ("Puis-je annuler si l'escale est annulée ?", "Oui. L'annulation est gratuite jusqu'à 48 heures avant la balade. Si le navire ne fait pas escale à Lisbonne, écrivez à Susane sur WhatsApp."),
        ],
        "cta": "Réserver une balade adaptée à l'escale", "cta_wa": "Demander sur WhatsApp",
        "wa_text": "Bonjour Susane ! Nous arrivons à Lisbonne en croisière le ... Nous sommes ... personnes et le retour à bord est à ...",
        "mobile_from": "dès 120 €", "mobile_btn": "RÉSERVER",
        "img_alt": "Groupe à côté du tuk-tuk fleuri au terminal de croisière de Lisbonne, avec le navire derrière",
    },
}

SIDE = {'pt': ('Terminal de cruzeiros', ['Recolha grátis no terminal', 'Tuk-tuk elétrico 100% privativo', 'Regresso antes do embarque', 'Cancelamento grátis até 48h']), 'en': ('Cruise port', ['Free pickup at the terminal', '100% private electric tuk-tuk', 'Back before all-aboard', 'Free cancellation up to 48h']), 'es': ('Terminal de cruceros', ['Recogida gratis en la terminal', 'Tuk-tuk eléctrico 100% privado', 'Vuelta antes del embarque', 'Cancelación gratis hasta 48h']), 'it': ('Terminal crociere', ['Ritiro gratuito al terminal', 'Tuk-tuk elettrico 100% privato', "Ritorno prima dell'imbarco", 'Cancellazione gratuita fino a 48h']), 'fr': ('Terminal de croisière', ['Prise en charge gratuite au terminal', 'Tuk-tuk électrique 100 % privé', "Retour avant l'heure d'embarquement", "Annulation gratuite jusqu'à 48h"])}


def page_path(lang, slug=SLUG):
    return os.path.join(ROOT, "tours" if lang == "pt" else os.path.join(lang, "tours"), slug + ".html")


def page_url(lang, slug=SLUG):
    return f"{BASE}/{'' if lang == 'pt' else lang + '/'}tours/{slug}.html"


def strip(s):
    return re.sub(r"<[^>]+>", "", s)


def tour_name(lang, slug):
    html = open(page_path(lang, slug), encoding="utf-8").read()
    return strip(re.search(r'<h1 class="td-hero-title">(.*?)</h1>', html, re.S).group(1)).strip()


def eur(lang, v):
    return f"€{v}" if lang in ("pt", "en") else f"{v} €"


def build(lang):
    c = C[lang]
    src = open(page_path(lang, "belem"), encoding="utf-8").read()
    url = page_url(lang)

    gtag = re.search(r'<script async src="https://www.googletagmanager.com.*?</script>\s*<script>.*?</script>', src, re.S).group(0)
    clarity = re.search(r"<!-- Microsoft Clarity -->.*?</script>", src, re.S).group(0)
    fonts = "\n    ".join(re.findall(r'<link rel="preload" href="/assets/fonts/[^>]+>', src))
    css = "\n    ".join(re.findall(r'<link rel="stylesheet" href="[^"]*(?:index|tour-detail)\.css[^"]*">', src))
    body_top = src[src.index("<body>"): src.index('<nav class="td-breadcrumb"')]
    # O cabeçalho e o menu vêm da página de Belém: os links de língua têm de apontar para esta página.
    body_top = re.sub(r'(<a href="(?:[^"]*/)?)belem\.html(" class="lang-(?:dropdown|grid)-item)', rf"\g<1>{SLUG}.html\g<2>", body_top)
    footer_on = src[src.index('<footer class="site-footer">'): src.index('<div class="td-mobile-cta"')]
    tail = src[src.index('<div class="booking-overlay"'):]

    hreflang = "\n    ".join(
        f'<link rel="alternate" hreflang="{l}" href="{page_url(l)}">' for l in LANGS
    ) + f'\n    <link rel="alternate" hreflang="x-default" href="{page_url("pt")}">'

    # ── JSON-LD ───────────────────────────────────────────────
    faq_ld = [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in c["faq"]]
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "TouristTrip",
                "@id": f"{url}#trip",
                "name": c["h1"],
                "description": strip(c["summary"]),
                "url": url,
                "image": f"{BASE}/assets/img/{HERO}",
                "inLanguage": lang,
                "touristType": ["Cruise passengers", "Sightseeing"],
                "provider": {"@type": "TravelAgency", "@id": f"{BASE}/#agency", "name": "LisbonTuk4U", "url": BASE, "telephone": "+351966697738"},
                "offers": {"@type": "AggregateOffer", "lowPrice": "120", "highPrice": "360", "priceCurrency": "EUR", "availability": "https://schema.org/InStock", "url": url},
                "subTrip": [{"@type": "TouristTrip", "name": tour_name(lang, s), "url": page_url(lang, s)} for _, g in GROUPS for s, _, _ in g],
            },
            {"@type": "FAQPage", "@id": f"{url}#faq", "mainEntity": faq_ld},
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": c["home"], "item": f"{BASE}/{'' if lang == 'pt' else lang + '/'}"},
                    {"@type": "ListItem", "position": 2, "name": c["tours"], "item": f"{BASE}/{'' if lang == 'pt' else lang + '/'}#passeios"},
                    {"@type": "ListItem", "position": 3, "name": c["crumb"], "item": url},
                ],
            },
        ],
    }

    # ── Miolo ─────────────────────────────────────────────────
    facts = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in c["facts"])
    why = "".join(f'<div class="td-port-why-item"><h3>{t}</h3><p>{p}</p></div>' for t, p in c["why"])
    steps = "".join(f"<li>{s}</li>" for s in c["steps"])
    groups = ""
    for key, items in GROUPS:
        cards = ""
        for slug, h, p in items:
            if slug == "a-la-carte":
                name, dur, price = c["alc"]
            else:
                name, dur, price = tour_name(lang, slug), c["hours"](h), eur(lang, p)
            cards += f"""
                    <a href="{slug}.html" class="td-related-card">
                        <img class="td-related-card-img" src="../{'' if lang == 'pt' else '../'}assets/img/tour-{slug}.webp" alt="{name}" loading="lazy">
                        <div class="td-related-card-body">
                            <div class="td-related-card-meta"><span>{dur}</span></div>
                            <div class="td-related-card-name">{name}</div>
                            <div class="td-related-card-price">{price} <small>{c['per_group']}</small></div>
                        </div>
                    </a>"""
        groups += f"""
            <h3 class="td-port-group-title">{c['groups'][key]}</h3>
            <div class="td-related-grid">{cards}
            </div>"""
    faq_items = "\n".join(f'                    <details class="td-faq-item"><summary>{q}</summary><p>{a}</p></details>' for q, a in c["faq"])
    chevron = '<svg class="td-accordion-chevron" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="6 9 12 15 18 9"/></svg>'
    wa_href = f"https://wa.me/{WA}?text=" + c["wa_text"].replace(" ", "%20").replace("!", "%21").replace("?", "%3F")
    img = f"../{'' if lang == 'pt' else '../'}assets/img/{HERO}"
    home = "../index.html"

    main = f"""<nav class="td-breadcrumb" aria-label="Breadcrumb">
        <a href="{home}">{c['home']}</a>
        <span class="td-breadcrumb-sep">›</span>
        <a href="{home}#passeios">{c['tours']}</a>
        <span class="td-breadcrumb-sep">›</span>
        <span>{c['crumb']}</span>
    </nav>

    <section class="td-hero">
        <img id="td-hero-img" class="td-hero-img" src="{img}" alt="{c['img_alt']}" fetchpriority="high" width="900" height="675">
        <div class="td-hero-overlay"></div>
        <div class="td-hero-content">
            <h1 class="td-hero-title">{c['h1']}</h1>
            <p class="td-hero-subtitle">{c['sub']}</p>
        </div>
    </section>

    <div class="td-layout td-port">
        <div class="td-content">
            <section class="td-geo-summary" aria-labelledby="td-geo-summary-title">
                <h2 id="td-geo-summary-title" class="td-geo-title">{c['summary_title']}</h2>
                <p class="td-geo-text">{c['summary']}</p>
                <dl class="td-geo-facts">{facts}</dl>
            </section>
            <div class="td-port-actions">
                <button class="btn btn-primary btn-large" onclick="openBookingOverlay('a-la-carte')">{c['cta']}</button>
                <a class="btn btn-secondary btn-large track-whatsapp-click" href="{wa_href}" target="_blank" rel="noopener noreferrer">{c['cta_wa']}</a>
            </div>

            <h2 class="td-port-h2">{c['why_title']}</h2>
            <div class="td-port-why">{why}</div>

            <h2 class="td-port-h2">{c['steps_title']}</h2>
            <ol class="td-port-steps">{steps}</ol>

            <h2 class="td-port-h2">{c['pick_title']}</h2>{groups}

            <details class="td-accordion td-faq" open>
                <summary>{c['faq_title']} {chevron}</summary>
                <div class="td-accordion-body">
{faq_items}
                </div>
            </details>
        </div>
        <aside class="td-checkout-sidebar">
            <div class="td-checkout-card">
                <div class="td-checkout-tour-name">{SIDE[lang][0]}</div>
                <div class="td-checkout-price-row">
                    <span class="td-checkout-price">{c['mobile_from']}</span>
                    <span class="td-checkout-price-note">{c['per_group']}</span>
                </div>
                <div class="td-checkout-divider"></div>
                <ul class="td-checkout-guarantees">{''.join(f'<li>{CHECK} {g}</li>' for g in SIDE[lang][1])}</ul>
                <button class="btn btn-primary btn-block btn-large td-checkout-btn" onclick="openBookingOverlay('a-la-carte')">{c['mobile_btn']}</button>
            </div>
        </aside>
    </div>

    """

    mobile = f"""<div class="td-mobile-cta" id="td-mobile-cta">
        <div class="td-mobile-cta-price">
            <span class="price-amount">{c['mobile_from']}</span>
            <span class="price-note">{c['per_group']}</span>
        </div>
        <button class="btn btn-primary btn-sm" onclick="openBookingOverlay('a-la-carte')">{c['mobile_btn']}</button>
    </div>

    """

    html = f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{c['title']}</title>
    <meta name="description" content="{c['desc']}">
    <meta name="robots" content="index, follow">

    <link rel="canonical" href="{url}">

    <meta property="og:type" content="website">
    <meta property="og:site_name" content="LisbonTuk4U">
    <meta property="og:url" content="{url}">
    <meta property="og:title" content="{c['title']}">
    <meta property="og:description" content="{c['desc']}">
    <meta property="og:image" content="{BASE}/assets/img/gallery/terminal-cruzeiros.webp">
    <meta property="og:image:alt" content="{c['img_alt']}">
    <meta property="og:locale" content="{c['locale']}">
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="{c['title']}">
    <meta name="twitter:description" content="{c['desc']}">
    <meta name="twitter:image" content="{BASE}/assets/img/gallery/terminal-cruzeiros.webp">

    {gtag}

    {hreflang}

    <link rel="icon" type="image/png" href="{'../' if lang == 'pt' else '../../'}favicon.png">
    <link rel="apple-touch-icon" href="{'../' if lang == 'pt' else '../../'}apple-touch-icon.png">

    {fonts}

    {css}

    <script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=2)}
    </script>
    {clarity}
</head>
{body_top}{main}{footer_on}{mobile}{tail}"""
    open(page_path(lang), "w", encoding="utf-8", newline="\n").write(html)


if __name__ == "__main__":
    for lang in LANGS:
        build(lang)
    print("cruise-port: 5 paginas geradas")
