#!/usr/bin/env python3
"""Builds Alejandra's bilingual site from settings.json, the copy below and the imported guides.
Run from the repo root: python3 project/build/build.py   Output goes to site/."""
import json, re, html, shutil, pathlib

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parent.parent
S = json.load(open(HERE / "settings.json", encoding="utf-8"))
OUT = REPO / S["out"]
B = S["base_url"].rstrip("/")
E = html.escape
WA = f"https://wa.me/{S['whatsapp']}"
NAME = {"en": S["name"], "es": S["name_es"]}

# ---------- shared words ----------
T = {
 "en": {"nav": [("/live/", "Live in Sarasota"), ("/invest/", "Invest from Anywhere"), ("/about/", "About"), ("/contact/", "Contact")],
        "other": "Español", "menu": "Menu", "skip": "Skip to content", "home": "Home", "wa": "WhatsApp", "msg": "Send a message",
        "read": "Read the guide", "by": "By", "updated": "Updated", "toc": "In this guide",
        "disc": "This site is for educational purposes only and is not legal, tax, financial or immigration advice. Alejandra Ortegon Aranda holds a Florida real estate sales associate license that is currently inactive (<a href='https://www.myfloridalicense.com/wl11.asp?mode=0&amp;SID='>check it on the DBPR license search</a>) and does not provide real estate brokerage services. Opinions are her own and not those of her employer. Consult a licensed professional about your situation.",
        "f_guides": "Guides", "f_contact": "Contact", "f_line": "Plain answers about living, owning and investing in Sarasota, in English and Spanish.",
        "privacy": "Privacy", "hint": "Esta página también está en español.", "hint_go": "Ver en español", "close": "Cerrar", "contact_label": "Contact Alejandra",
        "ctah": "Have a question about your situation?", "ctap": "Message me in English or Spanish. I'll answer what I can and tell you which licensed professional to ask for the rest.",
        "lang_name": "English"},
 "es": {"nav": [("/es/vivir/", "Vivir en Sarasota"), ("/es/invertir/", "Invertir desde cualquier lugar"), ("/es/sobre-mi/", "Sobre mí"), ("/es/contacto/", "Contacto")],
        "other": "English", "menu": "Menú", "skip": "Ir al contenido", "home": "Inicio", "wa": "WhatsApp", "msg": "Enviar un mensaje",
        "read": "Leer la guía", "by": "Por", "updated": "Actualizado", "toc": "En esta guía",
        "disc": "Este sitio es solo educativo y no es asesoría legal, tributaria, financiera ni migratoria. Alejandra Ortegón Aranda tiene una licencia de asociada de ventas de bienes raíces de Florida que actualmente está inactiva (<a href='https://www.myfloridalicense.com/wl11.asp?mode=0&amp;SID='>verifícala en la búsqueda de licencias del DBPR</a>) y no presta servicios de corretaje inmobiliario. Las opiniones son suyas y no de su empleador. Consulta a un profesional con licencia sobre tu situación.",
        "f_guides": "Guías", "f_contact": "Contacto", "f_line": "Respuestas claras para vivir, comprar e invertir en Sarasota, en español e inglés.",
        "privacy": "Privacidad", "hint": "This page is also in English.", "hint_go": "View in English", "close": "Close", "contact_label": "Contactar a Alejandra",
        "ctah": "¿Tienes una pregunta sobre tu caso?", "ctap": "Escríbeme en español o en inglés. Respondo lo que pueda y te digo a qué profesional con licencia preguntarle el resto.",
        "lang_name": "Español"},
}

# ---------- page pairs (en path, es path) ----------
PAIRS = [("/", "/es/"), ("/live/", "/es/vivir/"), ("/invest/", "/es/invertir/"), ("/about/", "/es/sobre-mi/"),
         ("/contact/", "/es/contacto/"), ("/contact/thanks/", "/es/contacto/gracias/"), ("/privacy/", "/es/privacidad/"),
         ("/live/renting-in-sarasota.html", "/es/vivir/rentar-en-sarasota.html"),
         ("/live/hurricane-prep-renters.html", "/es/vivir/huracanes-inquilinos.html"),
         ("/invest/foreign-buyers-florida.html", "/es/invertir/extranjeros-comprar-florida.html")]
PAIR = {}
for a, b in PAIRS:
    PAIR[a] = b; PAIR[b] = a

ICON_CHAT = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 11.5a8.4 8.4 0 0 1-12.3 7.5L3 21l2-5.4A8.4 8.4 0 1 1 21 11.5z"/></svg>'

SCENE = '''<svg viewBox="0 0 1600 900" preserveAspectRatio="xMidYMax slice" aria-hidden="true" focusable="false">
<defs><linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f6e7c8"/><stop offset="1" stop-color="#9fd0c6"/></linearGradient>
<linearGradient id="se" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2f8f86"/><stop offset="1" stop-color="#14514c"/></linearGradient>
<symbol id="palm" viewBox="0 0 200 400"><path d="M100 400 C96 300 92 200 112 110" fill="none" stroke="#1b1b1a" stroke-width="12" stroke-linecap="round"/><g fill="#1b1b1a"><path d="M112 110 C70 80 30 90 4 130 C40 104 76 104 112 118Z"/><path d="M112 110 C150 76 186 84 198 124 C170 100 140 102 112 118Z"/><path d="M112 110 C96 60 60 38 22 46 C62 58 90 80 108 116Z"/><path d="M112 110 C130 58 166 40 196 56 C160 62 134 84 116 116Z"/><path d="M112 110 C112 70 104 40 86 16 C114 36 124 70 118 112Z"/></g></symbol></defs>
<rect width="1600" height="900" fill="url(#sk)"/><circle cx="520" cy="470" r="120" fill="#e9772f"/>
<rect y="575" width="1600" height="325" fill="url(#se)"/>
<g fill="#f6e7c8" opacity=".5"><rect x="420" y="600" width="200" height="6" rx="3"/><rect x="450" y="630" width="140" height="6" rx="3"/><rect x="470" y="662" width="100" height="5" rx="3"/></g>
<rect x="860" y="430" width="520" height="150" fill="#ffffff"/><rect x="800" y="408" width="660" height="24" fill="#1b1b1a"/><rect x="900" y="450" width="300" height="110" fill="#9fd0c6"/>
<g fill="#1b1b1a"><rect x="960" y="450" width="6" height="110"/><rect x="1030" y="450" width="6" height="110"/><rect x="1100" y="450" width="6" height="110"/><rect x="1230" y="450" width="80" height="130"/><rect x="830" y="432" width="8" height="148"/><rect x="1430" y="432" width="8" height="148"/></g>
<rect x="780" y="578" width="720" height="14" fill="#1b1b1a"/>
<use href="#palm" x="1300" y="160" width="220" height="440"/><use href="#palm" x="680" y="250" width="160" height="340"/><use href="#palm" x="1440" y="230" width="170" height="360"/></svg>'''


def lang_of(path):
    return "es" if path.startswith("/es/") else "en"


