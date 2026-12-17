#!/usr/bin/env python3
"""Genera la web de PULSO en castellano (index.html) e inglés (en/index.html).

Los textos de los dos idiomas viven aquí, juntos, para que no se separen.
Uso:  python3 build.py   (necesita Pillow solo para leer el tamaño de las imágenes)
"""
from html import escape
from pathlib import Path
from urllib.parse import quote

from PIL import Image

RAIZ = Path(__file__).resolve().parent
DOMINIO = "https://pulso-futsal.com"
# Correo de contacto de PULSO (Zoho, desde el 16/11/2026).
CORREO_PULSO = "hola@pulso-futsal.com"
CORREO = CORREO_PULSO
# Teléfono de contacto, escrito como TEXTO en el pie (1/12/2026: legibilidad para IA).
TELEFONO = "+34 606 88 98 72"
TELEFONO_TEL = "+34606889872"

# Descripciones para los datos estructurados (JSON-LD) y /llms.txt.
# Neutras a propósito: ni club real ni jugadores.
DESC_LD = {
    "es": ("PULSO es un sistema para equipos de fútbol sala con dos piezas: un crono de partido "
           "para el iPad del banquillo (tiempo, cambios, goles, faltas, disparos e informe del "
           "partido en PDF) y una web de datos de rendimiento (carga de entrenamiento, bienestar, "
           "peso, estadísticas de partido y scouting del rival)."),
    "en": ("PULSO is a system for futsal teams with two parts: a match timer for the iPad on the "
           "bench (time, substitutions, goals, fouls, shots and a PDF match report) and a web app "
           "for performance data (training load, wellness, weight, match statistics and opponent "
           "scouting)."),
}

LOGO = ('<svg viewBox="0 0 120 64" aria-hidden="true" focusable="false">'
        '<ellipse cx="60" cy="32" rx="55" ry="27" fill="none" stroke="#0b2545" stroke-width="5"/>'
        '<polyline points="17,32 46,32 51,27 56,36 63,15 70,46 77,32 103,32" fill="none" '
        'stroke="#e63946" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/></svg>')

ICONOS = {
    "ipad": '<rect x="4" y="2" width="16" height="20" rx="2.5"/><circle cx="12" cy="18.5" r=".8"/>',
    "senal": '<path d="M2 8.5a15 15 0 0 1 20 0M5 12a10 10 0 0 1 14 0M8.5 15.5a5 5 0 0 1 7 0"/><path d="M3 3l18 18"/>',
    "enlace": '<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/>',
    "banquillo": '<path d="M12 3v3M5 21l2-7h10l2 7M4 14h16"/><circle cx="12" cy="9" r="3"/>',
    "papel": '<path d="M7 3h7l4 4v14H7z"/><path d="M14 3v4h4M10 12h5M10 16h5"/>',
    "pulso": '<path d="M2 12h5l2-4 3 9 3-12 2 7h5"/>',
    "movil": '<rect x="7" y="2" width="10" height="20" rx="2"/><path d="M11 18h2"/>',
    "lupa": '<circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/>',
    "escudo": '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M9 12l2 2 4-4"/>',
    "idiomas": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3.5 3 14.5 0 18M12 3c-3 3.5-3 14.5 0 18"/>',
    "ajustes": '<path d="M4 6h10M18 6h2M4 12h4M12 12h8M4 18h12M20 18h0"/><circle cx="16" cy="6" r="2"/><circle cx="10" cy="12" r="2"/><circle cx="18" cy="18" r="2"/>',
    "correo": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
    "tel": '<path d="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A17 17 0 0 1 3 5a2 2 0 0 1 2-2z"/>',
    "wa": '<path d="M4 20l1.3-3.9A8.5 8.5 0 1 1 8 19z"/><path d="M9 9.5c0 3 2.5 5.5 5.5 5.5l1-1.5-2-1-1 1c-1-.5-2-1.5-2.5-2.5l1-1-1-2z"/>',
}


