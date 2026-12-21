import os

# Define the folders for languages
folders = ['en', 'es', 'it', 'fr']
for f in folders:
    os.makedirs(f, exist_ok=True)

# Translation dictionary for all 5 languages
translations = {
    'pt': {
        'lang_code': 'pt',
        'nav_home': 'Início',
        'nav_tours': 'Passeios',
        'nav_about': 'Sobre a Susane',
        'nav_gallery': 'Galeria',
        'nav_contact': 'Contactos',
        'lang_title': 'Idioma / Language',
        'footer_desc': 'Descubra os encantos e segredos de Lisboa a bordo do nosso icónico tuk-tuk azul decorado com flores, guiado pela Susane.',
        'footer_quick_links': 'Links Rápidos',
        'footer_contacts': 'Contactos & Redes',
        'footer_rate_us': 'Avalie e Reserve-nos em:',
        'footer_copyright': '© 2026 LisbonTuk4U. Todos os direitos reservados. Guia Susane - Tuk-Tuk Azul Florido.',
        'sticky_cta_text': 'Reservar Passeio Já',
        'meeting_point_label': 'Ponto de Encontro',
        'meeting_point_value': 'Hard Rock Café de Lisboa',
        'pickup_label': 'Recolha Flexível',
        'pickup_value': 'Pick-up gratuito no seu hotel',
        
        # Meta tags per page
        'title_index': 'LisbonTuk4U - Passeios de Tuk-Tuk em Lisboa com a Guia Susane',
        'desc_index': 'Explore Lisboa com a guia certificada Susane num icónico tuk-tuk azul decorado com flores. Ponto de encontro no Hard Rock Café ou recolha direta no seu hotel. Reserve já!',
        'title_about': 'LisbonTuk4U - Sobre a Guia Susane',
        'desc_about': 'Saiba mais sobre a Susane, a sua guia local certificada em Lisboa. Conheça a sua paixão pela história de Lisboa e suba a bordo do tuk-tuk azul.',
        'title_tours': 'LisbonTuk4U - Nossos Passeios Populares',
        'desc_tours': 'Conheça os circuitos históricos por Alfama, Chiado, Bairro Alto e Belém. Selecione a sua data e faça a sua reserva imediata online.',
        'title_gallery': 'LisbonTuk4U - Galeria de Memórias',
        'desc_gallery': 'Explore as fotos dos nossos passeios de tuk-tuk por Lisboa. Veja as paisagens e as memórias das nossas fantásticas viagens.',
        'title_contact': 'LisbonTuk4U - Contactos',
        'desc_contact': 'Entre em contacto direto com a guia Susane para reservar o seu passeio personalizado de tuk-tuk em Lisboa ou tirar dúvidas.',

        # Page index contents
        'hero_badge': 'Lisboa Autêntica',
        'hero_title': 'Descubra Lisboa com a Guia Susane',
        'hero_lead': 'Viva uma experiência inesquecível a bordo do nosso <strong>icónico tuk-tuk azul decorado com flores</strong>. Sinta a brisa da cidade enquanto subimos as colinas históricas.',
        'hero_cta': 'Reservar Passeio',
        'hero_secondary_cta': 'Ver Passeios',
        'hero_reviews_rating': 'no Google Reviews',
        'hero_reviews_link': 'Deixar Avaliação',
        'hero_electric_badge': 'Tuk-Tuk 100% Elétrico',
        'tours_section_title': 'Nossos Passeios Populares',
        'tours_section_subtitle': 'Circuitos desenhados para que sinta o coração da capital portuguesa.',
        'tour_1_title': 'Lisboa Histórica (Alfama & Castelo)',
        'tour_1_desc': 'Suba as colinas mais antigas e descubra os miradouros mais espetaculares de Lisboa.',
        'tour_2_title': 'Rota dos Descobrimentos (Belém)',
        'tour_2_desc': 'Viaje pelas margens do Tejo até à Torre de Belém e prove os famosos pastéis.',
        'about_section_title': 'Sobre a Guia Susane',
        'about_section_subtitle': 'A sua anfitriã certificada em Lisboa.',
        'about_bio_p1': 'Olá! Sou a Susane, a vossa guia local em Lisboa. A minha paixão pela riquíssima história da capital de Portugal começou desde muito jovem. Para mim, cada monumento, cada miradouro e cada calçada de Alfama esconde uma história fascinante que merece ser contada.',
        'about_bio_p2': 'Ao longo dos anos, aperfeiçoei os meus passeios para oferecer não apenas um roteiro turístico tradicional, mas sim uma viagem autêntica pela cultura, pela gastronomia e pelas tradições lisboetas. Adoro partilhar curiosidades sobre os bairros históricos e dar as melhores sugestões de onde ouvir o Fado ou saborear a cozinha local.',
        'about_bio_p3': 'A bordo do nosso <strong>tuk-tuk azul decorado com flores 100% elétrico</strong>, convido-vos a vivenciar Lisboa de uma forma sustentável, confortável e muito divertida. Com ponto de encontro no Hard Rock Café ou recolha direta no seu hotel, garanto um circuito inesquecível adaptado ao vosso ritmo.',
        'about_bio_p4': 'Falo fluentemente <strong>Português, Inglês, Espanhol, Italiano e Francês</strong>, garantindo uma comunicação próxima e natural durante todo o passeio.',
        'gallery_section_title': 'Galeria de Memórias',
        'gallery_section_subtitle': 'Momentos capturados durante as nossas fantásticas viagens por Lisboa.',
        'gallery_cap_1': 'Tuk-Tuk Florido no Miradouro',
        'gallery_cap_2': 'Guia Susane',
        'gallery_cap_3': 'Torre de Belém',
        'gallery_cap_4': 'Sé de Lisboa & Elétrico 28',
        
        # Booking / OTA
        'booking_section_title': 'Reserve a sua Aventura Online',
        'booking_section_subtitle': 'Escolha a data, o número de passageiros e selecione o seu tour com reserva imediata.',
        'booking_select_date': 'Selecionar Data',
        'booking_passengers': 'Passageiros',
        'pax_1': '1 Passageiro',
        'pax_2': '2 Passageiros',
        'pax_3': '3 Passageiros',
        'pax_4': '4 Passageiros',
        'pax_5': '5 Passageiros',
        'pax_6': '6 Passageiros (Máx. Tuk-Tuk)',
        'tour_1h_name': 'Little Tour',
        'tour_1h_duration': '1h Duração',
        'tour_1h_route': 'Alfama ou Chiado / Bairro Alto',
        'tour_2h_name': 'Big Tour',
        'tour_2h_duration': '2h Duração',
        'tour_2h_route': 'Alfama + Chiado + Bairro Alto',
        'tour_3h_name': 'Macro Tour',
        'tour_3h_duration': '3h Duração',
        'tour_3h_route': 'Alfama + Chiado + Bairro Alto + Belém',
        'price_per_pax': 'Preço por pessoa:',
        'available_times': 'Horários Disponíveis:',
        'checkout_full_name': 'Nome Completo',
        'checkout_email': 'E-mail para Confirmação',
        'checkout_confirm_btn': 'Confirmar e Reservar Agora',
        'reviews_score_stars': '★★★★★',
        'reviews_score_subtitle': '5.0 / 5.0 estrelas no Google Maps',
        'reviews_score_count': 'com base em 48 avaliações de',
        'reviews_score_agency': 'Lisbon Tuk Tuk - LisbonTuk4U',
        'write_review_btn': 'Escrever Avaliação no Google',
        'reviews_badge': 'O que dizem os nossos clientes',
        'reviews_title': 'Classificação Excelente no Google',
        'contact_section_title': 'Reserve a sua Aventura',
        'contact_section_subtitle': 'Envie uma mensagem direta à Susane e marque a sua data preferida.',
        'contact_form_name': 'Nome Completo',
        'contact_form_email': 'E-mail',
        'contact_form_submit': 'Enviar Pedido',
        'contact_meeting_point': 'Ponto de Encontro Principal',
        'contact_meeting_desc': 'Hard Rock Café de Lisboa (Avenida da Liberdade)',
        'contact_pickup_desc': 'Dispomos também de recolha flexível direta no seu hotel/alojamento sob consulta prévia.'
    },
    'en': {
        'lang_code': 'en',
        'nav_home': 'Home',
        'nav_tours': 'Tours',
        'nav_about': 'About Susane',
        'nav_gallery': 'Gallery',
        'nav_contact': 'Contacts',
        'lang_title': 'Idioma / Language',
        'footer_desc': 'Discover the charms and secrets of Lisbon aboard our iconic blue tuk-tuk decorated with flowers, guided by Susane.',
        'footer_quick_links': 'Quick Links',
        'footer_contacts': 'Contacts & Socials',
        'footer_rate_us': 'Rate and Book us on:',
        'footer_copyright': '© 2026 LisbonTuk4U. All rights reserved. Guide Susane - Blue Floral Tuk-Tuk.',
        'sticky_cta_text': 'Book Tour Now',
        'meeting_point_label': 'Meeting Point',
        'meeting_point_value': 'Hard Rock Café Lisbon',
        'pickup_label': 'Flexible Pick-up',
        'pickup_value': 'Free pick-up at your hotel',
        
        # Meta tags per page
        'title_index': 'LisbonTuk4U - Lisbon Tuk-Tuk Tours with Guide Susane',
        'desc_index': 'Explore Lisbon with certified guide Susane in an iconic blue tuk-tuk decorated with flowers. Meeting point at Hard Rock Café or direct hotel pick-up. Book now!',
        'title_about': 'LisbonTuk4U - About Guide Susane',
        'desc_about': 'Learn more about Susane, your certified local guide in Lisbon. Discover her passion for Lisbon\'s history and climb aboard the blue floral tuk-tuk.',
        'title_tours': 'LisbonTuk4U - Our Popular Tours',
        'desc_tours': 'Discover the historic circuits through Alfama, Chiado, Bairro Alto, and Belém. Select your date and book instantly online.',
        'title_gallery': 'LisbonTuk4U - Gallery of Memories',
        'desc_gallery': 'Explore photos from our tuk-tuk tours in Lisbon. View the landscapes and memories of our fantastic trips.',
        'title_contact': 'LisbonTuk4U - Contacts',
        'desc_contact': 'Get in touch directly with guide Susane to book your custom tuk-tuk tour in Lisbon or ask questions.',

        # Page index contents
        'hero_badge': 'Authentic Lisbon',
        'hero_title': 'Discover Lisbon with Guide Susane',
        'hero_lead': 'Live an unforgettable experience aboard our <strong>iconic blue tuk-tuk decorated with flowers</strong>. Feel the city breeze as we climb the historic hills.',
        'hero_cta': 'Book Tour',
        'hero_secondary_cta': 'See Tours',
        'hero_reviews_rating': 'on Google Reviews',
        'hero_reviews_link': 'Leave a Review',
        'hero_electric_badge': '100% Electric Tuk-Tuk',
        'tours_section_title': 'Our Popular Tours',
        'tours_section_subtitle': 'Circuits designed to make you feel the heart of the Portuguese capital.',
        'tour_1_title': 'Historic Lisbon (Alfama & Castle)',
        'tour_1_desc': 'Climb the oldest hills and discover the most spectacular viewpoints in Lisbon.',
        'tour_2_title': 'Route of the Discoveries (Belém)',
        'tour_2_desc': 'Travel along the banks of the Tagus to the Belém Tower and taste the famous pastries.',
        'about_section_title': 'About Guide Susane',
        'about_section_subtitle': 'Your certified host in Lisbon.',
        'about_bio_p1': 'Hello! I\'m Susane, your local guide in Lisbon. My passion for the rich history of Portugal\'s capital began at a very young age. For me, every monument, every viewpoint, and every cobblestone in Alfama hides a fascinating story that deserves to be told.',
        'about_bio_p2': 'Over the years, I have perfected my tours to offer not just a traditional tourist itinerary, but an authentic journey through Lisbon\'s culture, gastronomy, and traditions. I love sharing curiosities about the historic neighborhoods and giving the best recommendations on where to listen to Fado or taste the local cuisine.',
        'about_bio_p3': 'Aboard our <strong>100% electric blue tuk-tuk decorated with flowers</strong>, I invite you to experience Lisbon in a sustainable, comfortable, and very fun way. With a meeting point at the Hard Rock Café or direct pick-up at your hotel, I guarantee an unforgettable circuit tailored to your pace.',
        'about_bio_p4': 'I speak fluent <strong>Portuguese, English, Spanish, Italian, French, and German</strong>, ensuring close and natural communication throughout the tour.',
        'gallery_section_title': 'Gallery of Memories',
        'gallery_section_subtitle': 'Moments captured during our fantastic trips around Lisbon.',
        'gallery_cap_1': 'Floral Tuk-Tuk at the Viewpoint',
        'gallery_cap_2': 'Guide Susane',
        'gallery_cap_3': 'Belém Tower',
        'gallery_cap_4': 'Lisbon Cathedral & Tram 28',
        
        # Booking / OTA
        'booking_section_title': 'Book Your Adventure Online',
        'booking_section_subtitle': 'Choose the date, number of passengers, and select your tour with instant booking.',
        'booking_select_date': 'Select Date',
        'booking_passengers': 'Passengers',
        'pax_1': '1 Passenger',
        'pax_2': '2 Passengers',
        'pax_3': '3 Passengers',
        'pax_4': '4 Passengers',
        'pax_5': '5 Passengers',
        'pax_6': '6 Passengers (Max. Tuk-Tuk)',
        'tour_1h_name': 'Little Tour',
        'tour_1h_duration': '1h Duration',
        'tour_1h_route': 'Alfama or Chiado / Bairro Alto',
        'tour_2h_name': 'Big Tour',
        'tour_2h_duration': '2h Duration',
        'tour_2h_route': 'Alfama + Chiado + Bairro Alto',
        'tour_3h_name': 'Macro Tour',
        'tour_3h_duration': '3h Duration',
        'tour_3h_route': 'Alfama + Chiado + Bairro Alto + Belém',
        'price_per_pax': 'Price per person:',
        'available_times': 'Available Times:',
        'checkout_full_name': 'Full Name',
        'checkout_email': 'Confirmation Email',
        'checkout_confirm_btn': 'Confirm and Book Now',
        'reviews_score_stars': '★★★★★',
        'reviews_score_subtitle': '5.0 / 5.0 stars on Google Maps',
        'reviews_score_count': 'based on 48 reviews of',
        'reviews_score_agency': 'Lisbon Tuk Tuk - LisbonTuk4U',
        'write_review_btn': 'Write Google Review',
        'reviews_badge': 'What our clients say',
        'reviews_title': 'Excellent Rating on Google',
        'contact_section_title': 'Book Your Adventure',
        'contact_section_subtitle': 'Send a direct message to Susane and book your preferred date.',
        'contact_form_name': 'Full Name',
        'contact_form_email': 'Email',
        'contact_form_submit': 'Send Request',
        'contact_meeting_point': 'Main Meeting Point',
        'contact_meeting_desc': 'Hard Rock Café Lisbon (Avenida da Liberdade)',
        'contact_pickup_desc': 'We also offer flexible pick-up directly at your hotel/accommodation upon prior request.'
    },
    'es': {
        'lang_code': 'es',
        'nav_home': 'Inicio',
        'nav_tours': 'Paseos',
        'nav_about': 'Sobre Susane',
        'nav_gallery': 'Galería',
        'nav_contact': 'Contactos',
        'lang_title': 'Idioma / Language',
        'footer_desc': 'Descubra los encantos y secretos de Lisboa a bordo de nuestro icónico tuk-tuk azul decorado con flores, guiado por Susane.',
        'footer_quick_links': 'Enlaces Rápidos',
        'footer_contacts': 'Contactos y Redes',
        'footer_rate_us': 'Valore y resérvenos en:',
        'footer_copyright': '© 2026 LisbonTuk4U. Todos los derechos reservados. Guía Susane - Tuk-Tuk Azul Florido.',
        'sticky_cta_text': 'Reservar Viaje Ahora',
        'meeting_point_label': 'Punto de Encuentro',
        'meeting_point_value': 'Hard Rock Café de Lisboa',
        'pickup_label': 'Recogida Flexible',
        'pickup_value': 'Recogida gratuita en su hotel',
        
        # Meta tags per page
        'title_index': 'LisbonTuk4U - Paseos en Tuk-Tuk en Lisboa con la Guía Susane',
        'desc_index': 'Explore Lisboa con la guía certificada Susane en un icónico tuk-tuk azul decorado con flores. Punto de encuentro en el Hard Rock Café o recogida en su hotel. ¡Reserve ya!',
        'title_about': 'LisbonTuk4U - Sobre la Guía Susane',
        'desc_about': 'Conozca más sobre Susane, su guía local certificada en Lisboa. Conozca su pasión por la historia de Lisboa y suba a bordo del tuk-tuk azul.',
        'title_tours': 'LisbonTuk4U - Nuestros Paseos Populares',
        'desc_tours': 'Descubra los circuitos históricos por Alfama, Chiado, Bairro Alto y Belém. Seleccione su fecha y reserve de inmediato online.',
        'title_gallery': 'LisbonTuk4U - Galería de Recuerdos',
        'desc_gallery': 'Explore las fotos de nuestros paseos en tuk-tuk por Lisboa. Vea los paisajes y los recuerdos de nuestros fantásticos viajes.',
        'title_contact': 'LisbonTuk4U - Contactos',
        'desc_contact': 'Contacte directamente con la guía Susane para reservar su paseo personalizado en tuk-tuk en Lisboa o resolver dudas.',

        # Page index contents
        'hero_badge': 'Lisboa Auténtica',
        'hero_title': 'Descubra Lisboa con la Guía Susane',
        'hero_lead': 'Viva una experiencia inolvidable a bordo de nuestro <strong>icónico tuk-tuk azul decorado con flores</strong>. Sienta la brisa de la ciudad mientras subimos las colinas históricas.',
        'hero_cta': 'Reservar Viaje',
        'hero_secondary_cta': 'Ver Paseos',
        'hero_reviews_rating': 'en Google Reviews',
        'hero_reviews_link': 'Dejar Reseña',
        'hero_electric_badge': 'Tuk-Tuk 100% Eléctrico',
        'tours_section_title': 'Nuestros Paseos Populares',
        'tours_section_subtitle': 'Circuitos diseñados para que sienta el corazón de la capital portuguesa.',
        'tour_1_title': 'Lisboa Histórica (Alfama y Castillo)',
        'tour_1_desc': 'Suba las colinas más antiguas y descubra los miradores más espectaculares de Lisboa.',
        'tour_2_title': 'Ruta de los Descubrimientos (Belém)',
        'tour_2_desc': 'Viaje por las orillas del Tajo hasta la Torre de Belém y pruebe los famosos pasteles.',
        'about_section_title': 'Sobre la Guía Susane',
        'about_section_subtitle': 'Su anfitriona certificada en Lisboa.',
        'about_bio_p1': '¡Hola! Soy Susane, su guía local en Lisboa. Mi pasión por la riquísima historia de la capital de Portugal comenzó desde muy joven. Para mí, cada monumento, cada mirador y cada calle empedrada de Alfama esconde una historia fascinante que merece ser contada.',
        'about_bio_p2': 'A lo largo de los años, he perfeccionado mis recorridos para ofrecer no solo un itinerario turístico tradicional, sino un viaje auténtico a través de la cultura, la gastronomía y las tradiciones de Lisboa. Me encanta compartir curiosidades sobre los barrios históricos y dar las mejores recomendaciones sobre dónde escuchar Fado o saborear la cocina local.',
        'about_bio_p3': 'A bordo de nuestro <strong>tuk-tuk azul decorado con flores 100% eléctrico</strong>, los invito a experimentar Lisboa de una manera sostenible, cómoda y muy divertida. Con punto de encuentro en el Hard Rock Café o recogida flexible directamente en su hotel, garantizo un recorrido inolvidable adaptado a su ritmo.',
        'about_bio_p4': 'Hablo con fluidez <strong>portugués, inglés, español, italiano, francés y alemán</strong>, garantizando una comunicación cercana y natural durante todo el recorrido.',
        'gallery_section_title': 'Galería de Recuerdos',
        'gallery_section_subtitle': 'Momentos capturados durante nuestros fantásticos viajes por Lisboa.',
        'gallery_cap_1': 'Tuk-Tuk Florido en el Mirador',
        'gallery_cap_2': 'Guía Susane',
        'gallery_cap_3': 'Torre de Belém',
        'gallery_cap_4': 'Sé de Lisboa y Tranvía 28',
        
        # Booking / OTA
        'booking_section_title': 'Reserve su Aventura en Línea',
        'booking_section_subtitle': 'Elija la fecha, el número de pasajeros y seleccione su recorrido con reserva inmediata.',
        'booking_select_date': 'Seleccionar Fecha',
        'booking_passengers': 'Pasajeros',
        'pax_1': '1 Pasajero',
        'pax_2': '2 Pasajeros',
        'pax_3': '3 Pasajeros',
        'pax_4': '4 Pasajeros',
        'pax_5': '5 Pasajeros',
        'pax_6': '6 Pasajeros (Máx. Tuk-Tuk)',
        'tour_1h_name': 'Little Tour',
        'tour_1h_duration': '1h de duración',
        'tour_1h_route': 'Alfama o Chiado / Bairro Alto',
        'tour_2h_name': 'Big Tour',
        'tour_2h_duration': '2h de duración',
        'tour_2h_route': 'Alfama + Chiado + Bairro Alto',
        'tour_3h_name': 'Macro Tour',
        'tour_3h_duration': '3h de duración',
        'tour_3h_route': 'Alfama + Chiado + Bairro Alto + Belém',
        'price_per_pax': 'Precio por persona:',
        'available_times': 'Horarios disponibles:',
        'checkout_full_name': 'Nombre Completo',
        'checkout_email': 'Email de Confirmación',
        'checkout_confirm_btn': 'Confirmar y Reservar Ahora',
        'reviews_score_stars': '★★★★★',
        'reviews_score_subtitle': '5.0 / 5.0 estrellas en Google Maps',
        'reviews_score_count': 'basado en 48 opiniones de',
        'reviews_score_agency': 'Lisbon Tuk Tuk - LisbonTuk4U',
        'write_review_btn': 'Escribir Reseña en Google',
        'reviews_badge': 'Lo que dicen nuestros clientes',
        'reviews_title': 'Excelente Clasificación en Google',
        'contact_section_title': 'Reserve su Aventura',
        'contact_section_subtitle': 'Envíe un mensaje directo a Susane y reserve su fecha preferida.',
        'contact_form_name': 'Nombre Completo',
        'contact_form_email': 'Email',
        'contact_form_submit': 'Enviar Solicitud',
        'contact_meeting_point': 'Punto de Encuentro Principal',
        'contact_meeting_desc': 'Hard Rock Café de Lisboa (Avenida da Liberdade)',
        'contact_pickup_desc': 'También ofrecemos recogida flexible directamente en su hotel/alojamiento previa solicitud.'
    },
    'it': {
        'lang_code': 'it',
        'nav_home': 'Inizio',
        'nav_tours': 'Tour',
        'nav_about': 'Su Susane',
        'nav_gallery': 'Galleria',
        'nav_contact': 'Contatti',
        'lang_title': 'Idioma / Language',
        'footer_desc': 'Scopri il fascino e i segreti di Lisbona a bordo del nostro iconico tuk-tuk blu decorato con fiori, guidato da Susane.',
        'footer_quick_links': 'Link Rapidi',
        'footer_contacts': 'Contatti e Social',
        'footer_rate_us': 'Valutaci e prenotaci su:',
        'footer_copyright': '© 2026 LisbonTuk4U. Tutti i diritti riservati. Guida Susane - Tuk-Tuk Blu Fiorito.',
        'sticky_cta_text': 'Prenota Ora il Tour',
        'meeting_point_label': 'Punto di Incontro',
        'meeting_point_value': 'Hard Rock Café di Lisbona',
        'pickup_label': 'Ritiro Flessibile',
        'pickup_value': 'Ritiro gratuito in hotel',
        
        # Meta tags per page
        'title_index': 'LisbonTuk4U - Tour in Tuk-Tuk a Lisbona con la Guida Susane',
        'desc_index': 'Esplora Lisbona con la guida certificata Susane su un iconico tuk-tuk blu decorato con fiori. Punto di incontro all\'Hard Rock Café o ritiro in hotel. Prenota ora!',
        'title_about': 'LisbonTuk4U - Sulla Guida Susane',
        'desc_about': 'Scopri di più su Susane, la tua guida locale certificata a Lisbona. Conosci la sua passione per la storia di Lisbona e sali a bordo del tuk-tuk blu.',
        'title_tours': 'LisbonTuk4U - I Nostri Tour Popolari',
        'desc_tours': 'Scopri i circuiti storici di Alfama, Chiado, Bairro Alto e Belém. Seleziona la data e prenota subito online.',
        'title_gallery': 'LisbonTuk4U - Galleria dei Ricordi',
        'desc_gallery': 'Esplora le foto dei nostri tour in tuk-tuk a Lisbona. Guarda i paesaggi e i ricordi dei nostri fantastici viaggi.',
        'title_contact': 'LisbonTuk4U - Contatti',
        'desc_contact': 'Contatta direttamente la guida Susane per prenotare il tuo tour personalizzato in tuk-tuk a Lisbona o fare domande.',

        # Page index contents
        'hero_badge': 'Lisbona Autentica',
        'hero_title': 'Scopri Lisbona con la Guida Susane',
        'hero_lead': 'Vivi un\'esperienza indimenticabile a bordo del nostro <strong>iconico tuk-tuk blu decorato con fiori</strong>. Senti la brezza della città mentre saliamo sulle colline storiche.',
        'hero_cta': 'Prenota il Tour',
        'hero_secondary_cta': 'Vedi i Tour',
        'hero_reviews_rating': 'su Google Reviews',
        'hero_reviews_link': 'Lascia Recensione',
        'hero_electric_badge': 'Tuk-Tuk 100% Elettrico',
        'tours_section_title': 'I Nostri Tour Popolari',
        'tours_section_subtitle': 'Circuiti progettati per farti sentire il cuore della capitale portoghese.',
        'tour_1_title': 'Lisbona Storica (Alfama e Castello)',
        'tour_1_desc': 'Sali sulle colline più antiche e scopri i punti panoramici più spettacolari di Lisbona.',
        'tour_2_title': 'Rotta delle Scoperte (Belém)',
        'tour_2_desc': 'Viaggia lungo le sponde del Tago fino alla Torre di Belém e assaggia i famosi pasticcini.',
        'about_section_title': 'Sulla Guia Susane',
        'about_section_subtitle': 'La tua ospite certificata a Lisbona.',
        'about_bio_p1': 'Ciao! Sono Susane, la vostra guida locale a Lisbona. La mia passione per la ricchissima storia della capitale del Portogallo è iniziata fin da giovanissima. Per me ogni monumento, ogni punto panoramico e ogni ciottolato di Alfama nasconde una storia affascinante che merita di essere raccontata.',
        'about_bio_p2': 'Nel corso degli anni, ho perfezionato i miei tour per offrire non solo un itinerario turistico tradizionale, ma un autentico viaggio attraverso la cultura, la gastronomia e le tradizioni di Lisbona. Amo condividere curiosità sui quartieri storici e dare i migliori consigli su dove ascoltare il Fado o gustare la cucina locale.',
        'about_bio_p3': 'A bordo del nostro <strong>tuk-tuk blu decorato con fiori 100% elettrico</strong>, vi invito a vivere Lisbona in modo sostenibile, comodo e molto divertente. Con punto di incontro all\'Hard Rock Café o ritiro flessibile direttamente al vostro hotel, garantisco un tour indimenticabile su misura per i vostri ritmi.',
        'about_bio_p4': 'Parlo correntemente <strong>portoghese, inglese, spagnolo, italiano, francese e tedesco</strong>, garantendo una comunicazione stretta e naturale durante tutto il tour.',
        'gallery_section_title': 'Galleria dei Ricordi',
        'gallery_section_subtitle': 'Momenti catturati durante i nostri fantastici viaggi a Lisbona.',
        'gallery_cap_1': 'Tuk-Tuk Fiorito al Belvedere',
        'gallery_cap_2': 'Guida Susane',
        'gallery_cap_3': 'Torre di Belém',
        'gallery_cap_4': 'Cattedrale di Lisbona & Tram 28',
        
        # Booking / OTA
        'booking_section_title': 'Prenota la tua Avventura Online',
        'booking_section_subtitle': 'Scegli la data, il numero di passeggeri e seleziona il tuo tour con prenotazione immediata.',
        'booking_select_date': 'Seleziona la Data',
        'booking_passengers': 'Passeggeri',
        'pax_1': '1 Passeggero',
        'pax_2': '2 Passeggeri',
        'pax_3': '3 Passeggeri',
        'pax_4': '4 Passeggeri',
        'pax_5': '5 Passeggeri',
        'pax_6': '6 Passeggeri (Max. Tuk-Tuk)',
        'tour_1h_name': 'Little Tour',
        'tour_1h_duration': '1h Durata',
        'tour_1h_route': 'Alfama o Chiado / Bairro Alto',
        'tour_2h_name': 'Big Tour',
        'tour_2h_duration': '2h Durata',
        'tour_2h_route': 'Alfama + Chiado + Bairro Alto',
        'tour_3h_name': 'Macro Tour',
        'tour_3h_duration': '3h Durata',
        'tour_3h_route': 'Alfama + Chiado + Bairro Alto + Belém',
        'price_per_pax': 'Prezzo per persona:',
        'available_times': 'Orari disponibili:',
        'checkout_full_name': 'Nome Completo',
        'checkout_email': 'Email di Conferma',
        'checkout_confirm_btn': 'Conferma e Prenota Ora',
        'reviews_score_stars': '★★★★★',
        'reviews_score_subtitle': '5.0 / 5.0 stelle su Google Maps',
        'reviews_score_count': 'sulla base di 48 recensioni di',
        'reviews_score_agency': 'Lisbon Tuk Tuk - LisbonTuk4U',
        'write_review_btn': 'Scrivi una Recensione su Google',
        'reviews_badge': 'Cosa dicono i nostri clienti',
        'reviews_title': 'Valutazione Eccellente su Google',
        'contact_section_title': 'Prenota la tua Avventura',
        'contact_section_subtitle': 'Invia un messaggio diretto a Susane e prenota la tua data preferita.',
        'contact_form_name': 'Nome Completo',
        'contact_form_email': 'Email',
        'contact_form_submit': 'Invia Richiesta',
        'contact_meeting_point': 'Punto di Incontro Principale',
        'contact_meeting_desc': 'Hard Rock Café di Lisbona (Avenida da Liberdade)',
        'contact_pickup_desc': 'Offriamo anche un ritiro flessibile direttamente presso il vostro hotel/alloggio su richiesta previa.'
    },
    'fr': {
        'lang_code': 'fr',
        'nav_home': 'Accueil',
        'nav_tours': 'Visites',
        'nav_about': 'À propos de Susane',
        'nav_gallery': 'Galerie',
        'nav_contact': 'Contacts',
        'lang_title': 'Idioma / Language',
        'footer_desc': 'Découvrez les charmes et les secrets de Lisbonne à bord de notre tuk-tuk bleu emblématique décoré de fleurs, guidé par Susane.',
        'footer_quick_links': 'Liens Rapides',
        'footer_contacts': 'Contacts et Réseaux',
        'footer_rate_us': 'Évaluez et réservez-nous sur:',
        'footer_copyright': '© 2026 LisbonTuk4U. Tous droits réservés. Guide Susane - Tuk-Tuk Bleu Fleuri.',
        'sticky_cta_text': 'Réserver la Visite Maintenant',
        'meeting_point_label': 'Point de Rencontre',
        'meeting_point_value': 'Hard Rock Café de Lisbonne',
        'pickup_label': 'Prise en Charge',
        'pickup_value': 'Prise en charge gratuite à votre hôtel',
        
        # Meta tags per page
        'title_index': 'LisbonTuk4U - Visites en Tuk-Tuk à Lisbonne avec la Guide Susane',
        'desc_index': 'Explorez Lisbonne avec la guide certifiée Susane dans un tuk-tuk bleu emblématique décoré de fleurs. Point de rencontre au Hard Rock Café ou prise en charge à votre hôtel. Réservez!',
        'title_about': 'LisbonTuk4U - À propos de la Guide Susane',
        'desc_about': 'En savoir plus sur Susane, votre guide locale certifiée à Lisbonne. Découvrez sa passion pour l\'histoire de Lisbonne et montez à bord du tuk-tuk bleu.',
        'title_tours': 'LisbonTuk4U - Nos Visites Populaires',
        'desc_tours': 'Découvrez les circuits historiques à travers Alfama, Chiado, Bairro Alto et Belém. Sélectionnez votre date et réservez immédiatement en ligne.',
        'title_gallery': 'LisbonTuk4U - Galerie de Souvenirs',
        'desc_gallery': 'Explorez les photos de nos visites en tuk-tuk à Lisbonne. Découvrez les paysages et souvenirs de nos fantastiques voyages.',
        'title_contact': 'LisbonTuk4U - Contacts',
        'desc_contact': 'Contactez directement la guide Susane pour réserver votre visite personnalisée en tuk-tuk à Lisbonne ou poser des questions.',

        # Page index contents
        'hero_badge': 'Lisbonne Authentique',
        'hero_title': 'Découvrez Lisbonne avec la Guide Susane',
        'hero_lead': 'Vivez une expérience inoubliable à bord de notre <strong>tuk-tuk bleu emblématique décoré de fleurs</strong>. Ressentez la brise de la ville en gravissant les collines historiques.',
        'hero_cta': 'Réserver la Visite',
        'hero_secondary_cta': 'Voir les Visites',
        'hero_reviews_rating': 'sur Google Reviews',
        'hero_reviews_link': 'Laisser un Avis',
        'hero_electric_badge': 'Tuk-Tuk 100% Électrique',
        'tours_section_title': 'Nos Visites Populaires',
        'tours_section_subtitle': 'Des circuits conçus pour vous faire ressentir le cœur de la capitale portugaise.',
        'tour_1_title': 'Lisbonne Historique (Alfama et Château)',
        'tour_1_desc': 'Montez les plus anciennes collines et découvrez les belvédères les plus spectaculaires de Lisbonne.',
        'tour_2_title': 'Route des Découvertes (Belém)',
        'tour_2_desc': 'Voyagez le long des rives du Tage jusqu\'à la Tour de Belém et goûtez aux fameux pastéis.',
        'about_section_title': 'À propos de la Guide Susane',
        'about_section_subtitle': 'Votre hôtesse certifiée à Lisbonne.',
        'about_bio_p1': 'Bonjour! Je suis Susane, votre guide locale à Lisbonne. Ma passion pour la riche histoire de la capitale du Portugal a commencé dès mon plus jeune âge. Pour moi, chaque monument, chaque belvédère et chaque pavé d\'Alfama cache une histoire fascinante qui mérite d\'être racontée.',
        'about_bio_p2': 'Au fil des ans, j\'ai perfectionné mes visites pour offrir non seulement un itinéraire touristique traditionnel, mais un voyage authentique à travers la culture, la gastronomie et les traditions de Lisbonne. J\'adore partager des curiosités sur les quartiers historiques et donner les meilleures recommandations sur les endroits où écouter du Fado ou déguster la cuisine locale.',
        'about_bio_p3': 'À bord de notre <strong>tuk-tuk bleu décoré de fleurs 100 % électrique</strong>, je vous invite à découvrir Lisbonne de manière durable, confortable et très amusante. Avec un point de rencontre au Hard Rock Café ou une prise en charge flexible directement à votre hôtel, je vous garantis un circuit inoubliable adapté à votre rythme.',
        'about_bio_p4': 'Je parle couramment le <strong>portugais, l\'anglais, l\'espagnol, l\'italien et le français</strong>, garantissant une communication proche et naturelle tout au long de la visite.',
        'gallery_section_title': 'Galerie de Souvenirs',
        'gallery_section_subtitle': 'Moments capturés lors de nos fantastiques voyages à Lisbonne.',
        'gallery_cap_1': 'Tuk-Tuk Fleuri au Belvédère',
        'gallery_cap_2': 'Guide Susane',
        'gallery_cap_3': 'Tour de Belém',
        'gallery_cap_4': 'Cathédrale de Lisbonne & Tramway 28',
        
        # Booking / OTA
        'booking_section_title': 'Réservez votre Aventure en Ligne',
        'booking_section_subtitle': 'Choisissez la date, le nombre de passagers et sélectionnez votre visite avec réservation immédiate.',
        'booking_select_date': 'Sélectionner la Date',
        'booking_passengers': 'Passagers',
        'pax_1': '1 Passager',
        'pax_2': '2 Passagers',
        'pax_3': '3 Passagers',
        'pax_4': '4 Passagers',
        'pax_5': '5 Passagers',
        'pax_6': '6 Passagers (Max. Tuk-Tuk)',
        'tour_1h_name': 'Little Tour',
        'tour_1h_duration': '1h Durée',
        'tour_1h_route': 'Alfama ou Chiado / Bairro Alto',
        'tour_2h_name': 'Big Tour',
        'tour_2h_duration': '2h Durée',
        'tour_2h_route': 'Alfama + Chiado + Bairro Alto',
        'tour_3h_name': 'Macro Tour',
        'tour_3h_duration': '3h Durée',
        'tour_3h_route': 'Alfama + Chiado + Bairro Alto + Belém',
        'price_per_pax': 'Prix par personne:',
        'available_times': 'Horaires disponibles:',
        'checkout_full_name': 'Nom Complet',
        'checkout_email': 'E-mail de Confirmation',
        'checkout_confirm_btn': 'Confirmer et Réserver Maintenant',
        'reviews_score_stars': '★★★★★',
        'reviews_score_subtitle': '5.0 / 5.0 étoiles sur Google Maps',
        'reviews_score_count': 'sur la base de 48 avis de',
        'reviews_score_agency': 'Lisbon Tuk Tuk - LisbonTuk4U',
        'write_review_btn': 'Rédiger un Avis sur Google',
        'reviews_badge': 'Ce que disent nos clients',
        'reviews_title': 'Excellente Note sur Google',
        'contact_section_title': 'Réservez votre Aventure',
        'contact_section_subtitle': 'Envoyez un message direct à Susane et réservez votre date préférée.',
        'contact_form_name': 'Nom Complet',
        'contact_form_email': 'Email',
        'contact_form_submit': 'Envoyer la Demande',
        'contact_meeting_point': 'Point de Rencontre Principal',
        'contact_meeting_desc': 'Hard Rock Café de Lisbonne (Avenida da Liberdade)',
        'contact_pickup_desc': 'Nous proposons également une prise en charge flexible directement à votre hôtel/hébergement sur demande préalable.'
    }
}