def person():
    return {"@type": "Person", "@id": B + "/#person", "name": S["name"], "alternateName": [S["name_es"], "Alejandra Aranda"],
            "jobTitle": S["job_en"], "email": "mailto:" + S["email"], "url": B + "/about/", "image": B + "/assets/alejandra-520.jpg",
            "knowsLanguage": ["en", "es"],
            "address": {"@type": "PostalAddress", "addressLocality": S["city"], "addressRegion": S["region"], "addressCountry": S["country"]},
            "alumniOf": {"@type": "CollegeOrUniversity", "name": S["school"], "alternateName": S["school_short"]},
            "sameAs": [S["linkedin"], S["youtube"], S["instagram"]]}


def crumbs_ld(items):
    return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": B + u} for i, (u, n) in enumerate(items)]}


def crumbs_html(items, lang):
    lis = "".join(f'<li><a href="{u}">{E(n)}</a></li>' if i < len(items) - 1 else f'<li aria-current="page">{E(n)}</li>' for i, (u, n) in enumerate(items))
    return f'<nav class="crumbs" aria-label="{"Breadcrumb" if lang == "en" else "Ruta"}"><ol>{lis}</ol></nav>'


def layout(path, title, desc, main, extra_ld=None, crumbs=None, og_type="website"):
    lang = lang_of(path); t = T[lang]; other = PAIR.get(path)
    url = B + path
    en_path = path if lang == "en" else other
    es_path = path if lang == "es" else other
    alts = ""
    if other:
        alts = f'<link rel="alternate" hreflang="en" href="{B + en_path}"><link rel="alternate" hreflang="es" href="{B + es_path}"><link rel="alternate" hreflang="x-default" href="{B + en_path}">'
    graph = [person(), {"@type": "WebSite", "@id": B + "/#site", "name": S["name"], "url": B + "/", "inLanguage": ["en", "es"], "publisher": {"@id": B + "/#person"}}]
    page = {"@type": "WebPage", "@id": url + "#page", "url": url, "name": title, "description": desc, "inLanguage": lang,
            "isPartOf": {"@id": B + "/#site"}, "about": {"@id": B + "/#person"}, "dateModified": S["updated"]}
    graph.append(page)
    if crumbs: graph.append(crumbs_ld(crumbs))
    if extra_ld: graph.extend(extra_ld)
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace("</", "<\\/")
    nav = "".join(f'<a href="{u}"{" aria-current=page" if path.startswith(u) and u not in ("/", "/es/") else ""}>{E(n)}</a>' for u, n in t["nav"])
    home = "/" if lang == "en" else "/es/"
    other_link = other or ("/es/" if lang == "en" else "/")
    other_lang = "es" if lang == "en" else "en"
    gl = "".join(f'<li><a href="{u}">{E(n)}</a></li>' for u, n in t["nav"][:3])
    og_img = B + f"/assets/og-{lang}.png"
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{url}">
{alts}
<meta property="og:type" content="{og_type}"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{og_img}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:locale" content="{"en_US" if lang == "en" else "es_US"}"><meta property="og:site_name" content="{E(S["name"])}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#f7f5ef">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="/assets/fonts/instrument-serif-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/instrument-sans-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/site.css">
<script type="application/ld+json">{ld}</script>
</head>
<body>
<a class="skip" href="#main">{t["skip"]}</a>
<aside class="langhint" id="langhint" aria-label="{t["hint_go"]}" lang="{other_lang}" hidden><div class="wrap"><span lang="{other_lang}">{t["hint"]}</span><a href="{other_link}" hreflang="{other_lang}" lang="{other_lang}">{t["hint_go"]}</a><button type="button" id="langclose" lang="{other_lang}">{t["close"]}</button></div></aside>
<header class="hdr"><div class="wrap hdr-in">
<a class="brand" href="{home}"><span class="mono" aria-hidden="true">{S["short"]}</span><span class="bn"><span>Alejandra</span><span>{"Ortegon Aranda" if lang == "en" else "Ortegón Aranda"}</span></span></a>
<nav class="nav-wide" aria-label="Main">{nav}</nav>
<a class="lang" href="{other_link}" hreflang="{other_lang}" lang="{other_lang}">{t["other"]}</a>
<details class="menu"><summary>{t["menu"]}</summary><nav aria-label="Main">{nav}</nav></details>
</div></header>
<main id="main">
{crumbs_html(crumbs, lang) if crumbs and False else ""}{main}
</main>
<footer class="ftr"><div class="wrap">
<div class="ftr-grid">
<div><p class="brandline">{E(NAME[lang])}</p><p>{t["f_line"]}</p></div>
<div><h2>{t["f_guides"]}</h2><ul>{gl}</ul></div>
<div><h2>{t["f_contact"]}</h2><ul><li><a href="{WA}">{t["wa"]}</a></li><li><a href="mailto:{S["email"]}">{S["email"]}</a></li><li><a href="{t["nav"][3][0]}">{t["msg"]}</a></li><li><a href="{"/privacy/" if lang == "en" else "/es/privacidad/"}">{t["privacy"]}</a></li></ul></div>
</div>
<p class="disc">{t["disc"]}</p>
<p class="disc" style="border:0;padding:0;margin-top:8px">© {S["year"]} {E(NAME[lang])}</p>
</div></footer>
<nav class="actbar" aria-label="{t["contact_label"]}"><a class="btn" href="{WA}">{ICON_CHAT}{t["wa"]}</a><a class="btn ghost" href="{t["nav"][3][0]}">{t["msg"]}</a></nav>
<script>
(function(){{try{{var k="aoa-lang",h=document.getElementById("langhint"),s=localStorage.getItem(k),n=(navigator.language||"").slice(0,2);
if(!s&&n&&n!=="{lang}"&&(n==="es"||n==="en")&&{"true" if other else "false"}){{h.hidden=false}}
document.getElementById("langclose").onclick=function(){{h.hidden=true;localStorage.setItem(k,"{lang}")}};
document.querySelectorAll("a[hreflang]").forEach(function(a){{a.addEventListener("click",function(){{localStorage.setItem(k,a.getAttribute("hreflang"))}})}});}}catch(e){{}}}})();
</script>
</body>
</html>
'''


def twin(path):
    """the paired page's main heading, shown under ours (the signature move)."""
    return TWIN.get(PAIR.get(path, ""), "")


TWIN = {}


def head_block(path, h1, lead, crumbs, kick=None):
    lang = lang_of(path)
    tw = twin(path)
    other = "es" if lang == "en" else "en"
    return f'''<section class="phead"><div class="wrap">
{crumbs_html(crumbs, lang)}
{f'<p class="kick">{E(kick)}</p>' if kick else ''}<h1>{E(h1)}{f'<span class="twin" lang="{other}">{E(tw)}</span>' if tw else ''}</h1>
{f'<p class="lead" style="margin-top:22px">{lead}</p>' if lead else ''}
</div></section>'''


def cta_box(lang):
    t = T[lang]
    return f'<aside class="cta-box"><h2>{t["ctah"]}</h2><p>{t["ctap"]}</p><div class="row"><a class="btn" href="{WA}">{ICON_CHAT}{t["wa"]}</a><a class="btn ghost" href="{t["nav"][3][0]}">{t["msg"]}</a></div></aside>'


# ---------- forms ----------
def signup_form(lang, path):
    en = lang == "en"
    thanks = B + ("/contact/thanks/" if en else "/es/contacto/gracias/")
    pid = "su"
    opts = (["Moving to or renting in Sarasota", "Buying a home", "Investing from another state or country", "Owning or managing a rental"] if en else
            ["Mudarme o rentar en Sarasota", "Comprar casa", "Invertir desde otro estado o país", "Tener o administrar una propiedad en renta"])
    return f'''<form class="form" action="{S["form_endpoint"]}" method="POST">