def icono(nombre):
    return (f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{ICONOS[nombre]}</svg>')


def mailto(asunto, cuerpo):
    return f"mailto:{CORREO}?subject={quote(asunto)}&body={quote(cuerpo)}"


# Demo pública de PULSO (pide su clave de demo, como hoy).
DEMO_URL = "https://demo.pulso-futsal.com"
# WhatsApp de contacto (mismo número que el teléfono).
WA_NUM = "34606889872"

ICONOS.update({
    "reloj": '<circle cx="12" cy="13" r="8"/><path d="M12 9v4l2.5 2.5M9 2h6"/>',
    "servidor": '<rect x="3" y="4" width="18" height="7" rx="1.5"/><rect x="3" y="13" width="18" height="7" rx="1.5"/><path d="M7 7.5h.01M7 16.5h.01"/>',
    "pantalla": '<rect x="2" y="4" width="20" height="13" rx="2"/><path d="M8 21h8M12 17v4"/>',
    "candado": '<rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>',
    "salud": '<path d="M12 21s-7-4.5-9-9.5C1.6 7.8 4 4.5 7.3 4.5c2 0 3.5 1.2 4.7 2.8 1.2-1.6 2.7-2.8 4.7-2.8 3.3 0 5.7 3.3 4.3 7-2 5-9 9.5-9 9.5z"/>',
    "europa": '<circle cx="12" cy="12" r="9"/><path d="M12 6.5v.01M15.9 8.1v.01M17.5 12v.01M15.9 15.9v.01M12 17.5v.01M8.1 15.9v.01M6.5 12v.01M8.1 8.1v.01"/>',
    "casa": '<path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-6h4v6"/>',
    "entrar": '<path d="M14 4h4a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2h-4"/><path d="M3 12h12M11 8l4 4-4 4"/>',
    "ojo": '<path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
})

T = {
    "es": {
        "lang": "es", "otro": "en", "ruta_otro": "en/", "pref": "",
        "title": "PULSO · Crono de partido y plataforma de rendimiento para fútbol sala",
        "desc": "PULSO: el crono de partido para el iPad y la web del cuerpo técnico con estadísticas, informes, carga del jugador y scouting. En uso en Inter JP Financial.",
        "saltar": "Saltar al contenido",
        "nav": [("que-hace", "Qué hace"), ("como-funciona", "Cómo funciona"), ("seguridad", "Seguridad"), ("paquetes", "Paquetes"), ("contacto", "Contacto")],
        "menu": "Menú",
        "ver_demo": "Ver demo", "entrar": "Entrar",
        "etiqueta": "Fútbol sala · partido y rendimiento",
        "h1": "El partido y el físico de tu equipo, <em>en un solo sitio</em>.",
        "entradilla": "Un crono de partido para el iPad del banquillo y una web para el cuerpo técnico con las estadísticas, los informes, la carga de cada jugador y el scouting de cada rival.",
        "demo_nota": "La demo tiene jugadores y partidos inventados y pide una clave: <a href=\"{m}\">pídenosla</a>.",
        "aval_t": "En uso en Inter JP Financial",
        "aval_p": "Creado por Arkaitz Sisniega, preparador físico del club. Se usa cada semana en entrenos y partidos.",
        "alt_inter": "Escudo de Inter fútbol sala",
        "alt_hero_ipad": "El crono de PULSO en un iPad durante un partido: reloj, marcador y minutos de cada jugador en pista",
        "alt_hero_web": "Semáforo del equipo en la web de PULSO",
        # Qué hace
        "qh_h": "Qué hace PULSO",
        "qh_p": "Cuatro cosas que el cuerpo técnico hace cada semana, en un mismo sistema. Lo que apuntas en el crono pasa a la web.",
        "en_los_dos": "Básico y Premium", "solo_premium": "Premium",
        "qh": [
            ("crono", "reloj", "basico", "Crono de partido",
             "En el iPad del banquillo. Apuntas el partido mientras se juega y, al acabar, el informe ya está hecho.",
             ["Minutos y rotaciones de cada jugador, en directo", "Goles con su jugada y el quinteto que estaba en pista", "Sin cobertura y sin instalar nada: se abre una dirección y listo"],
             "img/{L}/crono_09_cronograma.webp", "ipad"),
            ("estadisticas", "papel", "basico", "Estadísticas e informes",
             "Cada partido y la temporada entera, en la web. El informe del partido, en PDF con un botón.",
             ["Disparos, pérdidas, recuperaciones y faltas, a favor y en contra", "Desde qué zona se tira y a qué parte de la portería", "Totales de la temporada, jugador a jugador"],
             "img/{L}/web_24_zonas_partido.webp", "web"),
            ("carga", "pulso", "premium", "Carga y estado del jugador",
             "Quién está fresco y a quién hay que mirar primero, en una sola pantalla.",
             ["Carga de entrenamiento: esfuerzo percibido × minutos", "Bienestar y peso, que los jugadores responden desde el móvil", "Semáforo del equipo y ficha de cada jugador"],
             "img/{L}/web_01_semaforo.webp", "web"),
            ("scouting", "lupa", "premium", "Scouting de rivales",
             "El rival, antes del partido: cómo marca, quién tira y a dónde.",
             ["Cómo marca cada rival: banda, córner, contraataque, 5x4…", "Penaltis y 10 metros: quién tira, quién para y a qué zona", "Informe del rival en PDF antes de cada partido"],
             "img/{L}/web_40_scout_comparativa.webp", "web"),
        ],
        "qh_nota": "Todas las capturas son de la demo, con jugadores, partidos y rivales inventados.",
        # Cómo funciona
        "f_h": "Cómo funciona",
        "f_p": "Tres pasos y nada que pasar a limpio.",
        "f": [
            ("ipad", "El club usa el crono en el iPad", "En el banquillo, durante el partido. No hace falta cobertura: el iPad lo guarda todo."),
            ("servidor", "Los datos quedan guardados en el servidor", "En cuanto el iPad tiene internet, el partido se guarda en nuestro servidor. Si un iPad se rompe, no se pierde nada."),
            ("pantalla", "El cuerpo técnico lo ve en su web", "Desde el ordenador o el móvil, cada uno con su acceso: estadísticas, informes y, en Premium, la carga y el scouting."),
        ],
        "f_alta": "Para empezar, nos mandáis un Excel con el escudo, la plantilla y quién lo va a usar. Nosotros lo dejamos todo listo y enseñamos a usarlo.",
        # Seguridad
        "s_h": "Seguridad y datos",
        "s_p": "Los datos de tu club son de tu club. Nosotros los guardamos y los cuidamos.",
        "s": [
            ("casa", "Cada club, en su espacio", "Su web, su dirección y sus datos, separados de los de cualquier otro club."),
            ("europa", "Servidores en la Unión Europea", "La web y la copia de los partidos están en Alemania. Tratamos los datos conforme al RGPD."),
            ("candado", "Acceso personal", "Cada persona entra con su correo y su contraseña. Desde un aparato nuevo, le pedimos además un código por correo."),
            ("salud", "La salud, solo para quien toca", "Los datos médicos solo los ve quien el club decida. Para abrir el detalle de una lesión se vuelve a pedir la contraseña."),
        ],
        "s_web": "Esta web no usa cookies ni analítica y no tiene formularios: si nos escribes, es por correo o por WhatsApp.",
        # Paquetes
        "pq_h": "Paquetes",
        "pq_p": "Dos paquetes. El precio depende del club y de lo que necesite: pregúntanos sin compromiso.",
        "pq": [
            ("Básico", "Para el partido", ["Crono de partido en el iPad", "Informe del partido en PDF", "Estadísticas de cada partido en la web", "Totales de la temporada, jugador a jugador", "Copia de cada partido en el servidor"]),
            ("Premium", "Todo el día a día", ["Todo lo del Básico", "Carga de entrenamiento, bienestar y peso", "Lesiones y salud", "Scouting de rivales, penaltis y 10 metros", "Calendario, planificación y tareas de entrenamiento"]),
        ],
        "pq_dest": "El más completo",
        "pq_nota": "Los dos se adaptan a tu club: escudo, colores y competiciones. El crono funciona en castellano, inglés e italiano.",
        "pq_boton": "Pedir información",
        # Contacto
        "k_h": "Hablemos",
        "k_p": "Cuéntanos tu club y te enseñamos PULSO. Sin compromiso.",
        "k_demo_t": "Prueba la demo",
        "k_demo_p": "Un club inventado, con sus jugadores, partidos y rivales, para verlo todo por dentro. Pide la clave y entra.",
        "k_demo_clave": "Pedir la clave",
        "k_demo_asunto": "PULSO: clave de la demo",
        "k_demo_cuerpo": "Hola, Arkaitz:\n\nMe gustaría probar la demo de PULSO.\n\nClub:\nEquipo / categoría:\nMi cargo:\n\nGracias.",
        "k_hab_t": "Escríbenos o llámanos",
        "k_hab_p": "Te respondemos lo antes posible.",
        "k_correo": "Correo",
        "k_correo_asunto": "Información sobre PULSO",
        "k_correo_cuerpo": "Hola, Arkaitz:\n\nMe gustaría recibir información sobre PULSO.\n\nClub:\nEquipo / categoría:\n\nGracias.",
        "k_wa": "WhatsApp",
        "k_wa_texto": "Hola, Arkaitz. Me gustaría recibir información sobre PULSO.",
        "k_tel": "Teléfono",
        "k_persona": "Arkaitz Sisniega · Preparador físico de Inter JP Financial",
        "pie": "Creado por Arkaitz Sisniega · En uso en Inter JP Financial",
        "pie2": "Capturas de la demo, con datos inventados.",
        "pie_contacto": "Contacto",
        "marcas": "El escudo de Inter JP Financial solo indica el club en el que se usa PULSO. PULSO es un proyecto independiente de Arkaitz Sisniega: ni el club ni su patrocinador lo comercializan ni lo respaldan comercialmente.",
        "l_aviso": "Aviso legal", "l_priv": "Privacidad", "f_aviso": "aviso-legal.html", "f_priv": "privacidad.html", "volver": "Volver a la página principal",
        "ampliar": "(se abre a tamaño completo)",
        # /entrar (provisional: la fase 2 la sustituye por la puerta de verdad)
        "e_title": "Entrar · PULSO",
        "e_et": "Acceso para clubes",
        "e_h": "Próximamente: acceso personal para clubes",
        "e_p": "Muy pronto, cada persona de un club podrá entrar aquí con su correo y su contraseña y llegar directamente a la web de su club.",
        "e_p2": "Si tu club ya usa PULSO, de momento entra por la dirección de tu club, como hasta ahora.",
        "e_volver": "Volver a la portada",
    },
    "en": {
        "lang": "en", "otro": "es", "ruta_otro": "../", "pref": "../",
        "title": "PULSO · Match timer and performance platform for futsal",
        "desc": "PULSO: the match timer for the iPad and the coaching staff's web app with stats, reports, player load and scouting. In use at Inter JP Financial.",
        "saltar": "Skip to content",
        "nav": [("que-hace", "What it does"), ("como-funciona", "How it works"), ("seguridad", "Security"), ("paquetes", "Plans"), ("contacto", "Contact")],
        "menu": "Menu",
        "ver_demo": "View demo", "entrar": "Log in",
        "etiqueta": "Futsal · matches and performance",
        "h1": "Your team's matches and fitness, <em>all in one place</em>.",
        "entradilla": "A match timer for the iPad on the bench and a web app for the coaching staff with stats, reports, each player's load and scouting for every opponent.",
        "demo_nota": "The demo has invented players and matches and needs a password: <a href=\"{m}\">ask us for it</a>.",
        "aval_t": "In use at Inter JP Financial",
        "aval_p": "Created by Arkaitz Sisniega, the club's strength and conditioning coach. Used every week in training and matches.",
        "alt_inter": "Inter futsal crest",
        "alt_hero_ipad": "The PULSO timer on an iPad during a match: clock, score and minutes for each player on court",
        "alt_hero_web": "Squad traffic light on the PULSO web app",
        "qh_h": "What PULSO does",
        "qh_p": "Four things the coaching staff does every week, in one system. What you log on the timer goes to the web app.",
        "en_los_dos": "Basic and Premium", "solo_premium": "Premium",
        "qh": [
            ("crono", "reloj", "basico", "Match timer",
             "On the iPad on the bench. You log the match as it is played and, when it ends, the report is already done.",
             ["Minutes and rotations for each player, live", "Goals with the move and the five on court", "No signal and nothing to install: open an address and go"],
             "img/{L}/crono_09_cronograma.webp", "ipad"),
            ("estadisticas", "papel", "basico", "Stats and reports",
             "Every match and the whole season, on the web. The match report as a PDF with one button.",
             ["Shots, turnovers, recoveries and fouls, for and against", "Where shots come from and which part of the goal they go to", "Season totals, player by player"],
             "img/{L}/web_24_zonas_partido.webp", "web"),
            ("carga", "pulso", "premium", "Player load and status",
             "Who is fresh and who to look at first, on a single screen.",
             ["Training load: perceived exertion × minutes", "Wellness and weight, answered by the players on their phones", "Squad traffic light and a profile for each player"],
             "img/{L}/web_01_semaforo.webp", "web"),
            ("scouting", "lupa", "premium", "Opponent scouting",
             "The opponent, before the match: how they score, who shoots and where.",
             ["How each opponent scores: wing, corner, counter-attack, 5v4…", "Penalties and 10-metre kicks: who shoots, who saves and where", "Opponent report as a PDF before every match"],
             "img/{L}/web_40_scout_comparativa.webp", "web"),
        ],
        "qh_nota": "All screenshots come from the demo, with invented players, matches and opponents.",
        "f_h": "How it works",
        "f_p": "Three steps and nothing to write up afterwards.",
        "f": [
            ("ipad", "The club uses the timer on the iPad", "On the bench, during the match. No signal needed: the iPad keeps everything."),
            ("servidor", "The data is saved on the server", "As soon as the iPad is online, the match is saved on our server. If an iPad breaks, nothing is lost."),
            ("pantalla", "The coaching staff sees it on their web app", "On a computer or a phone, each person with their own login: stats, reports and, with Premium, load and scouting."),
        ],
        "f_alta": "To get started, you send us a spreadsheet with your crest, your squad and who will use it. We set everything up and show you how to use it.",
        "s_h": "Security and data",
        "s_p": "Your club's data belongs to your club. We store it and look after it.",
        "s": [
            ("casa", "Each club in its own space", "Its own web app, its own address and its own data, kept apart from any other club."),
            ("europa", "Servers in the European Union", "The web app and the match backups are in Germany. We handle data under the GDPR."),
            ("candado", "Personal login", "Each person logs in with their own email and password. On a new device, we also send them a code by email."),
            ("salud", "Health data, only for the right people", "Medical data is only seen by the people the club chooses. Opening the details of an injury asks for the password again."),
        ],
        "s_web": "This website uses no cookies or analytics and has no forms: if you write to us, it is by email or WhatsApp.",
        "pq_h": "Plans",
        "pq_p": "Two plans. The price depends on the club and what it needs: ask us, no strings attached.",
        "pq": [
            ("Basic", "For match day", ["Match timer on the iPad", "Match report as a PDF", "Stats for every match on the web", "Season totals, player by player", "Backup of every match on the server"]),
            ("Premium", "The whole week", ["Everything in Basic", "Training load, wellness and weight", "Injuries and health", "Opponent scouting, penalties and 10-metre kicks", "Calendar, planning and training drills"]),
        ],
        "pq_dest": "The most complete",
        "pq_nota": "Both are tailored to your club: crest, colours and competitions. The timer works in English, Spanish and Italian.",
        "pq_boton": "Ask for information",
        "k_h": "Let's talk",
        "k_p": "Tell us about your club and we will show you PULSO. No strings attached.",
        "k_demo_t": "Try the demo",
        "k_demo_p": "An invented club, with its players, matches and opponents, so you can see everything from the inside. Ask for the password and go in.",
        "k_demo_clave": "Ask for the password",
        "k_demo_asunto": "PULSO: demo password",
        "k_demo_cuerpo": "Hello Arkaitz,\n\nI would like to try the PULSO demo.\n\nClub:\nTeam / category:\nMy role:\n\nThank you.",
        "k_hab_t": "Write or call us",
        "k_hab_p": "We will get back to you as soon as possible.",
        "k_correo": "Email",
        "k_correo_asunto": "Information about PULSO",
        "k_correo_cuerpo": "Hello Arkaitz,\n\nI would like some information about PULSO.\n\nClub:\nTeam / category:\n\nThank you.",
        "k_wa": "WhatsApp",
        "k_wa_texto": "Hello Arkaitz, I would like some information about PULSO.",
        "k_tel": "Phone",
        "k_persona": "Arkaitz Sisniega · Strength and conditioning coach at Inter JP Financial",
        "pie": "Created by Arkaitz Sisniega · In use at Inter JP Financial",
        "pie2": "Demo screens, with invented data.",
        "pie_contacto": "Contact",
        "marcas": "The Inter JP Financial crest only shows the club where PULSO is used. PULSO is an independent project by Arkaitz Sisniega: neither the club nor its sponsor sells or commercially endorses it.",
        "l_aviso": "Legal notice", "l_priv": "Privacy", "f_aviso": "legal-notice.html", "f_priv": "privacy.html", "volver": "Back to the home page",
        "ampliar": "(opens full size)",
        "e_title": "Log in · PULSO",
        "e_et": "Club access",
        "e_h": "Coming soon: personal access for clubs",
        "e_p": "Very soon, each person at a club will be able to log in here with their own email and password and go straight to their club's web app.",
        "e_p2": "If your club already uses PULSO, for now keep using your club's address, as before.",
        "e_volver": "Back to the home page",
    },
}


def tam(ruta):
    with Image.open(RAIZ / ruta) as im:
        return im.size


def img(ruta, alt, pref, clase="", lazy=True, sizes=None):
    w, h = tam(ruta)
    extra = ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    return f'<img src="{pref}{ruta}" width="{w}" height="{h}" alt="{escape(alt)}"{extra}{f" class={chr(34)}{clase}{chr(34)}" if clase else ""}>'


def figura(ruta, titulo, texto, t, clase=""):
    return (f'<figure class="{clase}"><a href="{t["pref"]}{ruta}" target="_blank" rel="noopener" '
            f'aria-label="{escape(titulo)} {t["ampliar"]}">{img(ruta, titulo + ". " + texto, t["pref"])}</a>'
            f'<figcaption><strong>{escape(titulo)}</strong><span>{escape(texto)}</span></figcaption></figure>')


def jsonld(t):
    """Datos estructurados schema.org (Organization + SoftwareApplication) de la portada."""
    import json
    L = t["lang"]
    url = DOMINIO + ("/" if L == "es" else "/en/")
    org_id = DOMINIO + "/#organizacion"
    datos = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Organization",
                "@id": org_id,
                "name": "PULSO",
                "url": DOMINIO + "/",
                "logo": DOMINIO + "/apple-touch-icon.png",
                "email": CORREO,
                "telephone": TELEFONO,
                "description": DESC_LD[L],
                "contactPoint": {
                    "@type": "ContactPoint",
                    "contactType": "sales",
                    "email": CORREO,
                    "telephone": TELEFONO,
                    "availableLanguage": ["es", "en"],
                },
            },
            {
                "@type": "WebSite",
                "@id": DOMINIO + "/#web",
                "name": "PULSO",
                "url": url,
                "inLanguage": L,
                "publisher": {"@id": org_id},
            },
            {
                "@type": "SoftwareApplication",
                "name": "PULSO",
                "url": url,
                "image": DOMINIO + "/apple-touch-icon.png",
                "description": DESC_LD[L],
                "inLanguage": L,
                "applicationCategory": "SportsApplication",
                "operatingSystem": "iPadOS, Web",
                "publisher": {"@id": org_id},
            },
        ],
    }
    return json.dumps(datos, ensure_ascii=False, indent=1).replace("</", "<\\/")


