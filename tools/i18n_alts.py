"""Traduz os alt das imagens das paginas de tour EN/ES/IT/FR (vinham em PT)."""
import glob, re, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# frase PT -> (en, es, it, fr)
TR = {
    "A Susane ao volante": ("Susane at the wheel", "Susane al volante", "Susane alla guida", "Susane au volant"),
    "A Susane no Rossio": ("Susane in Rossio square", "Susane en el Rossio", "Susane al Rossio", "Susane sur la place du Rossio"),
    "Alfama e o Tejo": ("Alfama and the Tagus river", "Alfama y el río Tajo", "Alfama e il fiume Tago", "L'Alfama et le Tage"),
    "Castelo de São Jorge": ("São Jorge Castle", "Castillo de San Jorge", "Castello di São Jorge", "Château de Saint-Georges"),
    "Família em tour": ("Family on a tuk-tuk tour", "Familia en el tour en tuk-tuk", "Famiglia in tour in tuk-tuk", "Famille en balade en tuk-tuk"),
    "Gargalhadas a bordo": ("Laughter on board the tuk-tuk", "Risas a bordo del tuk-tuk", "Risate a bordo del tuk-tuk", "Éclats de rire à bord du tuk-tuk"),
    "Grupo no mural de Fernando Pessoa": ("Group at the Fernando Pessoa mural", "Grupo en el mural de Fernando Pessoa", "Gruppo al murale di Fernando Pessoa", "Groupe devant la fresque de Fernando Pessoa"),
    "Miradouro da Graça": ("Graça viewpoint", "Mirador de Graça", "Belvedere di Graça", "Belvédère de Graça"),
    "Padrão dos Descobrimentos": ("Monument to the Discoveries", "Monumento a los Descubrimientos", "Monumento alle Scoperte", "Monument aux Découvertes"),
    "Pôr do sol no Tejo": ("Sunset over the Tagus river", "Atardecer sobre el Tajo", "Tramonto sul Tago", "Coucher de soleil sur le Tage"),
    "São Vicente de Fora": ("São Vicente de Fora monastery", "Monasterio de São Vicente de Fora", "Monastero di São Vicente de Fora", "Monastère de São Vicente de Fora"),
    "Tuk-tuk azul florido": ("Blue tuk-tuk decorated with flowers", "Tuk-tuk azul decorado con flores", "Tuk-tuk blu decorato con fiori", "Tuk-tuk bleu décoré de fleurs"),
    "Vista para o Castelo": ("View of São Jorge Castle", "Vista del Castillo de San Jorge", "Vista sul Castello di São Jorge", "Vue sur le château Saint-Georges"),
}
HERO = {"en": "{n} — tuk-tuk tour in Lisbon", "es": "{n} — tour en tuk-tuk por Lisboa", "it": "{n} — tour in tuk-tuk a Lisbona", "fr": "{n} — balade en tuk-tuk à Lisbonne"}
MAIN = {"en": "{n} — main photo", "es": "{n} — foto principal", "it": "{n} — foto principale", "fr": "{n} — photo principale"}
IDX = {"en": 0, "es": 1, "it": 2, "fr": 3}
n = 0
for lang in IDX:
    for path in glob.glob(os.path.join(ROOT, lang, "tours", "*.html")):
        s = open(path, encoding="utf-8").read(); o = s
        for pt, tr in TR.items():
            s = s.replace(f'alt="{pt}"', f'alt="{tr[IDX[lang]]}"')
        s = re.sub(r'alt="([^"]+) — tour de tuk-tuk em Lisboa"', lambda m: f'alt="{HERO[lang].format(n=m.group(1))}"', s)
        s = re.sub(r'alt="([^"]+) — principal"', lambda m: f'alt="{MAIN[lang].format(n=m.group(1))}"', s)
        if s != o:
            n += 1; open(path, "w", encoding="utf-8", newline="\n").write(s)
print("paginas corrigidas:", n)