<input type="hidden" name="_subject" value="{"New guide signup" if en else "Nueva suscripción a guías"} ({T[lang]["lang_name"]})">
<input type="hidden" name="_next" value="{thanks}"><input type="hidden" name="_template" value="table">
<input type="hidden" name="form" value="guide signup"><input type="hidden" name="site_language" value="{lang}">
<p class="hp"><label>Leave empty <input type="text" name="_honey" tabindex="-1" autocomplete="off"></label></p>
<div class="f2"><div class="field"><label for="{pid}-name">{"Your name" if en else "Tu nombre"}</label><input id="{pid}-name" type="text" name="name" autocomplete="name" required></div>
<div class="field"><label for="{pid}-email">Email</label><input id="{pid}-email" type="email" name="email" autocomplete="email" required></div></div>
<div class="f2 sel"><div class="field"><label for="{pid}-need">{"I'm interested in" if en else "Me interesa"}</label><select id="{pid}-need" name="interest">{''.join(f'<option{" selected" if (k == 2 and ("invest" in path or "invertir" in path)) else ""}>{E(o)}</option>' for k, o in enumerate(opts))}</select></div>
<div class="field"><label for="{pid}-lang">{"Language for emails" if en else "Idioma de los correos"}</label><select id="{pid}-lang" name="language">{'<option>English</option><option>Español</option>' if en else '<option>Español</option><option>English</option>'}</select></div></div>
<label class="consent"><input type="checkbox" name="consent" value="yes" required><span>{"Yes, email me new guides. I can stop any time by replying to an email." if en else "Sí, envíame las guías nuevas por correo. Puedo dejar de recibirlas cuando quiera respondiendo un correo."} <a href="{"/privacy/" if en else "/es/privacidad/"}">{"How my information is used" if en else "Cómo se usa mi información"}</a></span></label>
<button class="btn" type="submit">{"Send me new guides" if en else "Quiero recibir las guías"}</button>
</form>'''


def contact_form(lang):
    en = lang == "en"
    thanks = B + ("/contact/thanks/" if en else "/es/contacto/gracias/")
    who = (["Moving to or renting in Sarasota", "Buying a home", "Investing from another state or country", "Landlord or owner", "Something else"] if en else
           ["Me mudo o rento en Sarasota", "Quiero comprar casa", "Quiero invertir desde otro estado o país", "Soy propietario o arrendador", "Otra cosa"])
    when = (["Not sure yet", "In the next 3 months", "In 3 to 12 months", "In more than a year", "Just researching"] if en else
            ["Todavía no sé", "En los próximos 3 meses", "En 3 a 12 meses", "En más de un año", "Solo estoy investigando"])
    langs = ["English", "Español"]
    if not en: langs = ["Español", "English"]
    return f'''<form class="form" action="{S["form_endpoint"]}" method="POST">
