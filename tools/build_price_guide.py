"""
Gera o guia de precos do blog (PT e EN):
  /blog/precos-tuk-tuk-lisboa.html  e  /en/blog/lisbon-tuk-tuk-prices.html

Header, footer e scripts vem do artigo de Belem de cada lingua; os precos vem de
supabase/functions/_shared/pricing.ts. Correr depois de mudar precos.

Uso:  python tools/build_price_guide.py
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://lisbontuk4u.com"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pricing_source import load_tours

PUBLISHED = "2026-12-31"
MODIFIED = "2026-12-31"
SLUGS = {"pt": "precos-tuk-tuk-lisboa.html", "en": "lisbon-tuk-tuk-prices.html"}
SOURCE = {"pt": "o-que-ver-em-belem-um-dia.html", "en": "what-to-see-in-belem-lisbon.html"}
IMG = "gallery/susane-ao-volante.webp"

TOURS = load_tours()
P = {float(h): int(v) for h, v in TOURS["a-la-carte"]["options"].items()}
P[1.5] = int(TOURS["lisboa-autentica"]["price"])
LOW, HIGH = min(P.values()), max(P.values())


def each(total, n, lang):
    v = total / n
    s = f"{v:.0f}" if v == int(v) else f"{v:.2f}"
    return "€" + (s.replace(".", ",") if lang == "pt" else s)


def table(lang):
    head = {
        "pt": ("Duração", "Preço por tuk-tuk", "2 pessoas", "4 pessoas", "5 pessoas"),
        "en": ("Duration", "Price per tuk-tuk", "2 people", "4 people", "5 people"),
    }[lang]
    rows = ""
    for h in sorted(P):
        if h == 1.5:
            dur = "1h30"
        else:
            unit = ("hora" if h == 1 else "horas") if lang == "pt" else ("hour" if h == 1 else "hours")
            dur = f"{int(h)} {unit}"
        cells = "".join(f"<td>{each(P[h], n, lang)}</td>" for n in (2, 4, 5))
        rows += f'\n                    <tr><th scope="row">{dur}</th><td><strong>€{P[h]}</strong></td>{cells}</tr>'
    ths = "".join(f'<th scope="col">{x}</th>' for x in head)
    return f"""<div class="price-table-wrap" tabindex="0" role="region" aria-label="{head[1]}">
                <table class="price-table">
                    <thead><tr>{ths}</tr></thead>
                    <tbody>{rows}
                    </tbody>
                </table>
            </div>"""


T = {
    "pt": {
        "title": "Quanto Custa um Tuk-Tuk em Lisboa? Preços e Dicas",
        "h1": "Quanto Custa um Tuk-Tuk em Lisboa?",
        "desc": f"Preços de um passeio privado de tuk-tuk em Lisboa, por grupo e por pessoa: de €{LOW} (1 hora) a €{HIGH} (5 horas). O que está incluído e o que perguntar antes de pagar.",
        "eyebrow": "Preços", "crumb": "Preços de tuk-tuk",
        "meta": "Por LisbonTuk4U · Atualizado em dezembro de 2026 · 4 min de leitura",
        "alt": "Susane ao volante do tuk-tuk em Lisboa",
        "body": f"""
            <p><strong>Na LisbonTuk4U, um passeio privado de tuk-tuk em Lisboa custa de €{LOW} por 1 hora a €{HIGH} por 5 horas.</strong> O preço é por tuk-tuk, até 5 pessoas, e não por pessoa. Inclui guia certificada e recolha gratuita no alojamento em Lisboa.</p>

            <h2>Preço por tuk-tuk e por pessoa</h2>
            <p>O valor é o mesmo para duas ou para cinco pessoas. Por isso, quanto maior o grupo, menos paga cada um:</p>
            {table("pt")}
            <p>A opção de 1h30 é o tour <a href="../tours/lisboa-autentica.html">Lisboa Autêntica</a>. Para grupos de 6 a 10 pessoas são precisos 2 tuk-tuks e o preço duplica.</p>

            <h2>O que está incluído</h2>
            <ul>
                <li>Tuk-tuk 100% elétrico só para o seu grupo</li>
                <li>Guia certificada, a Susane, em português, inglês, espanhol, italiano ou francês</li>
                <li>Recolha e regresso ao alojamento em Lisboa ou ao terminal de cruzeiros, sem custo extra</li>
                <li>Cancelamento gratuito até 48 horas antes</li>
            </ul>
            <p>Não estão incluídos os bilhetes dos monumentos, as refeições nem a recolha fora de Lisboa. A gorjeta é opcional.</p>

            <h2>Porque é que os preços variam tanto?</h2>
            <p>Há passeios mais baratos do que o nosso, e dois preços iguais podem não comprar a mesma coisa. Antes de pagar, a quem quer que seja, pergunte:</p>
            <ul>
                <li><strong>O preço é por pessoa ou por veículo?</strong> É a diferença que mais engana.</li>
                <li><strong>Quantas pessoas cabem?</strong> O número de lugares muda de operador para operador.</li>
                <li><strong>O passeio é privado ou partilhado?</strong></li>
                <li><strong>A recolha no hotel está incluída ou é paga à parte?</strong></li>
                <li><strong>Quem conduz é também guia certificado?</strong> E em que língua fala?</li>
                <li><strong>Até quando posso cancelar sem pagar?</strong></li>
            </ul>

            <h2>Reservar antes ou apanhar na rua?</h2>
            <p>Na rua decide-se no momento, mas convém combinar o preço total, a duração e o percurso antes de subir. Reservando antes, sabe quanto paga, a que horas começa e em que língua é a visita, o que ajuda quando tem pouco tempo ou chega de cruzeiro.</p>

            <h2>Vale a pena?</h2>
            <p>Depende do que procura. Se gosta de andar e tem dias livres, Lisboa vê-se bem a pé, e o elétrico é muito mais barato. O tuk-tuk privado compensa quando tem poucas horas, quando as colinas são um problema ou quando quer um guia só para o seu grupo.</p>

            <h2>Que duração escolher</h2>
            <ul>
                <li><strong>2 horas (€{P[2]}):</strong> uma zona, o <a href="../tours/centro-historico.html">Centro Histórico</a> ou <a href="../tours/belem.html">Belém</a>.</li>
                <li><strong>3 horas (€{P[3]}):</strong> os <a href="../tours/miradouros.html">miradouros de Lisboa</a>.</li>
                <li><strong>4 horas (€{P[4]}):</strong> o <a href="../tours/half-day.html">Half Day</a>, o mais escolhido, junta Alfama e Belém.</li>
                <li><strong>5 horas (€{P[5]}):</strong> o <a href="../tours/full-lisboa.html">Full Lisboa</a>.</li>
                <li><strong>De cruzeiro:</strong> veja os <a href="../tours/cruise-port.html">tours a partir do terminal</a>.</li>
            </ul>

            <div class="blog-cta-box">
                <img src="../assets/img/tour-a-la-carte.webp" alt="Tour Lisboa à la Carte" loading="lazy">
                <div class="blog-cta-box-body">
                    <p class="blog-cta-box-title">Lisboa à la Carte — de €{LOW} a €{HIGH} por grupo</p>
                    <p class="blog-cta-box-text">Escolhe a duração, de 1 a 5 horas, e a Susane desenha o percurso consigo.</p>
                </div>
                <a href="../tours/a-la-carte.html" class="btn btn-primary">Ver o tour</a>
            </div>

            <div class="blog-related">
                <p class="blog-related-title">Continue a explorar</p>
                <div class="blog-related-list">
                    <a href="o-que-ver-em-belem-um-dia.html">O que ver em Belém num só dia</a>
                    <a href="guia-alfama-lisboa.html">Guia definitivo de Alfama</a>
                    <a href="melhores-miradouros-lisboa.html">Os 10 melhores miradouros de Lisboa</a>
                </div>
            </div>
        """,
    },
    "en": {
        "title": "How Much Is a Tuk-Tuk Tour in Lisbon? Prices & Tips",
        "h1": "How Much Is a Tuk-Tuk Tour in Lisbon?",
        "desc": f"What a private tuk-tuk tour in Lisbon costs, per group and per person: from €{LOW} (1 hour) to €{HIGH} (5 hours). What is included and what to ask before you pay.",
        "eyebrow": "Prices", "crumb": "Tuk-tuk prices",
        "meta": "By LisbonTuk4U · Updated December 2026 · 4 min read",
        "alt": "Susane driving her tuk-tuk in Lisbon",
        "body": f"""
            <p><strong>At LisbonTuk4U, a private tuk-tuk tour in Lisbon costs from €{LOW} for 1 hour to €{HIGH} for 5 hours.</strong> The price is per tuk-tuk, for up to 5 people, not per person. It includes a certified guide and free pick-up at your accommodation in Lisbon.</p>

            <h2>Price per tuk-tuk and per person</h2>
            <p>The price is the same for two people or for five, so the bigger the group, the less each person pays:</p>
            {table("en")}
            <p>The 1h30 option is the <a href="../tours/lisboa-autentica.html">Authentic Lisbon</a> tour. Groups of 6 to 10 people need 2 tuk-tuks, and the price doubles.</p>

            <h2>What is included</h2>
            <ul>
                <li>A 100% electric tuk-tuk just for your group</li>
                <li>Susane, a certified guide, in English, Portuguese, Spanish, Italian or French</li>
                <li>Pick-up and drop-off at your accommodation in Lisbon or the cruise terminal, at no extra cost</li>
                <li>Free cancellation up to 48 hours before</li>
            </ul>
            <p>Monument tickets, meals and pick-up outside Lisbon are not included. Tips are optional.</p>

            <h2>Why do prices vary so much?</h2>
            <p>You will find cheaper tours than ours, and two identical prices may not buy the same thing. Before you pay anyone, ask:</p>
            <ul>
                <li><strong>Is the price per person or per vehicle?</strong> This is the most common source of confusion.</li>
                <li><strong>How many people fit?</strong> The number of seats changes from one operator to another.</li>
                <li><strong>Is the tour private or shared?</strong></li>
                <li><strong>Is hotel pick-up included or charged separately?</strong></li>
                <li><strong>Is the driver also a certified guide?</strong> And in which language?</li>
                <li><strong>Until when can I cancel for free?</strong></li>
            </ul>

            <h2>Book ahead or hire one on the street?</h2>
            <p>On the street you decide on the spot, but agree the total price, the duration and the route before you get in. If you book ahead, you know what you will pay, when you start and which language the tour is in, which helps when time is short or you arrive by cruise ship.</p>

            <h2>Is it worth it?</h2>
            <p>It depends on what you want. If you enjoy walking and have a few free days, Lisbon is lovely on foot, and the tram is far cheaper. A private tuk-tuk makes sense when you only have a few hours, when the hills are a problem, or when you want a guide just for your group.</p>

            <h2>Which duration to choose</h2>
            <ul>
                <li><strong>2 hours (€{P[2]}):</strong> one area, either the <a href="../tours/centro-historico.html">Historic Centre</a> or <a href="../tours/belem.html">Belém</a>.</li>
                <li><strong>3 hours (€{P[3]}):</strong> <a href="../tours/miradouros.html">Lisbon's viewpoints</a>.</li>
                <li><strong>4 hours (€{P[4]}):</strong> the <a href="../tours/half-day.html">Half Day</a>, our most popular tour, combines Alfama and Belém.</li>
                <li><strong>5 hours (€{P[5]}):</strong> the <a href="../tours/full-lisboa.html">Full Lisbon</a> tour.</li>
                <li><strong>Arriving by cruise:</strong> see our <a href="../tours/cruise-port.html">tours from the cruise port</a>.</li>
            </ul>

            <div class="blog-cta-box">
                <img src="../../assets/img/tour-a-la-carte.webp" alt="Lisbon à la Carte tour" loading="lazy">
                <div class="blog-cta-box-body">
                    <p class="blog-cta-box-title">Lisbon à la Carte — €{LOW} to €{HIGH} per group</p>
                    <p class="blog-cta-box-text">Choose the duration, from 1 to 5 hours, and Susane plans the route with you.</p>
                </div>
                <a href="../tours/a-la-carte.html" class="btn btn-primary">See the tour</a>
            </div>

            <div class="blog-related">
                <p class="blog-related-title">Keep exploring</p>
                <div class="blog-related-list">
                    <a href="what-to-see-in-belem-lisbon.html">What to see in Belém in one day</a>
                    <a href="alfama-lisbon-guide.html">The ultimate guide to Alfama</a>
                    <a href="best-viewpoints-lisbon.html">The 10 best viewpoints in Lisbon</a>
                </div>
            </div>
        """,
    },
}

STYLE = """    <style>
        .price-table-wrap { overflow-x: auto; margin: 0 0 1.25rem; }
        .price-table { width: 100%; border-collapse: collapse; font-size: 0.95rem; }
        .price-table th, .price-table td { padding: 0.7rem 0.6rem; text-align: left; border-bottom: 1px solid #E3E8EC; white-space: nowrap; }
        .price-table thead th { white-space: normal; vertical-align: bottom; }
    </style>
"""


def one(pattern, repl, html):
    out, n = re.subn(pattern, lambda _: repl, html, count=1, flags=re.S)
    assert n == 1, pattern
    return out


def build(lang):
    t = T[lang]
    folder = os.path.join(ROOT, "blog") if lang == "pt" else os.path.join(ROOT, "en", "blog")
    html = open(os.path.join(folder, SOURCE[lang]), encoding="utf-8").read()
    for l in SLUGS:  # canonical, hreflang e seletor de lingua
        html = html.replace(SOURCE[l], SLUGS[l])
    root_url = f"{BASE}/" if lang == "pt" else f"{BASE}/en/"
    url = f"{root_url}blog/{SLUGS[lang]}"
    img = f"{BASE}/assets/img/{IMG}"

    html = one(r"<title>.*?</title>", f"<title>{t['title']} | LisbonTuk4U</title>", html)
    html = one(r'<meta name="description"[^>]*>', f'<meta name="description" content="{t["desc"]}">', html)
    for attr in ('property="og:', 'name="twitter:'):
        for key, val in (("title", t["title"]), ("description", t["desc"]), ("image", img)):
            html = one(rf'<meta {attr}{key}"[^>]*>', f'<meta {attr}{key}" content="{val}">', html)

    agency = {"@type": "TravelAgency", "@id": f"{BASE}/#agency", "name": "LisbonTuk4U", "url": BASE}
    article = {
        "@context": "https://schema.org", "@type": "Article", "headline": t["h1"], "description": t["desc"],
        "image": img, "author": agency, "publisher": agency,
        "datePublished": PUBLISHED, "dateModified": MODIFIED,
        "inLanguage": "pt-PT" if lang == "pt" else "en", "mainEntityOfPage": url,
    }
    crumbs = {
        "@context": "https://schema.org", "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": u}
            for i, (n, u) in enumerate([("Início" if lang == "pt" else "Home", root_url), ("Blog", root_url + "blog/"), (t["h1"], url)])
        ],
    }
    lds = "\n    ".join(
        f'<script type="application/ld+json">\n{json.dumps(d, ensure_ascii=False, indent=2)}\n    </script>' for d in (article, crumbs)
    )
    first = html.index('<script type="application/ld+json">')
    last = html.index("</script>", html.rindex('<script type="application/ld+json">')) + len("</script>")
    html = html[:first] + lds + html[last:]
    html = html.replace("</head>", STYLE + "</head>", 1)

    html = one(r'(?<=<span class="td-breadcrumb-sep">›</span>\n        )<span>.*?</span>(?=\s*</nav>)', f"<span>{t['crumb']}</span>", html)
    up = "../" if lang == "pt" else "../../"
    html = one(r'<img class="blog-hero-img"[^>]*>', f'<img class="blog-hero-img" src="{up}assets/img/{IMG}" alt="{t["alt"]}" fetchpriority="high">', html)
    html = one(r'<span class="blog-hero-eyebrow">.*?</span>', f'<span class="blog-hero-eyebrow">{t["eyebrow"]}</span>', html)
    html = one(r'<h1 class="blog-hero-title">.*?</h1>', f'<h1 class="blog-hero-title">{t["h1"]}</h1>', html)
    html = one(r'<p class="blog-hero-meta">.*?</p>', f'<p class="blog-hero-meta">{t["meta"]}</p>', html)
    html = one(r'<article class="blog-article-wrap">.*?</article>', f'<article class="blog-article-wrap">{t["body"]}</article>', html)
    open(os.path.join(folder, SLUGS[lang]), "w", encoding="utf-8", newline="\n").write(html)


if __name__ == "__main__":
    for lang in T:
        build(lang)
    print("guia de precos: 2 paginas geradas")