def llms_txt():
    """/llms.txt: qué es PULSO y sus páginas, en los dos idiomas."""
    es, en = T["es"], T["en"]
    sec = lambda t, base: "\n".join(f"- [{n}]({base}#{a})" for a, n in t["nav"])
    return f"""# PULSO

> {DESC_LD["en"]}

{DESC_LD["es"]}

Contacto / Contact: {CORREO} · {TELEFONO}

## Español

- [Portada]({DOMINIO}/): {es["title"]}
{sec(es, DOMINIO + "/")}

## English

- [Home]({DOMINIO}/en/): {en["title"]}
{sec(en, DOMINIO + "/en/")}
"""


def selector_idioma(L, href_es, href_en):
    return ('<div class="idioma" role="group" aria-label="Idioma / Language">'
            + (f'<span aria-current="true" lang="es">ES</span><a href="{href_en}" lang="en" hreflang="en">EN</a>' if L == "es"
               else f'<a href="{href_es}" lang="es" hreflang="es">ES</a><span aria-current="true" lang="en">EN</span>')
            + '</div>')


def cabecera(t, inicio, entrar, idioma, nav=""):
    """Cabecera fija: logo, (menú en ordenador), ES/EN y los botones «Ver demo» y «Entrar», siempre visibles."""
    return f"""<header class="cabecera">
  <div class="envoltura">
    <a class="marca" href="{inicio}" aria-label="PULSO">{LOGO}<span>PULSO</span></a>
    {f'<nav class="nav" aria-label="{t["menu"]}">{nav}</nav>' if nav else '<span class="hueco"></span>'}
    <div class="acciones-cab">
      {idioma}
      <a class="boton boton-cab boton-cab-1" href="{DEMO_URL}" rel="noopener">{t["ver_demo"]}</a>
      <a class="boton boton-cab boton-cab-2" href="{entrar}">{icono("entrar")}<span>{t["entrar"]}</span></a>
    </div>
  </div>
</header>"""