<input type="hidden" name="_subject" value="{"New message from the website" if en else "Nuevo mensaje desde el sitio web"} ({T[lang]["lang_name"]})">
<input type="hidden" name="_next" value="{thanks}"><input type="hidden" name="_template" value="table">
<input type="hidden" name="form" value="contact"><input type="hidden" name="site_language" value="{lang}">
<p class="hp"><label>Leave empty <input type="text" name="_honey" tabindex="-1" autocomplete="off"></label></p>
<div class="f2"><div class="field"><label for="c-name">{"Your name" if en else "Tu nombre"}</label><input id="c-name" type="text" name="name" autocomplete="name" required></div>
<div class="field"><label for="c-email">Email</label><input id="c-email" type="email" name="email" autocomplete="email" required></div></div>
<div class="f2"><div class="field"><label for="c-wa">WhatsApp <span class="hint">{"(optional, with country code)" if en else "(opcional, con código de país)"}</span></label><input id="c-wa" type="tel" name="whatsapp" autocomplete="tel"></div>
<div class="field"><label for="c-country">{"Where do you live now?" if en else "¿Dónde vives ahora?"}</label><input id="c-country" type="text" name="country" autocomplete="country-name"></div></div>
<div class="f2 sel"><div class="field"><label for="c-who">{"What fits you best?" if en else "¿Qué te describe mejor?"}</label><select id="c-who" name="situation">{''.join(f'<option>{E(o)}</option>' for o in who)}</select></div>
<div class="field"><label for="c-when">{"Any timing in mind? (optional)" if en else "¿Tienes una fecha en mente? (opcional)"}</label><select id="c-when" name="timeline">{''.join(f'<option>{E(o)}</option>' for o in when)}</select></div></div>
<div class="field"><label for="c-lang">{"Preferred language" if en else "Idioma preferido"}</label><select id="c-lang" name="language">{''.join(f'<option>{o}</option>' for o in langs)}</select></div>
<div class="field"><label for="c-msg">{"Your question" if en else "Tu pregunta"}</label><textarea id="c-msg" name="message" required></textarea></div>
<label class="consent"><input type="checkbox" name="guides_by_email" value="yes"><span>{"Also email me new guides (optional)." if en else "También quiero recibir las guías nuevas por correo (opcional)."}</span></label>
<p class="small">{"By sending this form you agree that your message is delivered to my email so I can answer you." if en else "Al enviar este formulario aceptas que tu mensaje llegue a mi correo para poder responderte."} <a href="{"/privacy/" if en else "/es/privacidad/"}">{"Privacy" if en else "Privacidad"}</a></p>
<button class="btn" type="submit">{"Send my question" if en else "Enviar mi pregunta"}</button>
</form>'''


# ---------- guides ----------
GUIDES = [("en", "/live/renting-in-sarasota.html", "live/renting-in-sarasota.html", "Renting"),
          ("en", "/live/hurricane-prep-renters.html", "live/hurricane-prep-renters.html", "Hurricanes"),
          ("en", "/invest/foreign-buyers-florida.html", "invest/foreign-buyers-florida.html", "Foreign buyers"),
          ("es", "/es/vivir/rentar-en-sarasota.html", "es/vivir/rentar-en-sarasota.html", "Rentar"),
          ("es", "/es/vivir/huracanes-inquilinos.html", "es/vivir/huracanes-inquilinos.html", "Huracanes"),
          ("es", "/es/invertir/extranjeros-comprar-florida.html", "es/invertir/extranjeros-comprar-florida.html", "Extranjeros")]
G = {}
for lang, path, src, tag in GUIDES:
    s = open(HERE / "content/guides" / src, encoding="utf-8").read()
    title = html.unescape(re.search(r"<title>(.*?)</title>", s, re.S).group(1)).strip()
    desc = html.unescape(re.search(r'<meta name="description" content="([^"]*)"', s).group(1))
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", s, re.S).group(1).strip()
    meta = re.sub(r"<[^>]+>", "", re.search(r'<p class="meta">(.*?)</p>', s, re.S).group(1))
    a = s.index('<div class="wrap narrow">') + len('<div class="wrap narrow">')
    z = s.rindex("</div>", 0, s.index("</article>"))
    body = s[a:z]
    body = re.sub(r'<p class="crumbs">.*?</p>', "", body, flags=re.S)
    body = re.sub(r"<h1[^>]*>.*?</h1>", "", body, flags=re.S)
    body = re.sub(r'<p class="meta">.*?</p>', "", body, flags=re.S)
    toc = re.search(r'<div class="toc">(.*?)</div>', body, re.S)
    body = body.replace(toc.group(0), "") if toc else body
    toc_inner = re.sub(r"<strong>.*?</strong>", "", toc.group(1), flags=re.S) if toc else ""
    if not toc_inner.strip():  # build the list from the section headings
        items = []
        def _id(m):
            n = len(items) + 1; txt = re.sub(r"<[^>]+>", "", m.group(1)); items.append((f"s{n}", re.sub(r"^\d+\.\s*", "", txt)))
            return f'<h2 id="s{n}">{m.group(1)}</h2>'
        body = re.sub(r"<h2>(.*?)</h2>", _id, body)
        toc_inner = "<ol>" + "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in items) + "</ol>"
    body = re.sub(r"(<table.*?</table>)", r'<div class="tbl">\1</div>', body, flags=re.S)
    parts = [p.strip() for p in meta.split("·")]
    read = parts[-1] if len(parts) > 2 else ""
    upd = parts[1] if len(parts) > 2 else ""
    summ = desc
    G[path] = dict(lang=lang, title=title, desc=desc, h1=html.unescape(h1), body=body.strip(), toc=toc_inner.strip(), read=read, upd=upd, tag=tag, summ=summ)
    TWIN[path] = html.unescape(h1)

# card summaries in her own words (from her hub pages)
SUMM = {
 "/live/renting-in-sarasota.html": "Flood zones, what rent includes, security deposits under Florida law, and the questions to ask a landlord.",
 "/live/hurricane-prep-renters.html": "Renter's insurance vs. flood coverage, your evacuation zone, and what to ask your landlord before June.",
 "/invest/foreign-buyers-florida.html": "Florida's 2023 foreign-buyer law, FIRPTA, ITINs, financing and why buying doesn't give residency.",
 "/es/vivir/rentar-en-sarasota.html": "Zonas de inundación, qué incluye la renta, el depósito según la ley de Florida y las preguntas que debes hacerle al dueño.",
 "/es/vivir/huracanes-inquilinos.html": "Seguro de inquilino vs. seguro de inundación, tu zona de evacuación y qué preguntarle al dueño antes de junio.",
 "/es/invertir/extranjeros-comprar-florida.html": "La ley de Florida de 2023 sobre compradores extranjeros, FIRPTA, el ITIN, el financiamiento y por qué comprar no da residencia.",
}


def tiles(paths, lang, soon=()):
    out = []
    for p in paths:
        g = G[p]
        out.append(f'<li class="tile"><span class="tag">{E(g["tag"])}</span><h3><a href="{p}">{E(g["h1"])}</a></h3><p>{E(SUMM[p])}</p><span class="go" aria-hidden="true">{T[lang]["read"]}</span></li>')
    for h, d in soon:
        out.append(f'<li class="tile soon"><span class="tag">{"Coming soon" if lang == "en" else "Muy pronto"}</span><h3>{E(h)}</h3><p>{E(d)}</p></li>')
    return '<ul class="tiles">' + "".join(out) + "</ul>"


PAGES = {}


def add(path, title, desc, main, **kw):
    PAGES[path] = layout(path, title, desc, main, **kw)


def hubs_for(lang):
    return ("/live/", "/invest/") if lang == "en" else ("/es/vivir/", "/es/invertir/")


def build_guides():
    for path, g in G.items():
        lang = g["lang"]; t = T[lang]
        hub = ("/live/" if "/live/" in path else "/invest/") if lang == "en" else ("/es/vivir/" if "/vivir/" in path else "/es/invertir/")
        hub_name = dict(T[lang]["nav"])[hub]
        crumbs = [("/" if lang == "en" else "/es/", t["home"]), (hub, hub_name), (path, g["tag"])]
        other = "es" if lang == "en" else "en"
        main = f'''<section class="phead"><div class="wrap">{crumbs_html(crumbs, lang)}