# HTML Templates
# 1. Base structure (Header and HTML head)
HEADER_TEMPLATE = """<!DOCTYPE html>
<html lang="{{lang_code}}">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{page_title}}</title>
    
    <!-- SEO Meta Tags -->
    <meta name="description" content="{{meta_description}}">
    <meta name="robots" content="index, follow">
    
    <!-- Global site tag (gtag.js) - Google Analytics -->
    <script async src="https://www.googletagmanager.com/gtag/js?id=G-XXXXXXXXXX"></script>
    <script>
      window.dataLayer = window.dataLayer || [];
      function gtag(){dataLayer.push(arguments);}
      gtag('js', new Date());

      /* SUBSTITUA O ID ABAIXO (G-XXXXXXXXXX) PELO SEU ID DE MEDIÇÃO GA4 DA HOSTINGER */
      gtag('config', 'G-XXXXXXXXXX');
    </script>
    
    <!-- Hreflang Tags (Multilingual SEO) -->
    {{hreflang_tags}}

    <!-- Fonts -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Outfit:wght@500;700;800&display=swap" rel="stylesheet">
    
    <!-- Stylesheet -->
    <link rel="stylesheet" href="{{relative_path}}index.css?v=1.0.2">

    <!-- Schema.org JSON-LD (LocalBusiness & TouristAttraction) -->
    <script type="application/ld+json">
    {
      "@context": "https://schema.org",
      "@graph": [
        {
          "@type": "TravelAgency",
          "@id": "https://lisbontuk4u.com/#agency",
          "name": "LisbonTuk4U",
          "description": "Passeios turísticos de tuk-tuk em Lisboa guiados pela experiente guia Susane. Descubra os segredos da cidade a bordo de um charmoso tuk-tuk azul florido.",
          "url": "https://lisbontuk4u.com",
          "telephone": "+351966697738",
          "address": {
            "@type": "PostalAddress",
            "addressLocality": "Lisboa",
            "addressCountry": "PT"
          },
          "geo": {
            "@type": "GeoCoordinates",
            "latitude": "38.71667",
            "longitude": "-9.13333"
          },
          "image": "https://lisbontuk4u.com/assets/img/hero-tuk-tuk.webp",
          "priceRange": "$$",
          "aggregateRating": {
            "@type": "AggregateRating",
            "ratingValue": "5.0",
            "bestRating": "5",
            "worstRating": "1",
            "reviewCount": "48"
          }
        },
        {
          "@type": "TouristAttraction",
          "@id": "https://lisbontuk4u.com/#attraction",
          "name": "LisbonTuk4U Tours",
          "description": "Visitas guiadas de tuk-tuk por Alfama, Belém, Chiado e miradouros de Lisboa. Ponto de encontro no Hard Rock Café de Lisboa ou recolha personalizada no hotel.",
          "touristType": "Sightseeing",
          "provider": {
            "@id": "https://lisbontuk4u.com/#agency"
          }
        }
      ]
    }
    </script>
</head>
<body>

    <!-- Header / Navigation (3-Tier Structure) -->
    <header class="site-header">
        <div class="header-container">
            <a href="{{relative_path}}index.html" class="logo" id="header-logo-link">
                <span class="logo-accent">Lisbon</span>Tuk4U
            </a>
            
            <!-- Desktop Nav (Tier 1) -->
            <nav class="desktop-nav" aria-label="Navegação Principal">
                <ul class="nav-links">
                    <li><a href="{{relative_path}}index.html" class="nav-link-item {{active_home}}">{{nav_home}}</a></li>
                    <li><a href="{{relative_path}}tours.html" class="nav-link-item {{active_tours}}">{{nav_tours}}</a></li>
                    <li><a href="{{relative_path}}about.html" class="nav-link-item {{active_about}}">{{nav_about}}</a></li>
                    <li><a href="{{relative_path}}gallery.html" class="nav-link-item {{active_gallery}}">{{nav_gallery}}</a></li>
                    <li><a href="{{relative_path}}contact.html" class="nav-link-item {{active_contact}}">{{nav_contact}}</a></li>
                </ul>
            </nav>
            
            <!-- Language Selector (Tier 2) -->
            <div class="lang-selector-desktop">
                {{lang_switcher_desktop}}
            </div>

            <!-- Hamburger Button (Mobile Thumb Friendly - Tier 3) -->
            <button class="hamburger-menu" id="menu-toggle-btn" aria-label="Abrir Menu" aria-expanded="false" aria-controls="mobile-nav-drawer">
                <svg width="24" height="24" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
                    <rect y="4" width="24" height="2.5" rx="1.25" fill="currentColor"/>
                    <rect y="11" width="24" height="2.5" rx="1.25" fill="currentColor"/>
                    <rect y="18" width="24" height="2.5" rx="1.25" fill="currentColor"/>
                </svg>
            </button>
        </div>
    </header>

    <!-- Mobile Nav Drawer Overlay (Thumb Friendly) -->
    <div class="mobile-nav-drawer" id="mobile-nav-drawer" aria-hidden="true">
        <div class="drawer-header">
            <a href="{{relative_path}}index.html" class="logo-drawer" id="drawer-logo-link"><span class="logo-accent">Lisbon</span>Tuk4U</a>
            <button class="drawer-close" id="menu-close-btn" aria-label="Fechar Menu">
                <svg width="24" height="24" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
                    <path d="M18 6L6 18M6 6L18 18" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
                </svg>
            </button>
        </div>
        <nav class="drawer-nav" aria-label="Navegação Móvel">
            <ul class="drawer-links">
                <li><a href="{{relative_path}}index.html" class="drawer-link-item {{active_home}}">{{nav_home}}</a></li>
                <li><a href="{{relative_path}}tours.html" class="drawer-link-item {{active_tours}}">{{nav_tours}}</a></li>
                <li><a href="{{relative_path}}about.html" class="drawer-link-item {{active_about}}">{{nav_about}}</a></li>
                <li><a href="{{relative_path}}gallery.html" class="drawer-link-item {{active_gallery}}">{{nav_gallery}}</a></li>
                <li><a href="{{relative_path}}contact.html" class="drawer-link-item {{active_contact}}">{{nav_contact}}</a></li>
            </ul>
        </nav>
        <div class="drawer-languages">
            <span class="lang-title">{{lang_title}}</span>
            <div class="lang-grid">
                {{lang_switcher_mobile}}
            </div>
        </div>
    </div>
    <div class="drawer-overlay" id="drawer-overlay"></div>
"""

