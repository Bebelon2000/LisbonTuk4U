# tools/ — scripts do site

Scripts que geram ou corrigem partes do site. Correm-se a partir da raiz do repositório (`python tools/<script>.py`).
Estão no git para não se perderem; o `.htaccess` bloqueia `/tools/` no site público (o deploy da Hostinger copia o repositório inteiro).
Os JSON de URLs de fotos (`*.json`) ficam fora do git.

| Script | Para que serve | Quando correr |
|---|---|---|
| `geo_enrich.py` | Bloco "Em resumo" + FAQ + JSON-LD (`TouristTrip`, `FAQPage`) das páginas de tour, entre `<!-- GEO:start -->` e `<!-- GEO:end -->`, e a entidade Susane nas homes. Idempotente. | Depois de mudar preços, durações ou políticas (a tabela `TOURS` espelha `supabase/functions/_shared/pricing.ts`). |
| `build_cruise_page.py` | Gera `tours/cruise-port.html` e as versões EN/ES/IT/FR a partir da página de Belém de cada língua. | Depois de mudar o texto da página de cruzeiros ou o header/footer das páginas de tour. |
| `build_price_guide.py` | Gera o guia de preços do blog em PT e EN a partir de `pricing.ts` e do artigo de Belém (header e footer). | Depois de mudar preços ou o header/footer do blog. |
| `i18n_alts.py` | Traduz os `alt` das imagens das páginas de tour EN/ES/IT/FR. | Depois de acrescentar imagens com `alt` em PT a páginas traduzidas. |
| `download_google_business_photos.py` + `google-business-photo-url-collector.js` | Descarrega as fotos do Google Business para `original_photos/` em WebP. | Ver `README-google-business-photos.md`. |
| `generate_pages.py` | **Obsoleto — não correr.** Gerador de maio de 2026 com modelos antigos: sobrescreve as páginas atuais. Guardado só como histórico. | Nunca. |

Ao mudar preços, manter iguais os 4 sítios: `pricing.ts` (e voltar a publicar as Edge Functions), `TOUR_DATA` em `js/main.js`, `TOURS` em `geo_enrich.py` e `llms.txt`.