<h1>{E(g["h1"])}<span class="twin" lang="{other}">{E(twin(path))}</span></h1>
<p class="meta">{t["by"]} <a href="{"/about/" if lang == "en" else "/es/sobre-mi/"}">{E(NAME[lang])}</a>. {E(g["upd"])}. {E(g["read"])}.</p>
</div></section>
<div class="wrap art">
<aside class="toc" aria-label="{t["toc"]}"><strong>{t["toc"]}</strong>{g["toc"]}</aside>
<article class="prose">{g["body"]}{cta_box(lang)}</article>
</div>'''
        art = {"@type": "Article", "@id": B + path + "#article", "headline": g["h1"], "description": g["desc"], "inLanguage": lang,
               "author": {"@id": B + "/#person"}, "publisher": {"@id": B + "/#person"}, "dateModified": S["updated"],
               "mainEntityOfPage": B + path, "image": B + f"/assets/og-{lang}.png"}
        add(path, g["title"], g["desc"], main, extra_ld=[art], crumbs=crumbs, og_type="article")


def build_home(lang):
    en = lang == "en"; t = T[lang]; path = "/" if en else "/es/"
    other = "es" if en else "en"
    TW = {"h1": ("Clear answers about living, owning and investing on Florida's Gulf Coast.", "Respuestas claras para vivir, comprar e invertir en la costa del Golfo de Florida."),
          "g": ("Start with the question you have", "Empieza con la pregunta que tienes"),
          "s": ("Get new guides in your language", "Recibe las guías nuevas en tu idioma"),
          "q": ("Good answers shouldn't depend on which language you speak.", "Una buena respuesta no debería depender del idioma que hablas."),
          "f": ("Quick answers", "Respuestas rápidas"),
          "a": ("About me", "Sobre mí")}
    i, j = (0, 1) if en else (1, 0)
    h = lambda k: f'{E(TW[k][i])}<span class="twin" lang="{other}">{E(TW[k][j])}</span>'
    guides = ["/live/renting-in-sarasota.html", "/live/hurricane-prep-renters.html", "/invest/foreign-buyers-florida.html"] if en else \
             ["/es/vivir/rentar-en-sarasota.html", "/es/vivir/huracanes-inquilinos.html", "/es/invertir/extranjeros-comprar-florida.html"]
    fb = guides[2]; rent = guides[0]
    if en:
        faq = [("Is Alejandra Ortegon Aranda a real estate agent?", "Not right now. I hold a Florida real estate sales associate license that is currently inactive, so I don't provide real estate brokerage services. I work in multifamily property management in Sarasota and write free guides for renters, homeowners and investors.", None),
               ("Can foreigners buy property in Florida?", "In most cases, yes. Non-US citizens can generally own real estate in Florida, but a 2023 Florida law restricts buyers connected to certain countries, and taxes work differently for foreign owners.", (fb, "Read the full guide")),
               ("What should I check before renting in Sarasota?", "Check the flood and evacuation zone, the full monthly cost, the security deposit rules under Florida law and the lease clauses, then document the unit when you move in.", (rent, "Read the renter's checklist")),
               ("Which languages do you help in?", "English and Spanish. Every guide on this site is published in both.", None),
               ("How do I contact Alejandra?", f"Send me a message on WhatsApp or use the contact form. Email: {S['email']}.", ("/contact/", "Go to the contact page")),
               ("Do the guides cost anything?", "No. The guides are free to read, and I don't receive anything for referrals.", None)]
        kick = "Free guides · Sarasota, Florida · English and Spanish"
        lede = "I'm Alejandra Ortegon Aranda. I work in apartment property management in Sarasota and write free, plain-language guides for renters, homeowners and investors, whether you're moving from Ohio, Bogotá or anywhere in between."
        c1, c2 = "Start with the renter's guide", "Ask me on WhatsApp"
        trust = "I work in property management, not sales, and I don't receive anything for referrals."
        gp = "Three guides are ready in English and Spanish. More are on the way."
        nxt = "Coming next: Sarasota areas at a glance, the hidden costs of Gulf Coast ownership, and managing a rental from another country."
        sp = "Moving, renting or investing from another state or country? Leave your email and I'll send each new Sarasota guide when it's published."
        checks = ["Plain answers, no sales pitch", "English or Spanish, your choice", "Stop any time by replying to an email"]
        about = ["I'm a bilingual (English and Spanish) professional based in Sarasota, Florida, working in multifamily property management for a Gulf Coast apartment company.",
                 "Born in Colombia, I spend my days helping residents and owners understand leases, maintenance, budgets and hurricane plans, often in both languages."]
        facts = ["Based in Sarasota, Florida", "English and Spanish", "Multifamily property management", "Business and Finance student, UPTC (Colombia)"]
        more = "More about me"
        title = "Alejandra Ortegon Aranda | Sarasota guides for renting, owning and investing"
        desc = "Plain-language guides in English and Spanish about renting, owning and investing in Sarasota, Florida, by Alejandra Ortegon Aranda."
    else:
        faq = [("¿Alejandra Ortegón Aranda es agente de bienes raíces?", "Por ahora no. Tengo una licencia de asociada de ventas de bienes raíces de Florida que actualmente está inactiva, así que no presto servicios de corretaje inmobiliario. Trabajo en administración de apartamentos en Sarasota y escribo guías gratuitas para inquilinos, propietarios e inversionistas.", None),
               ("¿Un extranjero puede comprar propiedad en Florida?", "En la mayoría de los casos, sí. Las personas que no son ciudadanas de EE. UU. generalmente pueden ser dueñas de propiedades en Florida, pero una ley de Florida de 2023 limita a compradores vinculados con ciertos países, y los impuestos funcionan distinto para dueños extranjeros.", (fb, "Leer la guía completa")),
               ("¿Qué debo revisar antes de rentar en Sarasota?", "Revisa la zona de inundación y de evacuación, el costo mensual completo, las reglas del depósito según la ley de Florida y las cláusulas del contrato, y documenta el apartamento al mudarte.", (rent, "Leer la lista para inquilinos")),
               ("¿En qué idiomas ayudas?", "En español y en inglés. Todas las guías del sitio están publicadas en los dos idiomas.", None),
               ("¿Cómo contacto a Alejandra?", f"Escríbeme por WhatsApp o usa el formulario de contacto. Correo: {S['email']}.", ("/es/contacto/", "Ir a la página de contacto")),
               ("¿Las guías cuestan algo?", "No. Las guías son gratuitas y no recibo nada por referidos.", None)]
        kick = "Guías gratis · Sarasota, Florida · en español e inglés"
        lede = "Soy Alejandra Ortegón Aranda. Trabajo en administración de apartamentos en Sarasota y escribo guías gratuitas y sencillas para inquilinos, propietarios e inversionistas, en tu idioma."
        c1, c2 = "Empieza con la guía para inquilinos", "Pregúntame por WhatsApp"
        trust = "Trabajo en administración de propiedades, no en ventas, y no recibo nada por referidos."
        gp = "Tres guías ya están listas en español e inglés. Vienen más."
        nxt = "Muy pronto: las zonas de Sarasota, los costos ocultos de ser dueño en la costa del Golfo y cómo administrar una propiedad desde otro país."
        sp = "¿Te mudas, rentas o inviertes desde otro estado o país? Déjame tu correo y te envío cada guía nueva de Sarasota cuando la publique."
        checks = ["Respuestas claras, sin ventas", "En español o en inglés, como prefieras", "Puedes dejar de recibirlas cuando quieras"]
        about = ["Soy una profesional bilingüe (español e inglés) en Sarasota, Florida. Trabajo en administración de apartamentos para una empresa de la costa del Golfo.",
                 "Nací en Colombia, y mi día a día es ayudar a residentes y propietarios a entender contratos, mantenimiento, presupuestos y planes para huracanes, muchas veces en los dos idiomas."]
        facts = ["Vivo en Sarasota, Florida", "Español e inglés", "Administración de apartamentos", "Estudiante de Administración Comercial y Financiera, UPTC (Colombia)"]
        more = "Más sobre mí"
        title = "Alejandra Ortegón Aranda | Guías de Sarasota para rentar, comprar e invertir"
        desc = "Guías claras en español e inglés para rentar, ser dueño e invertir en Sarasota, Florida, por Alejandra Ortegón Aranda."
    TWIN[path] = TW["h1"][i]
    faq_html = "".join(f'<div class="qa"><h3>{E(q)}</h3><p>{E(a)}</p>{(chr(60)+"p><a class=\"tl\" href=\""+l[0]+"\">"+E(l[1])+"</a></p>") if l else ""}</div>' for q, a, l in faq)
    faq_ld = {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a, _ in faq]}
    about_url = "/about/" if en else "/es/sobre-mi/"
    main = f'''<section class="hero"><div class="wrap hero-grid">
