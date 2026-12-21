"""
Le a tabela de precos de supabase/functions/_shared/pricing.ts (a fonte unica)
para os geradores em Python (geo_enrich.py, build_cruise_page.py) nao terem
uma copia escrita a mao que pode divergir.

    from pricing_source import load_tours
    TOURS = load_tours()
    # {"belem": {"name": "Belém", "price": 180, "hours": 2}, ...,
    #  "a-la-carte": {"name": ..., "price": None, "hours": None, "options": {1: 120, ...}}}
"""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PRICING_TS = os.path.join(ROOT, "supabase", "functions", "_shared", "pricing.ts")


def _num(s):
    f = float(s)
    return int(f) if f.is_integer() else f


def load_tours(path=PRICING_TS):
    src = open(path, encoding="utf-8").read()
    block = re.search(r"TOUR_PRICING[^=]*=\s*\{(.*?)\n\};", src, re.S)
    if not block:
        raise SystemExit(f"Nao encontrei TOUR_PRICING em {path}")
    tours = {}
    # cada entrada: "slug": { ... },  (o objeto pode ocupar varias linhas)
    for m in re.finditer(r'"([a-z-]+)"\s*:\s*\{(.*?)\}\s*,\s*(?=\n\s*"|\n?$)', block.group(1) + "\n", re.S):
        slug, body = m.group(1), m.group(2) + "}"
        name = re.search(r'name:\s*"([^"]+)"', body).group(1)
        if re.search(r"isALaCarte:\s*true", body):
            opts = re.search(r"durationOptions:\s*\{([^}]*)\}", body).group(1)
            options = {_num(h): _num(p) for h, p in re.findall(r"([\d.]+)\s*:\s*([\d.]+)", opts)}
            tours[slug] = {"name": name, "price": None, "hours": None, "options": options}
        else:
            price = _num(re.search(r"basePrice:\s*([\d.]+)", body).group(1))
            hours = _num(re.search(r"durationHours:\s*([\d.]+)", body).group(1))
            tours[slug] = {"name": name, "price": price, "hours": hours}
    if len(tours) < 2:
        raise SystemExit(f"So li {len(tours)} tours de {path}: o formato mudou?")
    return tours


if __name__ == "__main__":
    for k, v in load_tours().items():
        print(k, v)