def cabeza_html(t, titulo, desc, url, p, extra=""):
    return f"""<!doctype html>
<html lang="{t["lang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(titulo)}</title>
<meta name="description" content="{escape(desc)}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#0b2545">
<link rel="icon" href="{p}favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{p}apple-touch-icon.png">
<link rel="stylesheet" href="{p}styles.css">
{extra}</head>"""


def pie_html(t, idioma):
    return f"""<footer class="pie">
  <div class="envoltura">
    <span><strong>{t["pie"]}</strong></span>
    <span>{t["pie2"]}</span>
    <span class="contacto-pie">{t["pie_contacto"]}: <a href="mailto:{CORREO}">{CORREO}</a> · <a href="tel:{TELEFONO_TEL}">{TELEFONO}</a></span>
    {idioma}
    <p class="marcas">{escape(t["marcas"])}</p>
  </div>
</footer>"""


def pagina(t):
    L, p = t["lang"], t["pref"]
    es_actual = L == "es"
    nav = "".join(f'<a href="#{a}">{escape(n)}</a>' for a, n in t["nav"])
    idioma = selector_idioma(L, "../index.html", "en/index.html")
    m_demo = mailto(t["k_demo_asunto"], t["k_demo_cuerpo"])
    m_info = mailto(t["k_correo_asunto"], t["k_correo_cuerpo"])
    wa = f"https://wa.me/{WA_NUM}?text={quote(t['k_wa_texto'])}"
    url = DOMINIO + ("/" if es_actual else "/en/")
    lista = lambda xs: "".join(f"<li>{escape(x)}</li>" for x in xs)

    bloques = []
    for i, (clave, ico, paq, tit, txt, items, ruta, marco) in enumerate(t["qh"]):
        ruta = ruta.format(L=L)
        foto = img(ruta, tit, p)
        if marco == "ipad":
            visual = f'<div class="marco-ipad">{foto}</div>'
        else:
            visual = f'<div class="marco-web"><div class="barra"><i></i><i></i><i></i></div>{foto}</div>'
        chip = (f'<span class="chip chip-basico">{t["en_los_dos"]}</span>' if paq == "basico"
                else f'<span class="chip chip-premium">{t["solo_premium"]}</span>')
        bloques.append(f"""<article class="funcion{' invertida' if i % 2 else ''}" id="{clave}">
      <div class="funcion-texto">
        <div class="funcion-cab"><div class="icono">{icono(ico)}</div>{chip}</div>
        <h3>{escape(tit)}</h3>
        <p>{escape(txt)}</p>
        <ul class="lista">{lista(items)}</ul>
      </div>
      <div class="funcion-visual">{visual}</div>
    </article>""")
    funciones = "\n    ".join(bloques)

    pasos = "".join(f'<li><div class="icono">{icono(ic)}</div><h3>{escape(a)}</h3><p>{escape(b)}</p></li>' for ic, a, b in t["f"])
    seguridad = "".join(f'<div class="tarjeta"><div class="icono">{icono(ic)}</div><h3>{escape(a)}</h3><p>{escape(b)}</p></div>' for ic, a, b in t["s"])
    paquetes = "".join(
        f"""<div class="paquete{' destacado' if j == 1 else ''}">
        {f'<span class="paquete-dest">{t["pq_dest"]}</span>' if j == 1 else ''}
        <h3>{escape(n)}</h3><p class="paquete-sub">{escape(s)}</p>
        <ul class="lista">{lista(xs)}</ul>
      </div>""" for j, (n, s, xs) in enumerate(t["pq"]))

    extra = f"""<link rel="alternate" hreflang="es" href="{DOMINIO}/">
<link rel="alternate" hreflang="en" href="{DOMINIO}/en/">
<link rel="alternate" hreflang="x-default" href="{DOMINIO}/">
<meta property="og:type" content="website">
<meta property="og:title" content="{escape(t["title"])}">
<meta property="og:description" content="{escape(t["desc"])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{DOMINIO}/img/{L}/crono_03_directo.webp">
<script type="application/ld+json">
{jsonld(t)}
</script>
"""
    botones_portada = f"""<div class="botones">
        <a class="boton boton-1" href="{DEMO_URL}" rel="noopener">{icono("ojo")}{t["ver_demo"]}</a>
        <a class="boton boton-2" href="entrar/index.html">{icono("entrar")}{t["entrar"]}</a>
      </div>"""

    return f"""{cabeza_html(t, t["title"], t["desc"], url, p, extra)}
<body>
<a class="salto" href="#contenido">{t["saltar"]}</a>
{cabecera(t, "#inicio", "entrar/index.html", idioma, nav)}

<main id="contenido">
<section class="portada" id="inicio">
  <div class="envoltura">
    <div class="portada-texto">
      <span class="etiqueta">{t["etiqueta"]}</span>
      <h1>{t["h1"]}</h1>
      <p class="entradilla">{escape(t["entradilla"])}</p>
      {botones_portada}
      <p class="demo-nota">{t["demo_nota"].format(m=escape(m_demo))}</p>
      <div class="aval">
        <div class="aval-logos">{img("img/inter.webp", t["alt_inter"], p, "inter")}</div>
        <p><strong>{t["aval_t"]}</strong>{t["aval_p"]}</p>
      </div>
    </div>
    <div class="escena">
      <div class="marco-ipad">{img(f"img/{L}/crono_03_directo.webp", t["alt_hero_ipad"], p, lazy=False)}</div>
      <div class="marco-web"><div class="barra"><i></i><i></i><i></i></div>{img(f"img/{L}/web_01_semaforo.webp", t["alt_hero_web"], p, lazy=False)}</div>
    </div>
  </div>
</section>

<section class="seccion" id="que-hace">
  <div class="envoltura">
    <div class="cabeza"><h2>{t["qh_h"]}</h2><p>{escape(t["qh_p"])}</p></div>
    {funciones}
    <p class="nota">{t["qh_nota"]}</p>
  </div>
</section>

<section class="seccion alterna" id="como-funciona">
  <div class="envoltura">
    <div class="cabeza"><h2>{t["f_h"]}</h2><p>{escape(t["f_p"])}</p></div>
    <ol class="pasos">{pasos}</ol>
    <p class="nota">{escape(t["f_alta"])}</p>
  </div>
</section>

<section class="seccion" id="seguridad">
  <div class="envoltura">
    <div class="cabeza"><h2>{t["s_h"]}</h2><p>{escape(t["s_p"])}</p></div>
    <div class="rejilla cuatro">{seguridad}</div>
    <p class="nota">{escape(t["s_web"])}</p>
  </div>
</section>

<section class="seccion alterna" id="paquetes">
  <div class="envoltura">
    <div class="cabeza"><h2>{t["pq_h"]}</h2><p>{escape(t["pq_p"])}</p></div>
    <div class="paquetes">{paquetes}</div>
    <p class="nota">{escape(t["pq_nota"])}</p>
    <div class="botones"><a class="boton boton-1" href="{escape(m_info)}">{icono("correo")}{t["pq_boton"]}</a></div>
  </div>
</section>

<section class="seccion contacto" id="contacto">
  <div class="envoltura">
    <div class="cabeza"><h2>{t["k_h"]}</h2><p>{escape(t["k_p"])}</p></div>
    <div class="rejilla dos">
      <div class="caja">
        <h3>{t["k_demo_t"]}</h3>
        <p>{escape(t["k_demo_p"])}</p>
        <div class="botones">
          <a class="boton boton-claro" href="{DEMO_URL}" rel="noopener">{icono("ojo")}{t["ver_demo"]}</a>
          <a class="boton boton-borde" href="{escape(m_demo)}">{icono("correo")}{t["k_demo_clave"]}</a>
        </div>
      </div>
      <div class="caja">
        <h3>{t["k_hab_t"]}</h3>
        <p>{escape(t["k_hab_p"])}</p>
        <div class="botones">
          <a class="boton boton-claro" href="{escape(m_info)}">{icono("correo")}{t["k_correo"]}</a>
          <a class="boton boton-wa" href="{escape(wa)}" rel="noopener">{icono("wa")}{t["k_wa"]}</a>
        </div>
        <p class="persona">{escape(t["k_persona"])}<br>
          <a href="mailto:{CORREO}">{CORREO}</a> · {t["k_tel"]}: <a href="tel:{TELEFONO_TEL}">{TELEFONO}</a></p>
      </div>
    </div>
  </div>
</section>
</main>

{pie_html(t, idioma)}
</body>
</html>
"""