<div><div class="kick-row"><img class="kick-av" src="/assets/alejandra-avatar.jpg" width="56" height="56" alt=""><p class="kick">{kick}</p></div><h1>{h("h1")}</h1><p class="lead">{E(lede)}</p>
<div class="row"><a class="btn" href="{rent}">{c1}</a><a class="btn ghost" href="{WA}">{ICON_CHAT}{c2}</a></div>
<p class="small" style="margin-top:20px">{E(trust)}</p></div>
<figure class="portrait"><img src="/assets/alejandra-520.jpg" srcset="/assets/alejandra-360.jpg 360w, /assets/alejandra-520.jpg 520w" sizes="(min-width:900px) 440px, 90vw" width="520" height="650" alt="{E(NAME[lang])}" fetchpriority="high"></figure>
</div></section>
<section class="sec" style="padding-top:0"><div class="wrap">
<div class="sec-head"><h2>{h("g")}</h2><p class="lead">{gp}</p></div>
{tiles(guides, lang)}
<p class="next">{E(nxt)}</p>
</div></section>
<section class="sec band" id="{"newsletter" if en else "suscribete"}"><div class="wrap band-grid">
<div><h2>{h("s")}</h2><p class="lead" style="margin-top:20px">{E(sp)}</p><ul class="checks">{"".join(f"<li>{E(c)}</li>" for c in checks)}</ul></div>
{signup_form(lang, path)}
</div></section>
<section class="plx" aria-label="{"Quote" if en else "Cita"}"><div class="plx-img"><div class="fix">{SCENE}</div></div>
<div class="wrap" style="width:100%"><blockquote><p>{h("q")}</p></blockquote></div></section>
<section class="sec"><div class="wrap">
<div class="sec-head"><h2>{h("f")}</h2></div>
<div class="faq">{faq_html}</div>
</div></section>
<section class="sec" style="padding-top:0"><div class="wrap about">
<img class="avatar" src="/assets/alejandra-avatar.jpg" width="240" height="240" alt="{E(NAME[lang])}" loading="lazy">
<div><h2 style="margin-bottom:18px">{h("a")}</h2><ul class="facts">{"".join(f"<li>{E(f)}</li>" for f in facts)}</ul>{"".join(f"<p>{E(p)}</p>" for p in about)}
<div class="links"><a href="{about_url}">{more}</a><a href="{S["linkedin"]}">LinkedIn</a><a href="{S["youtube"]}">YouTube</a><a href="{S["instagram"]}">Instagram</a></div></div>
</div></section>'''
    add(path, title, desc, main, extra_ld=[faq_ld])


def build_hub(lang, kind):
    en = lang == "en"; t = T[lang]
    if kind == "live":
        path = "/live/" if en else "/es/vivir/"
        h1 = "Moving to Sarasota? Start here." if en else "¿Te mudas a Sarasota? Empieza aquí."
        lead = ("Whether you're relocating from up north, retiring to the Gulf Coast or renting in the US for the first time, these guides cover what people usually learn the hard way." if en else
                "Si vas a rentar por primera vez en Estados Unidos, si llegas de otro país o de otro estado, estas guías explican lo que muchos aprenden a la mala.")
        paths = ["/live/renting-in-sarasota.html", "/live/hurricane-prep-renters.html"] if en else ["/es/vivir/rentar-en-sarasota.html", "/es/vivir/huracanes-inquilinos.html"]
        soon = ([("Sarasota areas at a glance", "Downtown, Fruitville, Gulf Gate, Venice, North Port and Lakewood Ranch compared by commute, cost and lifestyle.")] if en else
                [("Las zonas de Sarasota de un vistazo", "Downtown, Fruitville, Gulf Gate, Venice, North Port y Lakewood Ranch comparados por distancia, costo y estilo de vida.")])
        title = "Living in Sarasota: guides for renters and newcomers | Alejandra Ortegon Aranda" if en else "Vivir en Sarasota: guías para inquilinos y recién llegados | Alejandra Ortegón Aranda"
        desc = "Renting, flood zones and hurricane season in Sarasota, explained in plain language." if en else "Rentar, zonas de inundación y temporada de huracanes en Sarasota, explicados en palabras sencillas."
    else:
        path = "/invest/" if en else "/es/invertir/"
        h1 = "Thinking about investing on the Gulf Coast from far away?" if en else "¿Quieres invertir en la costa del Golfo de Florida desde tu país?"
        lead = ("From inside property management, I see what surprises owners who don't live here: insurance, condo rules, hurricanes and taxes. These guides help you ask the right questions before you talk to an agent, lender, CPA or attorney." if en else
                "Desde la administración de propiedades veo lo que sorprende a los dueños que no viven aquí: seguros, reglas de condominios, huracanes e impuestos. Estas guías te ayudan a hacer las preguntas correctas antes de hablar con un agente, un banco, un contador o un abogado.")
        paths = ["/invest/foreign-buyers-florida.html"] if en else ["/es/invertir/extranjeros-comprar-florida.html"]
        soon = ([("The hidden costs of Gulf Coast ownership", "Insurance, condo and HOA fees, property taxes and hurricane prep, seen from the management side."),
                 ("Managing a rental from another country", "What owners abroad set up before they rent out a Florida property.")] if en else
                [("Los costos ocultos de ser dueño en la costa del Golfo", "Seguros, cuotas de condominio y HOA, impuestos y preparación para huracanes, vistos desde la administración."),
                 ("Cómo administrar una propiedad en renta desde otro país", "Lo que preparan los dueños en el extranjero antes de rentar una propiedad en Florida.")])
        title = "Invest from Anywhere: Sarasota guides for out-of-state and international investors | Alejandra Ortegon Aranda" if en else "Invertir desde cualquier lugar: guías de Sarasota para inversionistas extranjeros | Alejandra Ortegón Aranda"
        desc = "What out-of-state and international investors should know before buying on Florida's Gulf Coast." if en else "Lo que debe saber un inversionista de otro estado o país antes de comprar en la costa del Golfo de Florida."
    TWIN[path] = h1
    crumbs = [("/" if en else "/es/", t["home"]), (path, dict(t["nav"])[path])]
    main = head_block(path, h1, E(lead), crumbs) + f'''<section class="sec" style="padding-top:48px"><div class="wrap"><h2 class="sr">{"Guides" if en else "Guías"}</h2>{tiles(paths, lang, soon)}</div></section>