FOOTER_TEMPLATE = """
    <!-- Site Footer -->
    <footer class="site-footer">
        <div class="footer-container">
            <div class="footer-column footer-about">
                <a href="{{relative_path}}index.html" class="logo logo-footer"><span class="logo-accent">Lisbon</span>Tuk4U</a>
                <p class="footer-desc">
                    {{footer_desc}}
                </p>
            </div>
            
            <div class="footer-column">
                <h3>{{footer_quick_links}}</h3>
                <ul class="footer-links">
                    <li><a href="{{relative_path}}index.html">{{nav_home}}</a></li>
                    <li><a href="{{relative_path}}tours.html">{{nav_tours}}</a></li>
                    <li><a href="{{relative_path}}about.html">{{nav_about}}</a></li>
                    <li><a href="{{relative_path}}gallery.html">{{nav_gallery}}</a></li>
                    <li><a href="{{relative_path}}contact.html">{{nav_contact}}</a></li>
                </ul>
            </div>
            
            <div class="footer-column">
                <h3>{{footer_contacts}}</h3>
                <ul class="footer-contacts">
                    <li>
                        <a href="https://wa.me/351966697738" target="_blank" rel="noopener noreferrer" class="contact-link track-whatsapp-click">
                            <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" class="contact-icon" style="margin-right: 8px; vertical-align: middle;"><path d="M21 11.5a8.38 8.38 0 0 1-.9 3.8 8.5 8.5 0 0 1-7.6 4.7 8.38 8.38 0 0 1-3.8-.9L3 21l1.9-5.7a8.38 8.38 0 0 1-.9-3.8 8.5 8.5 0 0 1 4.7-7.6 8.38 8.38 0 0 1 3.8-.9h.5a8.48 8.48 0 0 1 8 8v.5z"/></svg>
                            +351 966 697 738
                        </a>
                    </li>
                    <li>
                        <a href="mailto:lisbontuk4u@gmail.com" class="contact-link track-email-click">
                            <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" class="contact-icon" style="margin-right: 8px; vertical-align: middle;"><path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"/><polyline points="22,6 12,13 2,6"/></svg>
                            lisbontuk4u@gmail.com
                        </a>
                    </li>
                </ul>
                <div class="footer-socials">
                    <a href="https://instagram.com/lisbontuk4u" target="_blank" rel="noopener noreferrer" aria-label="Instagram da LisbonTuk4U">
                        <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="vertical-align: middle;"><rect x="2" y="2" width="20" height="20" rx="5" ry="5"/><path d="M16 11.37A4 4 0 1 1 12.63 8 4 4 0 0 1 16 11.37z"/><line x1="17.5" y1="6.5" x2="17.51" y2="6.5"/></svg>
                    </a>
                    <a href="https://facebook.com/lisbontuk4u" target="_blank" rel="noopener noreferrer" aria-label="Facebook da LisbonTuk4U">
                        <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="vertical-align: middle;"><path d="M18 2h-3a5 5 0 0 0-5 5v3H7v4h3v8h4v-8h3l1-4h-4V7a1 1 0 0 1 1-1h3z"/></svg>
                    </a>
                </div>
            </div>
        </div>

        <div class="footer-platforms">
            <span class="platforms-title">{{footer_rate_us}}</span>
            <div class="platforms-links">
                <a href="https://search.google.com/local/writereview?q=LisbonTuk4U+Lisboa" target="_blank" rel="noopener noreferrer" class="platform-btn google-btn track-google-click">
                    <svg class="platform-icon" viewBox="0 0 24 24" style="width: 18px; height: 18px; margin-right: 8px; fill: currentColor; vertical-align: middle;"><path d="M12.24 10.285V14.4h6.887c-.648 2.41-2.519 4.114-5.136 4.114-3.555 0-6.433-2.878-6.433-6.433s2.878-6.433 6.433-6.433c1.648 0 3.134.62 4.27 1.636l3.1-3.1C19.394 2.376 16.05 1 12.24 1 5.926 1 12.24s4.926 11.24 11.24 11.24c6.302 0 11.274-4.428 11.274-11.24 0-.765-.082-1.503-.223-2.215H12.24z"/></svg>
                    Google Reviews
                </a>
                <a href="https://www.getyourguide.com/lisbon-l42/lisbon-guided-eco-tuk-tuk-sightseeing-tour-t751717/" target="_blank" rel="noopener noreferrer" class="platform-btn gyg-btn track-gyg-click">GetYourGuide</a>
                <a href="https://www.tripadvisor.com/Search?q=LisbonTuk4U" target="_blank" rel="noopener noreferrer" class="platform-btn ta-btn track-tripadvisor-click">TripAdvisor</a>
                <a href="https://www.viator.com/searchResults/all?text=LisbonTuk4U" target="_blank" rel="noopener noreferrer" class="platform-btn viator-btn track-viator-click">Viator</a>
            </div>
        </div>

        <div class="footer-bottom">
            <p>{{footer_copyright}}</p>
        </div>
    </footer>

    <!-- Sticky Mobile CTA Button (Conversion Optimizer - Visible only on mobile viewport) -->
    <div class="sticky-cta-mobile" id="sticky-cta-mobile">
        <a href="#reserva" class="btn btn-primary btn-block btn-large" id="mobile-sticky-cta-link">
            <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" aria-hidden="true" style="margin-right: 8px; vertical-align: middle;">
                <rect x="3" y="4" width="18" height="18" rx="2" ry="2"/>
                <line x1="16" y1="2" x2="16" y2="6"/>
                <line x1="8" y1="2" x2="8" y2="6"/>
                <line x1="3" y1="10" x2="21" y2="10"/>
            </svg>
            {{sticky_cta_text}}
        </a>
    </div>

    <!-- JavaScript -->
    <script src="{{relative_path}}js/main.js?v=1.0.2"></script>
</body>
</html>
"""