def pagina_entrar(t):
    """/entrar provisional («Próximamente»). La fase 2 la sustituye por la puerta de verdad."""
    L = t["lang"]
    p = "../" if L == "es" else "../../"
    idioma = selector_idioma(L, "../../entrar/index.html", "../en/entrar/index.html")
    url = DOMINIO + ("/entrar/" if L == "es" else "/en/entrar/")
    m_info = mailto(t["k_correo_asunto"], t["k_correo_cuerpo"])
    return f"""{cabeza_html(t, t["e_title"], t["e_h"], url, p, '<meta name="robots" content="noindex">' + chr(10))}
<body>
{cabecera(t, "../index.html", "index.html", idioma)}
<main id="contenido" class="entrar">
  <div class="envoltura">
    <div class="entrar-caja">
      <div class="icono">{icono("candado")}</div>
      <span class="etiqueta">{t["e_et"]}</span>
      <h1>{escape(t["e_h"])}</h1>
      <p>{escape(t["e_p"])}</p>
      <p>{escape(t["e_p2"])}</p>
      <div class="botones">
        <a class="boton boton-1" href="../index.html">{icono("casa")}{t["e_volver"]}</a>
        <a class="boton boton-2" href="{DEMO_URL}" rel="noopener">{icono("ojo")}{t["ver_demo"]}</a>
      </div>
      <p class="nota">{t["pie_contacto"]}: <a href="{escape(m_info)}">{CORREO}</a> · <a href="tel:{TELEFONO_TEL}">{TELEFONO}</a></p>
    </div>
  </div>
</main>
{pie_html(t, idioma)}
</body>
</html>
"""