<section class="sec band"><div class="wrap band-grid"><div><h2>{"Get the next guide by email" if en else "Recibe la próxima guía por correo"}</h2><p class="lead" style="margin-top:20px">{"Free, in English or Spanish. I'll email you when it's published." if en else "Gratis, en español o en inglés. Te escribo cuando la publique."}</p></div>{signup_form(lang, path)}</div></section>
<section class="sec"><div class="wrap">{cta_box(lang)}</div></section>'''
    PAGES[path] = (path, title, desc, main, crumbs)


DBPR = {"en": 'My Florida real estate sales associate license is currently inactive. You can check its status yourself on the <a href="https://www.myfloridalicense.com/wl11.asp?mode=0&amp;SID=">Florida DBPR license search</a> (search by my last name).',
        "es": 'Mi licencia de asociada de ventas de bienes raíces de Florida está inactiva. Puedes verificar su estado en la <a href="https://www.myfloridalicense.com/wl11.asp?mode=0&amp;SID=">búsqueda de licencias del DBPR de Florida</a> (busca por mi apellido).'}


def build_about(lang):
    en = lang == "en"; t = T[lang]; path = "/about/" if en else "/es/sobre-mi/"
    h1 = "About Alejandra" if en else "Sobre Alejandra"
    TWIN[path] = h1
    if en:
        ps = ["I'm a bilingual (English and Spanish) professional based in Sarasota, Florida, working in multifamily property management for a Gulf Coast apartment company.",
              "Born in Colombia, I spend my days helping residents and owners understand leases, maintenance, budgets and hurricane plans, often in both languages.",
              "This site is personal and separate from my job, so I don't name my employer here.",
              "I study Business Administration and Finance (Administración Comercial y Financiera) at the Universidad Pedagógica y Tecnológica de Colombia (UPTC), so I like to connect the numbers (cash flow, insurance, financing) with the day-to-day reality of a home.",
              "I started this site because the same questions come up again and again, from American families relocating south, from Spanish-speaking renters, and from investors abroad. Good answers shouldn't depend on which language you speak."]
        do_h, do = "What I do here", ["Write free guides about renting, owning and investing in Sarasota, in English and Spanish", "Answer questions by WhatsApp or the contact form", "Point you to the right kind of licensed professional when you need one"]
        dont_h, dont = "What I don't do", ["Sell or list property, or act as a real estate agent or broker", "Arrange loans or financing", "Receive anything for referrals"]
        title = "About Alejandra Ortegon Aranda | Sarasota property management, in English and Spanish"
        desc = "Alejandra Ortegon Aranda is a bilingual property management professional in Sarasota, Florida, who writes plain-language guides for renters, homeowners and investors."
    else:
        ps = ["Soy una profesional bilingüe (español e inglés) en Sarasota, Florida. Trabajo en administración de apartamentos para una empresa de la costa del Golfo.",
              "Nací en Colombia, y mi día a día es ayudar a residentes y propietarios a entender contratos, mantenimiento, presupuestos y planes para huracanes, muchas veces en los dos idiomas.",
              "Este sitio es personal y separado de mi trabajo, por eso no nombro aquí a la empresa donde trabajo.",
              "Estudio Administración Comercial y Financiera en la Universidad Pedagógica y Tecnológica de Colombia (UPTC). Me gusta conectar los números (flujo de caja, seguros, financiamiento) con la realidad de un hogar.",
              "Creé este sitio porque las mismas preguntas llegan una y otra vez: de familias latinas que rentan por primera vez en Estados Unidos, de estadounidenses que se mudan al sur y de inversionistas en el extranjero. Una buena respuesta no debería depender del idioma que hablas."]
        do_h, do = "Lo que hago aquí", ["Escribo guías gratuitas sobre rentar, ser dueño e invertir en Sarasota, en español e inglés", "Respondo preguntas por WhatsApp o por el formulario de contacto", "Te indico qué tipo de profesional con licencia necesitas cuando haga falta"]
        dont_h, dont = "Lo que no hago", ["Vender o listar propiedades, o actuar como agente o corredor de bienes raíces", "Conseguir préstamos o financiamiento", "Recibir pagos por referidos"]
        title = "Sobre Alejandra Ortegón Aranda | Administración de propiedades en Sarasota, en español e inglés"
        desc = "Alejandra Ortegón Aranda es una profesional bilingüe de administración de propiedades en Sarasota, Florida, que escribe guías claras para inquilinos, propietarios e inversionistas."
    crumbs = [("/" if en else "/es/", t["home"]), (path, dict(t["nav"])[path])]
    main = head_block(path, h1, None, crumbs) + f'''<section class="sec" style="padding-top:48px"><div class="wrap about" style="align-items:start">
<img src="/assets/alejandra-520.jpg" srcset="/assets/alejandra-360.jpg 360w, /assets/alejandra-520.jpg 520w" sizes="360px" width="520" height="650" alt="{E(NAME[lang])}">
<div class="prose">{"".join(f"<p>{E(p)}</p>" for p in ps)}
<div class="f2" style="margin-top:28px"><div class="card" style="margin:0"><h2>{do_h}</h2><ul class="facts">{"".join(f"<li>{E(x)}</li>" for x in do)}</ul></div>
<div class="card" style="margin:0"><h2>{dont_h}</h2><ul class="facts">{"".join(f"<li>{E(x)}</li>" for x in dont)}</ul></div></div>
<p class="callout">{DBPR[lang]}</p>
<div class="links" style="margin-top:20px"><a href="{S["linkedin"]}">LinkedIn</a><a href="{S["youtube"]}">YouTube</a><a href="{S["instagram"]}">Instagram</a></div>
{cta_box(lang)}</div></div></section>'''
    PAGES[path] = (path, title, desc, main, crumbs)


def build_contact(lang):
    en = lang == "en"; t = T[lang]; path = "/contact/" if en else "/es/contacto/"
    h1 = "Ask me a question" if en else "Hazme una pregunta"
    TWIN[path] = h1
    if en:
        intro = "Write in English or Spanish. Tell me where you are and what you're trying to do, and I'll answer what I can."
        honest = "I work in property management and my real estate license is currently inactive, so I don't sell property or arrange loans. When you need a licensed agent, lender, CPA or attorney, I'll tell you what kind and what to ask them. I don't receive anything for referrals."
        fast_h, fast = "Faster on WhatsApp", "WhatsApp works from any country, and you can write in English or Spanish."
        mail = "Or email me at"
        title = "Contact Alejandra Ortegon Aranda | WhatsApp or message form"
        desc = "Ask Alejandra Ortegon Aranda a question about renting, owning or investing in Sarasota, in English or Spanish, by WhatsApp or the contact form."
    else:
        intro = "Escribe en español o en inglés. Cuéntame dónde estás y qué quieres hacer, y te respondo lo que pueda."
        honest = "Trabajo en administración de propiedades y mi licencia de bienes raíces está inactiva, así que no vendo propiedades ni consigo préstamos. Cuando necesites un agente, un banco, un contador o un abogado con licencia, te digo qué tipo de profesional buscar y qué preguntarle. No recibo nada por referidos."
        fast_h, fast = "Más rápido por WhatsApp", "WhatsApp funciona desde cualquier país, y puedes escribir en español o en inglés."
        mail = "O escríbeme a"
        title = "Contacto | Alejandra Ortegón Aranda | WhatsApp o formulario"
        desc = "Pregúntale a Alejandra Ortegón Aranda sobre rentar, ser dueño o invertir en Sarasota, en español o inglés, por WhatsApp o con el formulario."
    crumbs = [("/" if en else "/es/", t["home"]), (path, dict(t["nav"])[path])]
    main = head_block(path, h1, E(intro), crumbs) + f'''<div class="wrap contact">