# OTA booking widget block (shared template)
BOOKING_WIDGET_TEMPLATE = """
        <!-- Secção de Checkout e Reservas Dinâmicas (Modelo OTA Avançado) -->
        <section id="reserva" class="section-container">
            <h2 class="section-title">{{booking_section_title}}</h2>
            <p class="section-subtitle">{{booking_section_subtitle}}</p>
            
            <div class="ota-booking-widget">
                <!-- Filtro Global Compacto -->
                <div class="booking-filter-bar">
                    <div class="filter-group">
                        <label for="booking-date">
                            <svg class="filter-icon" viewBox="0 0 24 24" width="18" height="18" fill="currentColor" style="vertical-align: middle; margin-right: 4px;"><path d="M19 4h-1V2h-2v2H8V2H6v2H5c-1.11 0-1.99.9-1.99 2L3 20c0 1.1.89 2 2 2h14c1.1 0 2-.9 2-2V6c0-1.1-.9-2-2-2zm0 16H5V10h14v10zm0-12H5V6h14v2z"/></svg>
                            {{booking_select_date}}
                        </label>
                        <input type="date" id="booking-date" required>
                    </div>
                    <div class="filter-group">
                        <label for="booking-passengers">
                            <svg class="filter-icon" viewBox="0 0 24 24" width="18" height="18" fill="currentColor" style="vertical-align: middle; margin-right: 4px;"><path d="M16 11c1.66 0 2.99-1.34 2.99-3S17.66 5 16 5s-3 1.34-3 3 1.34 3 3 3zm-8 0c1.66 0 2.99-1.34 2.99-3S9.66 5 8 5 5 6.34 5 8s1.34 3 3 3zm0 2c-2.33 0-7 1.17-7 3.5V20h14v-3.5c0-2.33-4.67-3.5-7-3.5zm8 0c-.29 0-.62.02-.97.05 1.16.84 1.97 1.97 1.97 3.45V20h6v-3.5c0-2.33-4.67-3.5-7-3.5z"/></svg>
                            {{booking_passengers}}
                        </label>
                        <select id="booking-passengers" required>
                            <option value="1">{{pax_1}}</option>
                            <option value="2" selected>{{pax_2}}</option>
                            <option value="3">{{pax_3}}</option>
                            <option value="4">{{pax_4}}</option>
                            <option value="5">{{pax_5}}</option>
                            <option value="6">{{pax_6}}</option>
                        </select>
                    </div>
                </div>

                <!-- Mensagem de feedback de disponibilidade -->
                <div id="availability-status" class="availability-status"></div>

                <!-- Grelha de Opções (Tours Cards Estáticos) -->
                <div class="tours-ota-grid" id="tours-ota-grid">
                    <!-- Card 1: Little Tour -->
                    <div class="ota-tour-card" data-tour-name="{{tour_1h_name}}" data-tour-duration="1h" data-price-per-pax="60.00" data-experience-id="tour-1h">
                        <div>
                            <div class="ota-tour-header">
                                <h3 class="ota-tour-title">{{tour_1h_name}}</h3>
                                <span class="ota-duration-badge">{{tour_1h_duration}}</span>
                            </div>
                            <p class="ota-tour-route">{{tour_1h_route}}</p>
                        </div>
                        <div>
                            <div class="ota-price-info">
                                {{price_per_pax}} <span class="ota-price-value">60.00 €</span>
                            </div>
                            <div class="time-slots-container">
                                <span class="time-slots-title">{{available_times}}</span>
                                <div class="time-slots-grid">
                                    <button type="button" class="time-pill" data-time="10:00" aria-label="Reservar {{tour_1h_name}} às 10:00">10:00</button>
                                    <button type="button" class="time-pill" data-time="11:30" aria-label="Reservar {{tour_1h_name}} às 11:30">11:30</button>
                                    <button type="button" class="time-pill" data-time="14:00" aria-label="Reservar {{tour_1h_name}} às 14:00">14:00</button>
                                </div>
                            </div>
                        </div>
                    </div>

                    <!-- Card 2: Big Tour -->
                    <div class="ota-tour-card" data-tour-name="{{tour_2h_name}}" data-tour-duration="2h" data-price-per-pax="100.00" data-experience-id="tour-2h">
                        <div>
                            <div class="ota-tour-header">
                                <h3 class="ota-tour-title">{{tour_2h_name}}</h3>
                                <span class="ota-duration-badge">{{tour_2h_duration}}</span>
                            </div>
                            <p class="ota-tour-route">{{tour_2h_route}}</p>
                        </div>
                        <div>
                            <div class="ota-price-info">
                                {{price_per_pax}} <span class="ota-price-value">100.00 €</span>
                            </div>
                            <div class="time-slots-container">
                                <span class="time-slots-title">{{available_times}}</span>
                                <div class="time-slots-grid">
                                    <button type="button" class="time-pill" data-time="10:00" aria-label="Reservar {{tour_2h_name}} às 10:00">10:00</button>
                                    <button type="button" class="time-pill" data-time="11:30" aria-label="Reservar {{tour_2h_name}} às 11:30">11:30</button>
                                    <button type="button" class="time-pill" data-time="14:00" aria-label="Reservar {{tour_2h_name}} às 14:00">14:00</button>
                                </div>
                            </div>
                        </div>
                    </div>

                    <!-- Card 3: Macro Tour -->
                    <div class="ota-tour-card" data-tour-name="{{tour_3h_name}}" data-tour-duration="3h" data-price-per-pax="140.00" data-experience-id="tour-3h">
                        <div>
                            <div class="ota-tour-header">
                                <h3 class="ota-tour-title">{{tour_3h_name}}</h3>
                                <span class="ota-duration-badge">{{tour_3h_duration}}</span>
                            </div>
                            <p class="ota-tour-route">{{tour_3h_route}}</p>
                        </div>
                        <div>
                            <div class="ota-price-info">
                                {{price_per_pax}} <span class="ota-price-value">140.00 €</span>
                            </div>
                            <div class="time-slots-container">
                                <span class="time-slots-title">{{available_times}}</span>
                                <div class="time-slots-grid">
                                    <button type="button" class="time-pill" data-time="10:00" aria-label="Reservar {{tour_3h_name}} às 10:00">10:00</button>
                                    <button type="button" class="time-pill" data-time="11:30" aria-label="Reservar {{tour_3h_name}} às 11:30">11:30</button>
                                    <button type="button" class="time-pill" data-time="14:00" aria-label="Reservar {{tour_3h_name}} às 14:00">14:00</button>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>

                <!-- Form de Checkout (Revelado após escolher horário) -->
                <div class="checkout-form-container" id="checkout-form-container" style="display: none;">
                    <div class="checkout-summary-box">
                        <div class="summary-details">
                            <h4 id="checkout-tour-title">--</h4>
                            <p id="checkout-datetime-details">Data: --/--/---- {{booking_at}} --:--</p>
                        </div>
                        <div class="summary-price-box">
                            <span class="price-breakdown" id="checkout-price-breakdown">0.00€ | -- {{booking_passengers}} x 0.00€</span>
                        </div>
                    </div>
                    
                    <form class="ota-checkout-form" id="ota-checkout-form">
                        <div class="booking-form-row">
                            <div class="form-group">
                                <label for="checkout-name">{{checkout_full_name}}</label>
                                <input type="text" id="checkout-name" required placeholder="Ex: Maria Silva">
                            </div>
                            <div class="form-group">
                                <label for="checkout-email">{{checkout_email}}</label>
                                <input type="email" id="checkout-email" required placeholder="Ex: maria@email.com">
                            </div>
                        </div>
                        <button type="submit" class="btn btn-primary btn-block btn-large track-booking-confirm" id="confirm-booking-btn">{{checkout_confirm_btn}}</button>
                    </form>
                </div>
            </div>
        </section>
"""