PROV_ES = "Zoho Mail (Zoho Corporation, servidores en la UE)"
PROV_EN = "Zoho Mail (Zoho Corporation, EU servers)"
PEND = '<mark class="pendiente">[PENDIENTE: {}]</mark>'

LEGAL = {
    "es": {
        "aviso": ("Aviso legal", "aviso-legal.html", "en/legal-notice.html", [
            ("Titular de esta web", f"""<ul>
<li><strong>Titular:</strong> {PEND.format("razón social de la SL")}</li>
<li><strong>CIF:</strong> {PEND.format("CIF de la SL")}</li>
<li><strong>Domicilio social:</strong> {PEND.format("domicilio")}</li>
<li><strong>Datos registrales:</strong> {PEND.format("Registro Mercantil de …, tomo, folio, hoja e inscripción")}</li>
<li><strong>Correo:</strong> <a href="mailto:{CORREO}">{CORREO}</a></li>
<li><strong>Dominio:</strong> pulso-futsal.com</li>
</ul><p>Estos datos se dan en cumplimiento de la Ley 34/2002, de servicios de la sociedad de la información y de comercio electrónico (LSSI).</p>"""),
            ("Qué es esta web", "<p>Es una web informativa sobre PULSO, un crono de partido y una plataforma web de rendimiento para equipos de fútbol sala. No se vende nada en ella ni se recoge ningún dato a través de formularios: el contacto se hace por correo, WhatsApp o teléfono.</p>"),
            ("Marcas y escudos", "<p>Los escudos y nombres de Inter JP Financial y de JP Financial pertenecen a sus titulares y aparecen solo para indicar el club en el que se usa PULSO. PULSO es un proyecto independiente de Arkaitz Sisniega Gómez: ni el club ni su patrocinador lo comercializan ni lo respaldan comercialmente.</p>"),
            ("Contenidos", "<p>Los textos, el diseño y las capturas de esta web son de su titular. Todas las capturas son de una demostración con jugadores, partidos y rivales inventados. No se permite copiarlos para un uso comercial sin permiso.</p>"),
            ("Responsabilidad", "<p>La información de esta web es orientativa y describe el producto; las condiciones concretas de cada club se acuerdan por separado. Los enlaces a servicios externos (WhatsApp, el correo electrónico) llevan a servicios de terceros, con sus propias condiciones.</p>"),
            ("Privacidad y cookies", '<p>Cómo se tratan los datos de quien nos escribe está en la <a href="privacidad.html">política de privacidad</a>. Esta web no usa cookies.</p>'),
        ]),
        "priv": ("Política de privacidad", "privacidad.html", "en/privacy.html", [
            ("Responsable", f"""<ul>
<li><strong>Responsable del tratamiento:</strong> {PEND.format("razón social de la SL")}</li>
<li><strong>CIF:</strong> {PEND.format("CIF de la SL")}</li>
<li><strong>Domicilio social:</strong> {PEND.format("domicilio")}</li>
<li><strong>Datos registrales:</strong> {PEND.format("Registro Mercantil de …, tomo, folio, hoja e inscripción")}</li>
<li><strong>Contacto:</strong> <a href="mailto:{CORREO}">{CORREO}</a></li>
</ul>"""),
            ("Qué datos recibimos", "<p>Esta web no tiene formularios ni recoge datos por sí misma. Solo recibimos los datos que tú nos mandas al escribirnos por correo o por WhatsApp, o al llamarnos: normalmente tu nombre, tu correo o teléfono, tu club y tu cargo, y lo que nos cuentes en el mensaje.</p>"),
            ("Para qué los usamos", "<p>Para contestar a tu consulta o a tu solicitud de acceso a la demo y, si te interesa, preparar una propuesta para tu club. No los usamos para nada más, no te mandamos publicidad sin pedírtelo y no tomamos decisiones automatizadas con ellos.</p>"),
            ("Base legal", "<p>Tu consentimiento al escribirnos (artículo 6.1.a del Reglamento General de Protección de Datos, RGPD) y, si nos pides una propuesta o la demo, la aplicación de medidas precontractuales a petición tuya (artículo 6.1.b del RGPD).</p>"),
            ("Cuánto tiempo los guardamos", f"<p>El tiempo necesario para atender tu solicitud. Si después no hay relación con tu club, los borramos como máximo 12 meses después del último contacto. Si se firma un acuerdo, se guardan mientras dure y durante los plazos que exija la ley.</p>"),
            ("A quién se los damos", f"<p>A nadie, salvo obligación legal. Los mensajes viajan y se guardan en los servicios que tú elijas para escribirnos: el correo ({PROV_ES}) o WhatsApp (de Meta). Estos proveedores pueden tratar datos fuera del Espacio Económico Europeo, con las garantías que recogen sus propias políticas.</p>"),
            ("Tus derechos", f"""<p>Puedes pedir en cualquier momento <strong>acceder</strong> a tus datos, <strong>rectificarlos</strong>, <strong>suprimirlos</strong>, <strong>oponerte</strong> a su tratamiento, <strong>limitarlo</strong> o llevártelos (<strong>portabilidad</strong>), y retirar tu consentimiento. Basta con escribir a <a href="mailto:{CORREO}">{CORREO}</a> diciendo qué derecho quieres ejercer. Si crees que no hemos tratado bien tus datos, puedes reclamar ante la Agencia Española de Protección de Datos (<a href="https://www.aepd.es" rel="noopener">www.aepd.es</a>).</p>"""),
            ("Cookies y analítica", "<p>Esta web <strong>no usa cookies</strong>, ni propias ni de terceros, y <strong>no tiene analítica</strong> ni herramientas de seguimiento. No carga fuentes, librerías ni contenidos de otros sitios.</p><p>La web está alojada en un servidor de Netcup GmbH en Alemania (Unión Europea). Como cualquier servidor, registra datos técnicos de la conexión, como la dirección IP, solo por motivos de seguridad y durante un tiempo limitado.</p>"),
        ]),
        "actualizado": "Última actualización: 16 de noviembre de 2026.",
    },
    "en": {
        "aviso": ("Legal notice", "en/legal-notice.html", "aviso-legal.html", [
            ("Owner of this website", f"""<ul>
<li><strong>Owner:</strong> {PEND.format("company name of the SL")}</li>
<li><strong>Tax ID (CIF):</strong> {PEND.format("company tax ID")}</li>
<li><strong>Registered office:</strong> {PEND.format("address")}</li>
<li><strong>Registry details:</strong> {PEND.format("Commercial Registry of …, volume, folio, sheet and entry")}</li>
<li><strong>Email:</strong> <a href="mailto:{CORREO}">{CORREO}</a></li>
<li><strong>Domain:</strong> pulso-futsal.com</li>
</ul><p>This information is given under Spanish Law 34/2002 on information society services and e-commerce (LSSI).</p>"""),
            ("What this website is", "<p>It is an information website about PULSO, a match timer and a performance web app for futsal teams. Nothing is sold on it and no data is collected through forms: contact is by email, WhatsApp or phone.</p>"),
            ("Trademarks and crests", "<p>The crests and names of Inter JP Financial and JP Financial belong to their owners and appear only to show the club where PULSO is used. PULSO is an independent project by Arkaitz Sisniega Gómez: neither the club nor its sponsor sells or commercially endorses it.</p>"),
            ("Content", "<p>The texts, design and screenshots on this website belong to its owner. All screenshots come from a demo with invented players, matches and opponents. They may not be copied for commercial use without permission.</p>"),
            ("Liability", "<p>The information on this website describes the product and is for guidance only; the terms for each club are agreed separately. Links to external services (WhatsApp, email) lead to third-party services with their own terms.</p>"),
            ("Privacy and cookies", '<p>How we handle the data of people who write to us is explained in the <a href="privacy.html">privacy policy</a>. This website does not use cookies.</p>'),
        ]),
        "priv": ("Privacy policy", "en/privacy.html", "privacidad.html", [
            ("Data controller", f"""<ul>
<li><strong>Controller:</strong> {PEND.format("company name of the SL")}</li>
<li><strong>Tax ID (CIF):</strong> {PEND.format("company tax ID")}</li>
<li><strong>Registered office:</strong> {PEND.format("address")}</li>
<li><strong>Registry details:</strong> {PEND.format("Commercial Registry of …, volume, folio, sheet and entry")}</li>
<li><strong>Contact:</strong> <a href="mailto:{CORREO}">{CORREO}</a></li>
</ul>"""),
            ("What data we receive", "<p>This website has no forms and collects no data by itself. We only receive the data you send us when you write to us by email or WhatsApp, or call us: usually your name, your email or phone number, your club and role, and whatever you tell us in your message.</p>"),
            ("What we use it for", "<p>To answer your question or your demo access request and, if you are interested, to prepare a proposal for your club. We do not use it for anything else, we do not send you advertising you have not asked for and we make no automated decisions with it.</p>"),
            ("Legal basis", "<p>Your consent when you write to us (Article 6.1.a of the General Data Protection Regulation, GDPR) and, if you ask us for a proposal or the demo, steps taken at your request before a contract (Article 6.1.b GDPR).</p>"),
            ("How long we keep it", f"<p>As long as needed to deal with your request. If no relationship with your club follows, we delete it at the latest 12 months after the last contact. If an agreement is signed, it is kept while the agreement lasts and for the periods required by law.</p>"),
            ("Who we share it with", f"<p>Nobody, unless the law requires it. Messages travel through and are stored in the services you choose to write to us: email ({PROV_EN}) or WhatsApp (by Meta). These providers may process data outside the European Economic Area, with the safeguards set out in their own policies.</p>"),
            ("Your rights", f"""<p>You may at any time ask to <strong>access</strong>, <strong>rectify</strong> or <strong>erase</strong> your data, <strong>object</strong> to or <strong>restrict</strong> its processing, or take it with you (<strong>portability</strong>), and withdraw your consent. Just write to <a href="mailto:{CORREO}">{CORREO}</a> saying which right you want to exercise. If you think we have not handled your data properly, you can complain to the Spanish Data Protection Agency (<a href="https://www.aepd.es" rel="noopener">www.aepd.es</a>) or the authority in your country.</p>"""),
            ("Cookies and analytics", "<p>This website <strong>does not use cookies</strong>, first-party or third-party, and has <strong>no analytics</strong> or tracking tools. It does not load fonts, libraries or content from other sites.</p><p>The website is hosted on a Netcup GmbH server in Germany (European Union). Like any server, it logs technical connection data, such as the IP address, for security purposes only and for a limited time.</p>"),
        ]),
        "actualizado": "Last updated: 16 November 2026.",
    },
}