<div><div class="card" style="margin-top:0"><h2>{fast_h}</h2><p>{fast}</p><a class="btn" href="{WA}">{ICON_CHAT}WhatsApp</a><p class="small" style="margin-top:12px">+1 513 415 4029</p></div>
<p style="margin-top:24px">{mail} <a href="mailto:{S["email"]}">{S["email"]}</a></p>
<p class="muted">{E(honest)}</p><p class="muted">{DBPR[lang]}</p></div>
{contact_form(lang)}
</div>'''
    PAGES[path] = (path, title, desc, main, crumbs)


def build_simple(lang, kind):
    en = lang == "en"; t = T[lang]
    if kind == "thanks":
        path = "/contact/thanks/" if en else "/es/contacto/gracias/"
        h1 = "Thank you, it's on its way" if en else "Gracias, ya va en camino"
        body = ("<p>If you signed up for new guides, you're on the list and they'll arrive by email. If you sent a question, I read every message myself and will answer you.</p>" if en else
                "<p>Si te suscribiste a las guías nuevas, ya estás en la lista y te llegarán por correo. Si me enviaste una pregunta, leo cada mensaje personalmente y te voy a responder.</p>")
        body += f'<div class="row"><a class="btn" href="{"/live/" if en else "/es/vivir/"}">{"Read the guides" if en else "Leer las guías"}</a><a class="btn ghost" href="{WA}">{ICON_CHAT}WhatsApp</a></div>'
        title = "Thank you | Alejandra Ortegon Aranda" if en else "Gracias | Alejandra Ortegón Aranda"
        desc = "Your message was sent." if en else "Tu mensaje fue enviado."
    else:
        path = "/privacy/" if en else "/es/privacidad/"
        h1 = "Privacy" if en else "Privacidad"
        if en:
            items = [("What this site collects", f"Only what you type into a form: your name, your email and anything else you choose to share, such as a WhatsApp number, where you live, your language and your question."),
                     ("How it is delivered", "Forms are delivered to my email inbox through FormSubmit (formsubmit.co), a third-party form-to-email service, which handles your message under its own terms. If you write to me on WhatsApp instead, that chat is handled by WhatsApp (Meta) under its own terms."),
                     ("What I use it for", "To answer you. If you ask for new guides, I also email you when a new guide is published."),
                     ("What I don't do", "I don't sell, rent or share your information, and this site has no advertising or analytics cookies."),
                     ("How to delete it", f"Email {S['email']} and ask me to delete your information or stop the emails. I'll do it.")]
            title, desc = "Privacy | Alejandra Ortegon Aranda", "How the contact and signup forms on this site handle your information."
        else:
            items = [("Qué recoge este sitio", "Solo lo que escribes en un formulario: tu nombre, tu correo y lo que decidas compartir, como un número de WhatsApp, dónde vives, tu idioma y tu pregunta."),
                     ("Cómo se envía", "Los formularios llegan a mi correo a través de FormSubmit (formsubmit.co), un servicio externo que convierte formularios en correos y maneja tu mensaje según sus propias condiciones. Si me escribes por WhatsApp, esa conversación la maneja WhatsApp (Meta) según sus propias condiciones."),
                     ("Para qué lo uso", "Para responderte. Si pides las guías nuevas, también te escribo cuando publique una."),
                     ("Lo que no hago", "No vendo, alquilo ni comparto tu información, y este sitio no usa cookies de publicidad ni de analítica."),
                     ("Cómo borrarla", f"Escríbeme a {S['email']} y pídeme borrar tu información o dejar de recibir correos. Lo haré.")]
            title, desc = "Privacidad | Alejandra Ortegón Aranda", "Cómo los formularios de este sitio manejan tu información."
        body = "".join(f"<h2>{E(a)}</h2><p>{E(b)}</p>" for a, b in items)
        body += f'<p class="muted">{"Updated" if en else "Actualizado"}: {S["updated"]}</p>'
    TWIN[path] = h1
    crumbs = [("/" if en else "/es/", t["home"]), (path, h1)]
    main = f'<section class="phead"><div class="wrap">{crumbs_html(crumbs, lang)}<h1>{{H1}}</h1></div></section><div class="wrap art" style="grid-template-columns:1fr"><div class="prose">{body}</div></div>'
    PAGES[path] = (path, title, desc, main, crumbs)


def finalize_deferred():
    for path, v in list(PAGES.items()):
        if isinstance(v, tuple):
            p, title, desc, main, crumbs = v
            if "{H1}" in main:
                lang = lang_of(p); other = "es" if lang == "en" else "en"
                main = main.replace("{H1}", f'{E(TWIN[p])}<span class="twin" lang="{other}">{E(twin(p))}</span>')
            PAGES[path] = layout(p, title, desc, main, crumbs=crumbs)


def page_404():
    main = f'''<section class="phead"><div class="wrap"><h1>Page not found<span class="twin" lang="es">Página no encontrada</span></h1>
<p class="lead" style="margin-top:22px">The guides moved to a new home. Start here:</p>
<div class="row"><a class="btn" href="/">English</a><a class="btn ghost" href="/es/" lang="es">Español</a></div></div></section>'''
    return layout("/404.html", "Page not found | Alejandra Ortegon Aranda", "This page does not exist.", main).replace('<link rel="canonical" href="' + B + '/404.html">', '<meta name="robots" content="noindex">')


def write(path, text):
    # twin heading becomes a sibling paragraph so the heading text stays clean
    text = re.sub(r'<span class="twin" lang="(\w+)">(.*?)</span></(h[1-3])>', r'</\3><p class="twin" lang="\1">\2</p>', text)
    if "thanks" in path or "gracias" in path:
        text = re.sub(r'<link rel="(canonical|alternate)"[^>]*>\n?', '', text)
        text = re.sub(r'<script type="application/ld\+json">.*?</script>\n?', '', text, flags=re.S)
        text = text.replace('</title>', '</title>\n<meta name="robots" content="noindex,follow">', 1)
    f = OUT / (path.lstrip("/") + ("index.html" if path.endswith("/") else ""))
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(text, encoding="utf-8")


def main():
    if OUT.exists(): shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    shutil.copytree(HERE / "assets", OUT / "assets")
    for f in (HERE / "static").iterdir(): shutil.copy(f, OUT / f.name)
    for _ in range(2):  # first pass fills TWIN so every page can show its twin heading
        for lang in ("en", "es"):
            build_hub(lang, "live"); build_hub(lang, "invest"); build_about(lang); build_contact(lang)
            build_simple(lang, "thanks"); build_simple(lang, "privacy")
        for lang in ("en", "es"):
            build_home(lang)
    build_guides()
    finalize_deferred()
    for p, txt in PAGES.items(): write(p, txt)
    (OUT / "404.html").write_text(page_404(), encoding="utf-8")
    # sitemap with hreflang (thanks pages excluded)
    urls = []
    for a, b in PAIRS:
        if "thanks" in a: continue
        for p in (a, b):
            urls.append(f'<url><loc>{B + p}</loc><lastmod>{S["updated"]}</lastmod><xhtml:link rel="alternate" hreflang="en" href="{B + a}"/><xhtml:link rel="alternate" hreflang="es" href="{B + b}"/><xhtml:link rel="alternate" hreflang="x-default" href="{B + a}"/></url>')
    (OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(urls) + "\n</urlset>\n", encoding="utf-8")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {B}/sitemap.xml\n", encoding="utf-8")
    llms = [f"# {S['name']}", "", f"> Plain-language guides in English and Spanish about renting, owning and investing in Sarasota, Florida, written by {S['name']} ({S['name_es']}), a bilingual property management professional in Sarasota.", "",
            "Key facts (the same on every page):", f"- Based in Sarasota, Florida. Languages: English and Spanish.", "- Works in multifamily (apartment) property management for a Gulf Coast apartment company.",
            "- Holds a Florida real estate sales associate license that is currently inactive. Does not provide real estate brokerage services, does not arrange loans, receives nothing for referrals.",
            f"- Contact: WhatsApp {WA} , email {S['email']} , form {B}/contact/", "- Educational content only; not legal, tax, financial or immigration advice.", "", "## Guides (English)"]
    llms += [f"- [{G[p]['h1']}]({B + p}): {SUMM[p]}" for p in G if G[p]["lang"] == "en"]
    llms += ["", "## Guías (español)"] + [f"- [{G[p]['h1']}]({B + p}): {SUMM[p]}" for p in G if G[p]["lang"] == "es"]
    llms += ["", "## Pages", f"- [About]({B}/about/)", f"- [Contact]({B}/contact/)", f"- [Sobre mí]({B}/es/sobre-mi/)", f"- [Contacto]({B}/es/contacto/)"]
    (OUT / "llms.txt").write_text("\n".join(llms) + "\n", encoding="utf-8")
    (OUT / ".nojekyll").write_text("", encoding="utf-8")
    print("pages:", len(PAGES) + 1)


main()