# Page content templates
INDEX_MAIN_TEMPLATE = """    <main id="inicio">
        <!-- Hero Section (First Contentful Paint) -->
        <section class="hero-section">
            <div class="hero-bg-overlay"></div>
            <div class="hero-container">
                <div class="hero-content">
                    <span class="hero-badge">{{hero_badge}}</span>
                    <h1 class="hero-title">{{hero_title}}</h1>
                    <p class="hero-lead">
                        {{hero_lead}}
                    </p>
                    
                    <!-- Key Features Info Cards -->
                    <div class="hero-features">
                        <div class="feature-card">
                            <div class="feature-icon" aria-hidden="true">
                                <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 2a8 8 0 0 0-8 8c0 5.25 8 12 8 12s8-6.75 8-12a8 8 0 0 0-8-8z"/><circle cx="12" cy="10" r="3"/></svg>
                            </div>
                            <div class="feature-text">
                                <h3>{{meeting_point_label}}</h3>
                                <p>{{meeting_point_value}}</p>
                            </div>
                        </div>
                        <div class="feature-card">
                            <div class="feature-icon" aria-hidden="true">
                                <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 9l9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><polyline points="9 22 9 12 15 12 15 22"/></svg>
                            </div>
                            <div class="feature-text">
                                <h3>{{pickup_label}}</h3>
                                <p>{{pickup_value}}</p>
                            </div>
                        </div>
                    </div>

                    <div class="hero-actions">
                        <a href="#reserva" class="btn btn-primary" id="hero-cta-btn">{{hero_cta}}</a>
                        <a href="{{relative_path}}tours.html" class="btn btn-secondary" id="hero-secondary-btn">{{hero_secondary_cta}}</a>
                    </div>

                    <div class="hero-google-rating" aria-label="Google Reviews">
                        <div class="rating-stars" aria-hidden="true">
                            <svg class="star-icon" viewBox="0 0 24 24"><path d="M12 17.27L18.18 21l-1.64-7.03L22 9.24l-7.19-.61L12 2 9.19 8.63 2 9.24l5.46 4.73L5.82 21z"/></svg>
                            <svg class="star-icon" viewBox="0 0 24 24"><path d="M12 17.27L18.18 21l-1.64-7.03L22 9.24l-7.19-.61L12 2 9.19 8.63 2 9.24l5.46 4.73L5.82 21z"/></svg>
                            <svg class="star-icon" viewBox="0 0 24 24"><path d="M12 17.27L18.18 21l-1.64-7.03L22 9.24l-7.19-.61L12 2 9.19 8.63 2 9.24l5.46 4.73L5.82 21z"/></svg>
                            <svg class="star-icon" viewBox="0 0 24 24"><path d="M12 17.27L18.18 21l-1.64-7.03L22 9.24l-7.19-.61L12 2 9.19 8.63 2 9.24l5.46 4.73L5.82 21z"/></svg>
                            <svg class="star-icon" viewBox="0 0 24 24"><path d="M12 17.27L18.18 21l-1.64-7.03L22 9.24l-7.19-.61L12 2 9.19 8.63 2 9.24l5.46 4.73L5.82 21z"/></svg>
                        </div>
                        <span class="rating-value"><strong>5.0</strong>/5</span>
                        <span class="rating-text">{{hero_reviews_rating}}</span>
                        <a href="https://search.google.com/local/writereview?q=LisbonTuk4U+Lisboa" target="_blank" rel="noopener noreferrer" class="rating-link track-google-review">{{hero_reviews_link}}</a>
                    </div>
                </div>
                
                <!-- Hero Image Showcase -->
                <div class="hero-image-showcase">
                    <div class="tuk-badge-floating">{{hero_electric_badge}}</div>
                    <img src="{{relative_path}}assets/img/hero-tuk-tuk.webp" alt="Tuk-tuk azul decorado com flores e a guia Susane" class="hero-img" loading="eager">
                </div>
            </div>
        </section>

        <!-- Tours Section -->
        <section id="passeios" class="section-container">
            <h2 class="section-title">{{tours_section_title}}</h2>
            <p class="section-subtitle">{{tours_section_subtitle}}</p>
            <div class="tours-grid">
                <div class="tour-card">
                    <h3>{{tour_1_title}}</h3>
                    <p>{{tour_1_desc}}</p>
                </div>
                <div class="tour-card">
                    <h3>{{tour_2_title}}</h3>
                    <p>{{tour_2_desc}}</p>
                </div>
            </div>
        </section>

        <!-- About Section -->
        <section id="sobre" class="section-container bg-light">
            <h2 class="section-title">{{about_section_title}}</h2>
            <p class="section-subtitle">{{about_section_subtitle}}</p>
            <div class="about-grid">
                <div class="about-image-wrapper">
                    <img src="{{relative_path}}assets/img/guia-susane.webp" alt="Guia certificada Susane" class="about-img" loading="lazy">
                </div>
                <div class="about-text">
                    <p>{{about_bio_p1}}</p>
                    <p>{{about_bio_p2}}</p>
                </div>
            </div>
        </section>

        <!-- Gallery Section -->
        <section id="galeria" class="section-container">
            <h2 class="section-title">{{gallery_section_title}}</h2>
            <p class="section-subtitle">{{gallery_section_subtitle}}</p>
            <div class="gallery-grid">
                <div class="gallery-item">
                    <img src="{{relative_path}}assets/img/torre-belem.webp" alt="{{gallery_cap_3}}" class="gallery-thumb" loading="lazy">
                    <div class="gallery-caption">{{gallery_cap_3}}</div>
                </div>
                <div class="gallery-item">
                    <img src="{{relative_path}}assets/img/se-lisboa.webp" alt="{{gallery_cap_4}}" class="gallery-thumb" loading="lazy">
                    <div class="gallery-caption">{{gallery_cap_4}}</div>
                </div>
            </div>
        </section>

        {{booking_widget}}

        <!-- Google Reviews Section -->
        <section id="reviews" class="section-container bg-light">
            <div class="reviews-header">
                <span class="reviews-badge">{{reviews_badge}}</span>
                <h2 class="section-title">{{reviews_title}}</h2>
                <div class="google-score-box">
                    <div class="google-logo-wrapper">
                        <svg viewBox="0 0 24 24" width="32" height="32" style="vertical-align: middle;"><path fill="#4285F4" d="M22.56 12.25c0-.78-.07-1.53-.2-2.25H12v4.26h5.92c-.26 1.37-1.04 2.53-2.21 3.31v2.77h3.57c2.08-1.92 3.28-4.74 3.28-8.09z"/><path fill="#34A853" d="M12 23c2.97 0 5.46-.98 7.28-2.66l-3.57-2.77c-.98.66-2.23 1.06-3.71 1.06-2.86 0-5.29-1.93-6.16-4.53H2.18v2.84C3.99 20.53 7.7 23 12 23z"/><path fill="#FBBC05" d="M5.84 14.09c-.22-.66-.35-1.36-.35-2.09s.13-1.43.35-2.09V7.06H2.18C1.43 8.55 1 10.22 1 12s.43 3.45 1.18 4.94l2.85-2.22c-.08-.24-.13-.49-.13-.63z"/><path fill="#EA4335" d="M12 5.38c1.62 0 3.06.56 4.21 1.64l3.15-3.15C17.45 2.09 14.97 1 12 1 7.7 1 3.99 3.47 2.18 7.06l3.66 2.84c.87-2.6 3.3-4.52 6.16-4.52z"/></svg>
                    </div>
                    <div class="score-details">
                        <span class="score-stars">{{reviews_score_stars}}</span>
                        <span class="score-text"><strong>{{reviews_score_subtitle}}</strong></span>
                        <span class="score-count">{{reviews_score_count}} <strong>{{reviews_score_agency}}</strong></span>
                    </div>
                </div>
            </div>

            <div class="reviews-widget-wrapper">
                <script type="text/javascript" src="https://grwapi.net/widget.min.js" async></script>
                <div class="review-widget_net" data-uuid="6ab5945e-7e89-46c4-9d42-30739c08ed47" data-template="2" data-lang="{{lang_code}}" data-theme="light"></div>

                <script type="text/javascript" src="https://grwapi.net/widget.min.js" async></script>
                <div class="review-widget_net" data-uuid="6ab5945e-7e89-46c4-9d42-30739c08ed47" data-template="10" data-lang="{{lang_code}}" data-theme="light"></div>
            </div>

            <div class="reviews-actions">
                <a href="https://search.google.com/local/writereview?q=LisbonTuk4U+Lisboa" target="_blank" rel="noopener noreferrer" class="btn btn-secondary track-google-review">
                    <svg viewBox="0 0 24 24" width="18" height="18" fill="currentColor" style="vertical-align: middle; margin-right: 8px; margin-top: -3px;"><path d="M12.24 10.285V14.4h6.887c-.648 2.41-2.519 4.114-5.136 4.114-3.555 0-6.433-2.878-6.433-6.433s2.878-6.433 6.433-6.433c1.648 0 3.134.62 4.27 1.636l3.1-3.1C19.394 2.376 16.05 1 12.24 1 5.926 1 12.24s4.926 11.24 11.24 11.24c6.302 0 11.274-4.428 11.274-11.24 0-.765-.082-1.503-.223-2.215H12.24z"/></svg>
                    {{write_review_btn}}
                </a>
            </div>
        </section>

        <!-- Contact section -->
        <section id="contacto" class="section-container bg-light">
            <h2 class="section-title">{{contact_section_title}}</h2>
            <p class="section-subtitle">{{contact_section_subtitle}}</p>
            <div class="booking-form-wrapper">
                <form class="booking-form" id="booking-form">
                    <div class="form-group">
                        <label for="form-name">{{contact_form_name}}</label>
                        <input type="text" id="form-name" required placeholder="Ex: Maria Silva">
                    </div>
                    <div class="form-group">
                        <label for="form-email">{{contact_form_email}}</label>
                        <input type="email" id="form-email" required placeholder="Ex: maria@email.com">
                    </div>
                    <button type="submit" class="btn btn-primary btn-block" id="form-submit-btn">{{contact_form_submit}}</button>
                </form>
            </div>
        </section>
    </main>
"""