def pagina_legal(t, clave):
    L = t["lang"]
    titulo, ruta, ruta_otro, bloques = LEGAL[L][clave]
    p = t["pref"]
    inicio = "./" if L == "es" else "./"
    otro = Path(ruta_otro).name
    otro_href = ("en/" + otro) if L == "es" else ("../" + otro)
    idioma = ('<div class="idioma" role="group" aria-label="Idioma / Language">'
              + (f'<span aria-current="true" lang="es">ES</span><a href="{otro_href}" lang="en" hreflang="en">EN</a>' if L == "es"
                 else f'<a href="{otro_href}" lang="es" hreflang="es">ES</a><span aria-current="true" lang="en">EN</span>')
              + '</div>')
    cuerpo = "".join(f"<h2>{escape(h)}</h2>{c}" for h, c in bloques)
    return f"""<!doctype html>
<html lang="{L}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(titulo)} · PULSO</title>
<meta name="robots" content="noindex">
<meta name="theme-color" content="#0b2545">
<link rel="icon" href="{p}favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{p}apple-touch-icon.png">
<link rel="stylesheet" href="{p}styles.css">
</head>
<body>
<header class="cabecera">
  <div class="envoltura">
    <a class="marca" href="index.html" aria-label="PULSO">{LOGO}<span>PULSO</span></a>
    <div class="acciones-cab" style="margin-left:auto">{idioma}</div>
  </div>
</header>
<main class="legal envoltura">
  <p><a href="index.html">← {t["volver"]}</a></p>
  <h1>{escape(titulo)}</h1>
  {cuerpo}
  <p class="nota">{LEGAL[L]["actualizado"]}</p>
</main>
<footer class="pie">
  <div class="envoltura">
    <span>{t["pie"]}</span>
    <span class="legales"><a href="{t["f_aviso"]}">{t["l_aviso"]}</a> · <a href="{t["f_priv"]}">{t["l_priv"]}</a></span>
  </div>
</footer>
</body>
</html>
"""