ABOUT_MAIN_TEMPLATE = """    <main id="sobre-page">
        <section class="section-container">
            <h1 class="section-title">{{about_section_title}}</h1>
            <p class="section-subtitle">{{about_section_subtitle}}</p>
            <div class="about-grid">
                <div class="about-image-wrapper">
                    <img src="{{relative_path}}assets/img/guia-susane.webp" alt="Guia certificada Susane" class="about-img" loading="eager">
                </div>
                <div class="about-text">
                    <p>{{about_bio_p1}}</p>
                    <p>{{about_bio_p2}}</p>
                    <p>{{about_bio_p3}}</p>
                    <p>{{about_bio_p4}}</p>
                </div>
            </div>
        </section>
    </main>
"""

TOURS_MAIN_TEMPLATE = """    <main id="tours-page">
        <section class="section-container">
            <h1 class="section-title">{{tours_section_title}}</h1>
            <p class="section-subtitle">{{tours_section_subtitle}}</p>
            <div class="tours-grid" style="margin-bottom: 4rem;">
                <div class="tour-card">
                    <h3>{{tour_1_title}}</h3>
                    <p>{{tour_1_desc}}</p>
                </div>
                <div class="tour-card">
                    <h3>{{tour_2_title}}</h3>
                    <p>{{tour_2_desc}}</p>
                </div>
            </div>
        </section>

        {{booking_widget}}
    </main>
"""