FAVICON = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#0b2545"/>'
           '<polyline points="8,34 22,34 26,28 30,40 35,16 40,48 44,34 56,34" fill="none" stroke="#e63946" '
           'stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>\n')


if __name__ == "__main__":
    (RAIZ / "index.html").write_text(pagina(T["es"]), encoding="utf-8")
    (RAIZ / "en").mkdir(exist_ok=True)
    (RAIZ / "en" / "index.html").write_text(pagina(T["en"]), encoding="utf-8")
    # /entrar: provisional hasta la fase 2 (la puerta de entrada de verdad).
    (RAIZ / "entrar").mkdir(exist_ok=True)
    (RAIZ / "entrar" / "index.html").write_text(pagina_entrar(T["es"]), encoding="utf-8")
    (RAIZ / "en" / "entrar").mkdir(exist_ok=True)
    (RAIZ / "en" / "entrar" / "index.html").write_text(pagina_entrar(T["en"]), encoding="utf-8")
    (RAIZ / "favicon.svg").write_text(FAVICON, encoding="utf-8")
    (RAIZ / "llms.txt").write_text(llms_txt(), encoding="utf-8")
    for L in ("es", "en"):
        # 16/11/2026: sin páginas legales, como arsis.run (decisión de Arkaitz).
        # Se reactivan cuando exista la SL: descomentar y rellenar LEGAL.
        # for clave in ("aviso", "priv"):
        #     (RAIZ / LEGAL[L][clave][1]).write_text(pagina_legal(T[L], clave), encoding="utf-8")
        pass
    print("OK: index.html, en/index.html, entrar/ y en/entrar/")