GALLERY_MAIN_TEMPLATE = """    <main id="gallery-page">
        <section class="section-container">
            <h1 class="section-title">{{gallery_section_title}}</h1>
            <p class="section-subtitle">{{gallery_section_subtitle}}</p>
            <div class="gallery-grid">
                <div class="gallery-item">
                    <img src="{{relative_path}}assets/img/hero-tuk-tuk.webp" alt="{{gallery_cap_1}}" class="gallery-thumb" loading="lazy">
                    <div class="gallery-caption">{{gallery_cap_1}}</div>
                </div>
                <div class="gallery-item">
                    <img src="{{relative_path}}assets/img/guia-susane.webp" alt="{{gallery_cap_2}}" class="gallery-thumb" loading="lazy">
                    <div class="gallery-caption">{{gallery_cap_2}}</div>
                </div>
                <div class="gallery-item">
                    <img src="{{relative_path}}assets/img/torre-belem.webp" alt="{{gallery_cap_3}}" class="gallery-thumb" loading="lazy">
                    <div class="gallery-caption">{{gallery_cap_3}}</div>
                </div>
                <div class="gallery-item">
                    <img src="{{relative_path}}assets/img/se-lisboa.webp" alt="{{gallery_cap_4}}" class="gallery-thumb" loading="lazy">
                    <div class="gallery-caption">{{gallery_cap_4}}</div>
                </div>
            </div>
        </section>
    </main>
"""

CONTACT_MAIN_TEMPLATE = """    <main id="contact-page">
        <section class="section-container">
            <h1 class="section-title">{{contact_section_title}}</h1>
            <p class="section-subtitle">{{contact_section_subtitle}}</p>
            <div class="booking-form-wrapper" style="margin-bottom: 4rem;">
                <form class="booking-form" id="booking-form">
                    <div class="form-group">
                        <label for="form-name">{{contact_form_name}}</label>
                        <input type="text" id="form-name" required placeholder="Ex: Maria Silva">
                    </div>
                    <div class="form-group">
                        <label for="form-email">{{contact_form_email}}</label>
                        <input type="email" id="form-email" required placeholder="Ex: maria@email.com">
                    </div>
                    <button type="submit" class="btn btn-primary btn-block" id="form-submit-btn">{{contact_form_submit}}</button>
                </form>
            </div>
            
            <div style="max-width: 600px; margin: 0 auto; text-align: center;">
                <h3>{{contact_meeting_point}}</h3>
                <p>{{contact_meeting_desc}}</p>
                <p style="margin-top: 1rem; font-size: 0.95rem; color: var(--color-text-light);">{{contact_pickup_desc}}</p>
            </div>
        </section>
    </main>
"""

# Mappings of files to their respective content templates
pages = {
    'index.html': INDEX_MAIN_TEMPLATE,
    'about.html': ABOUT_MAIN_TEMPLATE,
    'tours.html': TOURS_MAIN_TEMPLATE,
    'gallery.html': GALLERY_MAIN_TEMPLATE,
    'contact.html': CONTACT_MAIN_TEMPLATE
}

# Generate hreflang tags for a given page and active language
def get_hreflang_tags(page_name):
    base_url = "https://lisbontuk4u.com"
    tags = []
    
    # x-default
    x_default_url = f"{base_url}/{page_name}" if page_name != "index.html" else f"{base_url}/"
    tags.append(f'<link rel="alternate" hreflang="x-default" href="{x_default_url}">')
    
    # pt (root)
    pt_url = f"{base_url}/{page_name}" if page_name != "index.html" else f"{base_url}/"
    tags.append(f'<link rel="alternate" hreflang="pt" href="{pt_url}">')
    
    # en, es, it, fr
    for lang in folders:
        lang_url = f"{base_url}/{lang}/{page_name}" if page_name != "index.html" else f"{base_url}/{lang}/"
        tags.append(f'<link rel="alternate" hreflang="{lang}" href="{lang_url}">')
        
    return "\n    ".join(tags)

# Generate language switcher HTML block (desktop & mobile)
def get_language_switchers(lang_code, relative_path, page_name):
    # Desktop Lang Selector
    desktop_elements = []
    # PT (root)
    pt_link = f"{relative_path}{page_name}"
    if lang_code == 'pt':
        desktop_elements.append(f'<button class="lang-btn-active" id="lang-btn-pt">PT</button>')
    else:
        desktop_elements.append(f'<a href="{pt_link}" class="lang-btn-link" id="lang-btn-pt">PT</a>')
        
    # Other languages
    for l in folders:
        if l == lang_code:
            desktop_elements.append(f'<button class="lang-btn-active" id="lang-link-{l}">{l.upper()}</button>')
        else:
            # If we are currently in a subfolder (e.g. 'en/'), relative paths to other folders (e.g. 'es/') need to go up one level
            if lang_code == 'pt':
                l_link = f"{l}/{page_name}"
            else:
                l_link = f"../{l}/{page_name}"
            desktop_elements.append(f'<a href="{l_link}" class="lang-btn-link" id="lang-link-{l}">{l.upper()}</a>')
            
    # Mobile Lang Selector (Pills grid in drawer)
    mobile_elements = []
    # PT
    pt_active_class = "active" if lang_code == 'pt' else ""
    mobile_elements.append(f'<a href="{pt_link}" class="lang-grid-item {pt_active_class}" id="mobile-lang-pt">Português</a>')
    
    names = {'en': 'English', 'es': 'Español', 'it': 'Italiano', 'fr': 'Français'}
    for l in folders:
        active_class = "active" if l == lang_code else ""
        if lang_code == 'pt':
            l_link = f"{l}/{page_name}"
        else:
            l_link = f"../{l}/{page_name}"
        mobile_elements.append(f'<a href="{l_link}" class="lang-grid-item {active_class}" id="mobile-lang-{l}">{names[l]}</a>')
        
    return "\n                ".join(desktop_elements), "\n                ".join(mobile_elements)

# Main generation loop
def generate():
    # 1. Generate Portuguese root files (PT)
    pt_trans = translations['pt']
    relative_path = "" # PT is at the root
    
    for filename, content_template in pages.items():
        # Setup specific titles/descriptions
        page_key = filename.split('.')[0]
        page_title = pt_trans[f'title_{page_key}']
        meta_description = pt_trans[f'desc_{page_key}']
        
        # Build hreflangs and switchers
        hreflangs = get_hreflang_tags(filename)
        desktop_switcher, mobile_switcher = get_language_switchers('pt', relative_path, filename)
        
        # Build HTML content
        full_html = HEADER_TEMPLATE + content_template + FOOTER_TEMPLATE
        
        # Set active navigation highlights
        active_class_map = {
            'index.html': ('active', '', '', '', ''),
            'tours.html': ('', 'active', '', '', ''),
            'about.html': ('', '', 'active', '', ''),
            'gallery.html': ('', '', '', 'active', ''),
            'contact.html': ('', '', '', '', 'active')
        }
        act_home, act_tours, act_about, act_gallery, act_contact = active_class_map[filename]
        
        # Perform template substitutions
        full_html = full_html.replace('{{lang_code}}', 'pt')
        full_html = full_html.replace('{{page_title}}', page_title)
        full_html = full_html.replace('{{meta_description}}', meta_description)
        full_html = full_html.replace('{{hreflang_tags}}', hreflangs)
        full_html = full_html.replace('{{relative_path}}', relative_path)
        full_html = full_html.replace('{{lang_switcher_desktop}}', desktop_switcher)
        full_html = full_html.replace('{{lang_switcher_mobile}}', mobile_switcher)
        full_html = full_html.replace('{{active_home}}', act_home)
        full_html = full_html.replace('{{active_tours}}', act_tours)
        full_html = full_html.replace('{{active_about}}', act_about)
        full_html = full_html.replace('{{active_gallery}}', act_gallery)
        full_html = full_html.replace('{{active_contact}}', act_contact)
        
        # Dynamic booking widget replacement if section contains it
        if '{{booking_widget}}' in full_html:
            full_html = full_html.replace('{{booking_widget}}', BOOKING_WIDGET_TEMPLATE)
            
        # UI & content replacements
        for key, value in pt_trans.items():
            full_html = full_html.replace(f'{{{{{key}}}}}', str(value))
            
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(full_html)
        print(f"Created root file: {filename} (PT)")
        
    # 2. Generate Translated files for subfolders (EN, ES, IT, FR)
    for lang in folders:
        lang_trans = translations[lang]
        relative_path = "../" # Inside lang/ folder, need to go up to access assets/css/js
        
        for filename, content_template in pages.items():
            # Setup specific titles/descriptions
            page_key = filename.split('.')[0]
            page_title = lang_trans[f'title_{page_key}']
            meta_description = lang_trans[f'desc_{page_key}']
            
            # Build hreflangs and switchers
            hreflangs = get_hreflang_tags(filename)
            desktop_switcher, mobile_switcher = get_language_switchers(lang, relative_path, filename)
            
            # Build HTML content
            full_html = HEADER_TEMPLATE + content_template + FOOTER_TEMPLATE
            
            # Set active navigation highlights
            active_class_map = {
                'index.html': ('active', '', '', '', ''),
                'tours.html': ('', 'active', '', '', ''),
                'about.html': ('', '', 'active', '', ''),
                'gallery.html': ('', '', '', 'active', ''),
                'contact.html': ('', '', '', '', 'active')
            }
            act_home, act_tours, act_about, act_gallery, act_contact = active_class_map[filename]
            
            # Perform template substitutions
            full_html = full_html.replace('{{lang_code}}', lang)
            full_html = full_html.replace('{{page_title}}', page_title)
            full_html = full_html.replace('{{meta_description}}', meta_description)
            full_html = full_html.replace('{{hreflang_tags}}', hreflangs)
            full_html = full_html.replace('{{relative_path}}', relative_path)
            full_html = full_html.replace('{{lang_switcher_desktop}}', desktop_switcher)
            full_html = full_html.replace('{{lang_switcher_mobile}}', mobile_switcher)
            full_html = full_html.replace('{{active_home}}', act_home)
            full_html = full_html.replace('{{active_tours}}', act_tours)
            full_html = full_html.replace('{{active_about}}', act_about)
            full_html = full_html.replace('{{active_gallery}}', act_gallery)
            full_html = full_html.replace('{{active_contact}}', act_contact)
            
            # Dynamic booking widget replacement if section contains it
            if '{{booking_widget}}' in full_html:
                full_html = full_html.replace('{{booking_widget}}', BOOKING_WIDGET_TEMPLATE)
                
            # UI & content replacements
            for key, value in lang_trans.items():
                full_html = full_html.replace(f'{{{{{key}}}}}', str(value))
                
            out_path = os.path.join(lang, filename)
            with open(out_path, 'w', encoding='utf-8') as f:
                f.write(full_html)
            print(f"Created file: {out_path} ({lang.upper()})")
            
    print("All pages successfully generated!")

if __name__ == '__main__':
    generate()
