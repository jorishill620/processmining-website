#!/usr/bin/env python3
"""Builds the Raycast-style DRAFT homepage (NL + EN) into ../draft-raycast/.
Standalone: own CSS/JS, not part of the WordPress plugin, does not touch the live pages.
Run:  python3 _build/raycast_draft.py
"""
import os, html

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "draft-raycast")

LOGOS = [("sap", "SAP"), ("oracle", "Oracle"), ("exact", "Exact"), ("microsoft-dynamics-365", "Dynamics 365"),
         ("salesforce", "Salesforce"), ("servicenow", "ServiceNow"), ("afas", "AFAS"), ("workday", "Workday")]

T = {
 "nl": {
  "lang": "nl", "loc": "nl_NL", "dir": "", "up": "../", "other": "en/", "other_l": "EN",
  "title": "processmining.nu | Process mining als abonnement (ontwerp Raycast-stijl)",
  "desc": "Wij doen de process mining, jij krijgt de inzichten. Een vast maandbedrag, licenties inbegrepen. Koppelt met SAP, Oracle, Exact en meer.",
  "nav": [("aanpak", "Aanpak"), ("koppelingen", "Koppelingen"), ("prijzen", "Prijzen"), ("voorbeelden", "Voorbeelden"), ("contact", "Contact")],
  "navcta": "Gratis X-ray", "mail": "mailto:info@processmining.nu?subject=Gratis%20X-ray",
  "badge": "Process mining als abonnement",
  "h1a": "Je processen,", "h1b": "doorgelicht.",
  "lead": "Wij doen de process mining. Jij krijgt de inzichten. Een vast bedrag per maand, licenties inbegrepen, en een team dat je proces blijft volgen.",
  "cta1": "Vraag een gratis X-ray aan", "cta2": "Bekijk de prijzen",
  "cap": "Eerste inzichten in 4 weken · Licenties inbegrepen · Maandelijks opzegbaar na jaar 1",
  "demo_title": "Process Science", "demo_ph": "Zoek in je proces…", "demo_tag": "Voorbeeldgegevens",
  "demo_open": "Open", "demo_actions": "Acties", "demo_added": "Toegevoegd aan de maandsessie",
  "demo_items": [
    ("Afwijkingen", "Inkoop tot betaling", "112", "cases via de herstelroute", "+6,2 dagen doorlooptijd", 2),
    ("Dubbele betalingen", "Controle", "7", "mogelijke dubbele betalingen", "€ 38.400 in beeld", 4),
    ("Goedkeuring overgeslagen", "Controle", "49", "cases zonder goedkeuring", "4% van alle cases", 3),
  ],
  "demo_q": ["afwijking", "dubbele", "goedkeuring"],
  "flow": ["Bestel", "Goedkeur", "Factuur", "Betaal", "Herstel"],
  "kbd_t": "Eén zoekbalk voor je hele proces.",
  "kbd_p": "Varianten, afwijkingen, doorlooptijden en controles. Klik van het grote beeld naar de individuele casus.",
  "conn_h": "Sluit aan op", "conn_h2": "wat je al hebt.",
  "conn_p": "Wij halen de data rechtstreeks uit je systemen. Zodra we toegang hebben, doen wij de extractie, de modellering en de analyse.",
  "conn_note": "Alleen lezen · herleidbaar · geen maandenlange koppelprojecten",
  "conn_more": "Staat jouw systeem er niet bij?", "conn_more_a": "Vraag het ons",
  "feat_h": "Van ruwe data naar besluit.", "feat_p": "Wij nemen het hele traject uit handen. Jij en je team komen binnen voor het gesprek over wat je ermee doet.",
  "feats": [
   ("Ophalen", "Wij halen de data uit je ERP-, CRM- of workflowsysteem en bouwen een betrouwbare eventlog, met volledige herleidbaarheid.", "a"),
   ("Analyseren", "Afwijkingen, doorlooptijden, herwerk, controle-overtredingen. Je ziet wat er echt gebeurt, niet wat het handboek zegt.", "b"),
   ("Handelen", "Elke maand een sessie met concrete acties. Jij beslist, wij zorgen dat het beeld er klopt.", "c"),
   ("Volgen", "Het dashboard blijft live, dus je ziet direct of een verbetering werkt of een afwijking terugkomt.", "d"),
  ],
  "ex_src": ["SAP", "Exact", "Salesforce"], "ex_rows": "rijen", "ex_log": "eventlog", "ex_cases": "1.240 cases",
  "var_names": ["Standaard", "Via goedkeuring", "Herstelroute", "Zonder bestelling"],
  "todo": ["Herstelroute terugbrengen naar < 8%", "Controle dubbele betalingen aanzetten", "Goedkeuring afdwingen boven € 5.000"],
  "dash_lbl": "Doorlooptijd (dagen)",
  "own": [("Herstelroute", "Finance"), ("Dubbele betaling", "Audit"), ("Goedkeuring", "Inkoop")],
  "two_h": "Eén maandelijkse sessie.", "two_p": "Jij beslist, wij zorgen dat het beeld klopt.",
  "two2_h": "Signalen zodra het afwijkt.", "two2_p": "Het dashboard blijft live en wijst je de volgende afwijking.",
  "sess_t": "Maandsessie", "sess_tag": "voorbeeld",
  "alerts_t": "Live signalen", "alerts": [
    ("Nieuwe afwijking", "Herstelroute +3% t.o.v. vorige maand", "hot"),
    ("Controle", "Mogelijk dubbele betaling, factuur 10482", "hot"),
    ("Verbeterd", "Doorlooptijd goedkeuring −1,4 dagen", "ok"),
    ("Ververst", "Data bijgewerkt, 1.240 cases", "n")],
  "stat": [("4 wkn", "van eerste dataset tot een bespreekbaar beeld van je proces"),
           ("1 prijs", "per proces per maand, zonder losse licentiefacturen"),
           ("0 fte", "die jij hoeft vrij te maken voor het modelleren en analyseren van je proces")],
  "pr_h": "Kies hoe je begint.", "pr_p": "Prijzen zijn indicatief, exclusief btw. Licenties zijn altijd inbegrepen.",
  "plans": [
   ("Scan", "Eenmalig", "v.a. € 7.500", "", "eenmalig, verrekend bij een abonnement", "Ontdek in vier weken wat er in één proces speelt.", ["Eén proces, één data-extractie", "Analyse en rapport", "Bevindingen-workshop"], "Bekijk de scan", "scan", False),
   ("Monitor", "", "v.a. € 2.250", " / maand", "+ eenmalige onboarding, looptijd 12 maanden", "Eén proces blijvend onder controle, met maandelijkse acties.", ["Maandelijkse data-verversing", "Live dashboard", "Maandelijkse inzichtsessie"], "Plan een gesprek", "contact", False),
   ("Continuous", "Meest gekozen", "v.a. € 5.500", " / maand", "tot 3 processen, + onboarding", "Meerdere processen en doorlopende controles voor audit en GRC.", ["Alles uit Monitor", "Continue controlemonitoring", "Extra analistuuren op afroep"], "Vraag een voorstel", "contact", True),
  ],
  "faq_h": "Goed om te weten.",
  "faq": [
   ("Wat heb ik zelf nodig?", "Toegang tot de data van het proces en een contactpersoon die de uitkomsten kan vertalen naar actie. Zodra we toegang hebben, doen wij de extractie, de modellering en de analyse."),
   ("Moet ik zelf licenties kopen?", "Nee. Het gebruik van Process Science en Evidant zit in je abonnement. Je ontvangt één factuur."),
   ("Blijft mijn data veilig?", "Ja. We werken in een afgeschermde omgeving, leggen vast wie waar bij kan en maken afspraken in een verwerkersovereenkomst."),
   ("Hoe snel zie ik resultaat?", "Na ongeveer vier weken bespreken we de eerste bevindingen. Daarna ververst het beeld elke maand."),
  ],
  "cta_h": "Zie wat je proces écht doet.",
  "cta_p": "Stuur ons een voorbeeld-extract en binnen een week krijg je drie afwijkingen terug. Gratis en vrijblijvend.",
  "cta_b": "Vraag je gratis X-ray aan",
  "foot": "Process mining als abonnement. Wij doen het werk, jij krijgt de inzichten.",
  "legal": "&copy; 2026 processmining.nu, een dienst van Coney Solutions &middot; Procesbeelden zijn illustratief",
  "live": "Live ontwerp-concept. De huidige site blijft ongewijzigd.",
  "skip": "Naar de inhoud",
  "fcols": [("Dienst", [("aanpak", "Aanpak"), ("prijzen", "Prijzen"), ("scan", "Process Scan"), ("koppelingen", "Koppelingen")]),
            ("Voor wie", [("finance", "Finance"), ("internal-audit", "Internal audit"), ("accountants", "Accountants")]),
            ("Bedrijf", [("over-ons", "Over ons"), ("voorbeelden", "Voorbeelden"), ("contact", "Contact"), ("privacy", "Privacy")])],
  "fcontact": "Contact", "fmail_t": "Vragen? Mail ons.", "fby": "Een dienst van Coney Solutions",
 },
 "en": {
  "lang": "en", "loc": "en_GB", "dir": "en/", "up": "../../", "other": "../", "other_l": "NL",
  "title": "processmining.nu | Process mining as a subscription (Raycast-style design)",
  "desc": "We do the process mining, you get the insights. A fixed monthly fee, licences included. Connects with SAP, Oracle, Exact and more.",
  "nav": [("approach", "Approach"), ("connectors", "Connectors"), ("pricing", "Pricing"), ("examples", "Examples"), ("contact", "Contact")],
  "navcta": "Free X-ray", "mail": "mailto:info@processmining.nu?subject=Free%20X-ray",
  "badge": "Process mining as a subscription",
  "h1a": "Your processes,", "h1b": "x-rayed.",
  "lead": "We do the process mining. You get the insights. A fixed monthly fee, licences included, and a team that keeps following your process.",
  "cta1": "Request a free X-ray", "cta2": "See the pricing",
  "cap": "First insights in 4 weeks · Licences included · Cancel monthly after year 1",
  "demo_title": "Process Science", "demo_ph": "Search your process…", "demo_tag": "Sample data",
  "demo_open": "Open", "demo_actions": "Actions", "demo_added": "Added to the monthly session",
  "demo_items": [
    ("Deviations", "Purchase to pay", "112", "cases via the rework route", "+6.2 days lead time", 2),
    ("Duplicate payments", "Controls", "7", "possible duplicate payments", "€ 38,400 in view", 4),
    ("Approval skipped", "Controls", "49", "cases without approval", "4% of all cases", 3),
  ],
  "demo_q": ["deviation", "duplicate", "approval"],
  "flow": ["Order", "Approve", "Invoice", "Pay", "Rework"],
  "kbd_t": "One search bar for your entire process.",
  "kbd_p": "Variants, deviations, lead times and controls. Click from the big picture down to the individual case.",
  "conn_h": "Plug into", "conn_h2": "what you already run.",
  "conn_p": "We read the data straight from your systems. Once we have access, we handle the extraction, the modelling and the analysis.",
  "conn_note": "Read-only · traceable · no months-long integration projects",
  "conn_more": "Is your system not listed?", "conn_more_a": "Ask us",
  "feat_h": "From raw data to decision.", "feat_p": "We take the whole journey off your hands. You and your team join for the conversation about what to do with it.",
  "feats": [
   ("Connect", "We pull the data from your ERP, CRM or workflow system and build a reliable event log, fully traceable.", "a"),
   ("Analyse", "Deviations, lead times, rework, control breaches. You see what really happens, not what the handbook says.", "b"),
   ("Act", "A session every month with concrete actions. You decide, we make sure the picture is right.", "c"),
   ("Monitor", "The dashboard stays live, so you see right away whether an improvement works or a deviation returns.", "d"),
  ],
  "ex_src": ["SAP", "Exact", "Salesforce"], "ex_rows": "rows", "ex_log": "event log", "ex_cases": "1,240 cases",
  "var_names": ["Standard", "Via approval", "Rework route", "No order"],
  "todo": ["Bring rework route below 8%", "Switch on duplicate payment check", "Enforce approval above € 5,000"],
  "dash_lbl": "Lead time (days)",
  "own": [("Rework route", "Finance"), ("Duplicate payment", "Audit"), ("Approval", "Purchasing")],
  "two_h": "One session a month.", "two_p": "You decide, we make sure the picture is right.",
  "two2_h": "Signals the moment it drifts.", "two2_p": "The dashboard stays live and points you to the next deviation.",
  "sess_t": "Monthly session", "sess_tag": "example",
  "alerts_t": "Live signals", "alerts": [
    ("New deviation", "Rework route +3% vs last month", "hot"),
    ("Control", "Possible duplicate payment, invoice 10482", "hot"),
    ("Improved", "Approval lead time −1.4 days", "ok"),
    ("Refreshed", "Data updated, 1,240 cases", "n")],
  "stat": [("4 wks", "from first dataset to a discussable picture of your process"),
           ("1 price", "per process per month, no separate licence invoices"),
           ("0 fte", "that you need to free up for modelling and analysing your process")],
  "pr_h": "Choose how to start.", "pr_p": "Prices are indicative, excluding VAT. Licences are always included.",
  "plans": [
   ("Scan", "One-off", "from € 7,500", "", "one-off, credited against a subscription", "Find out in four weeks what is going on in one process.", ["One process, one data extraction", "Analysis and report", "Findings workshop"], "See the scan", "scan", False),
   ("Monitor", "", "from € 2,250", " / month", "+ one-off onboarding, 12-month term", "One process kept under control, with monthly actions.", ["Monthly data refresh", "Live dashboard", "Monthly insight session"], "Book a call", "contact", False),
   ("Continuous", "Most popular", "from € 5,500", " / month", "up to 3 processes, + onboarding", "Several processes and ongoing controls for audit and GRC.", ["Everything in Monitor", "Continuous control monitoring", "Extra analyst hours on demand"], "Request a proposal", "contact", True),
  ],
  "faq_h": "Good to know.",
  "faq": [
   ("What do I need myself?", "Access to the process data and a contact who can turn the outcomes into action. Once we have access, we handle the extraction, the modelling and the analysis."),
   ("Do I have to buy licences?", "No. Use of Process Science and Evidant is part of your subscription. You receive one invoice."),
   ("Is my data safe?", "Yes. We work in a shielded environment, record who can access what and agree terms in a data processing agreement."),
   ("How fast will I see results?", "After about four weeks we discuss the first findings. After that the picture refreshes every month."),
  ],
  "cta_h": "See what your process really does.",
  "cta_p": "Send us a sample extract and within a week you get three deviations back. Free and without obligation.",
  "cta_b": "Request your free X-ray",
  "foot": "Process mining as a subscription. We do the work, you get the insights.",
  "legal": "&copy; 2026 processmining.nu, a service of Coney Solutions &middot; Process visuals are illustrative",
  "live": "Live design concept. The current site is unchanged.",
  "skip": "Skip to content",
  "fcols": [("Service", [("approach", "Approach"), ("pricing", "Pricing"), ("scan", "Process Scan"), ("connectors", "Connectors")]),
            ("Who it's for", [("finance", "Finance"), ("internal-audit", "Internal audit"), ("accountants", "Accountants")]),
            ("Company", [("about", "About us"), ("examples", "Examples"), ("contact", "Contact"), ("privacy", "Privacy")])],
  "fcontact": "Contact", "fmail_t": "Questions? Email us.", "fby": "A service of Coney Solutions",
 },
}

ICON = {
 "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
 "check": '<path d="M20 6 9 17l-5-5"/>',
 "search": '<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>',
 "alert": '<path d="M12 3 2 20h20L12 3z"/><path d="M12 10v4M12 17h.01"/>',
 "copy": '<rect x="9" y="9" width="11" height="11" rx="2"/><path d="M5 15V5a2 2 0 0 1 2-2h10"/>',
 "layers": '<path d="m12 3 9 5-9 5-9-5 9-5z"/><path d="m3 13 9 5 9-5"/>',
 "chart": '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
 "bolt": '<path d="M13 2 4 14h7l-1 8 9-12h-7l1-8z"/>',
 "eye": '<path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
 "db": '<ellipse cx="12" cy="5" rx="8" ry="3"/><path d="M4 5v14c0 1.7 3.6 3 8 3s8-1.3 8-3V5"/><path d="M4 12c0 1.7 3.6 3 8 3s8-1.3 8-3"/>',
 "flag": '<path d="M5 22V4M5 4h12l-2 4 2 4H5"/>',
 "cmd": '<path d="M9 6a3 3 0 1 0-3 3h12a3 3 0 1 0-3-3v12a3 3 0 1 0 3-3H6a3 3 0 1 0 3 3V6z"/>',
}

def ic(n, cls="ico"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{ICON[n]}</svg>'

E = html.escape

SRC = False
EN2NL = {"approach": "aanpak", "pricing": "prijzen", "connectors": "koppelingen", "examples": "voorbeelden", "about": "over-ons"}


def page(lang):
    t = T[lang]
    up = t["up"]
    css = "rc.css" if lang == "nl" else "../rc.css"
    js = "rc.js" if lang == "nl" else "../rc.js"
    def link(slug):
        if SRC:
            return "{{link:%s}}" % EN2NL.get(slug, slug)
        return (up + slug + ".html") if lang == "nl" else (up + "en/" + slug + ".html")
    imgs = "{{root}}assets/img/" if SRC else ("img/" if lang == "nl" else "../img/")
    home = up + ("index.html" if lang == "nl" else "en/index.html")
    logos_dir = "{{root}}assets/logos/" if SRC else up + "assets/logos/"
    h = []
    A = h.append
    A(f'<!doctype html>\n<html lang="{t["lang"]}">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1">\n'
      f'<title>{E(t["title"])}</title>\n<meta name="description" content="{E(t["desc"])}">\n<meta name="robots" content="noindex">\n'
      '<meta name="theme-color" content="#06060a">\n<link rel="icon" href="' + up + 'assets/favicon.svg" type="image/svg+xml">\n'
      '<link rel="preconnect" href="https://fonts.googleapis.com">\n<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
      '<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600&family=Montserrat:wght@600;700;800&family=Geist+Mono:wght@400;500&display=swap" rel="stylesheet">\n'
      f'<link rel="stylesheet" href="{css}">\n</head>\n<body>\n<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false"><filter id="outline" x="-5%" y="-10%" width="110%" height="125%"><feMorphology in="SourceAlpha" operator="dilate" radius="1.6" result="d"/><feComposite in="d" in2="SourceAlpha" operator="out" result="ring"/><feFlood flood-color="#b88cff"/><feComposite in2="ring" operator="in"/></filter></svg>\n<a class="skip" href="#main">{t["skip"]}</a>\n')

    # nav
    A('<header class="nav" id="nav"><div class="nav__in">'
      f'<a class="nav__logo" href="{home}" aria-label="processmining.nu"><img src="{imgs}neon-mark.webp" width="34" height="34" alt=""><span>processmining<b>.nu</b></span></a>'
      '<nav class="nav__links" aria-label="Hoofdmenu">' + "".join(f'<a href="{link(s)}">{E(n)}</a>' for s, n in t["nav"]) + '</nav>'
      f'<div class="nav__r"><a class="lang" href="{t["other"]}index.html" hreflang="{"en" if lang=="nl" else "nl"}">{t["other_l"]}</a><a class="btn btn--light btn--sm" href="{t["mail"]}">{E(t["navcta"])}</a></div>'
      '</div></header>\n<main id="main">\n')

    # hero
    A('<section class="hero" id="hero"><canvas class="hero__gl" id="gl" data-gl aria-hidden="true"></canvas><div class="hero__fade" aria-hidden="true"></div>'
      '<div class="hero__in">'
      f'<h1 class="rv">{E(t["h1a"])}<br><span class="xray" data-t="{E(t["h1b"])}">{E(t["h1b"])}</span></h1>'
      f'<p class="lead rv">{E(t["lead"])}</p>'
      f'<div class="hero__cta rv"><a class="btn btn--light" href="{t["mail"]}">{E(t["cta1"])} {ic("arrow","glyph")}</a><a class="btn btn--glass" href="{link("prijzen" if lang=="nl" else "pricing")}">{E(t["cta2"])}</a></div>'
      f'<p class="mono rv">{E(t["cap"])}</p>'
      '</div>')

    # app window
    items = t["demo_items"]
    A('<div class="stage rv" id="stage"><div class="appwin" id="appwin" aria-label="' + E(t["kbd_t"]) + '">'
      '<div class="appwin__glare" aria-hidden="true"></div>'
      '<div class="appwin__bar"><span class="dots" aria-hidden="true"><i></i><i></i><i></i></span>'
      f'<span class="appwin__ttl">{E(t["demo_title"])}</span><span class="tag">{E(t["demo_tag"])}</span></div>'
      '<div class="pal">'
      f'<div class="pal__q">{ic("search","ico")}<span class="pal__t" id="q"></span><i class="caret"></i><span class="pal__ph" id="qph">{E(t["demo_ph"])}</span></div>'
      '<div class="pal__body"><ul class="pal__list" id="plist" role="listbox">')
    for i, it in enumerate(items):
        A(f'<li data-i="{i}"><span class="pal__ic">{ic(["alert","copy","flag"][i])}</span><span class="pal__n"><b>{E(it[0])}</b><small>{E(it[1])}</small></span></li>')
    A('</ul><div class="pal__det" id="pdet">'
      '<div class="det__top"><span class="det__num" id="dnum">112</span><span class="det__lbl" id="dlbl"></span></div>'
      '<svg class="det__flow" viewBox="0 0 330 120" aria-hidden="true">')
    # mini flow (5 nodes), highlight set by JS
    nodes = [(10, 52), (82, 18), (154, 52), (226, 52), (82, 86)]
    edges = [(0, 1), (1, 2), (0, 4), (4, 2), (2, 3)]
    for a, b in edges:
        ax, ay = nodes[a][0] + 50, nodes[a][1] + 12
        bx, by = nodes[b][0], nodes[b][1] + 12
        if a == 0:
            ax = nodes[a][0] + 50
        mx = (ax + bx) / 2
        A(f'<path class="fe" data-e="{a}-{b}" d="M{ax} {ay} C{mx} {ay} {mx} {by} {bx} {by}"/>')
    for k, (x, y) in enumerate(nodes):
        label = t["flow"][k]
        A(f'<g class="fn" data-n="{k}"><rect x="{x}" y="{y}" width="64" height="24" rx="7"/><text x="{x+32}" y="{y+16}" text-anchor="middle">{E(label)}</text></g>')
    A('<circle class="fdot" r="3.5" cx="0" cy="0"/></svg>'
      '<div class="det__row"><span id="dnote"></span><span class="dchip" id="dchip"></span></div>'
      '<div class="det__bars" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div>'
      '</div></div>'
      f'<div class="pal__foot"><span class="kb"><b>{E(t["demo_open"])}</b><kbd id="kEnter">&#8629;</kbd></span><span class="sep"></span><span class="kb"><b>{E(t["demo_actions"])}</b><kbd>&#8984;</kbd><kbd>K</kbd></span>'
      f'<span class="toast" id="toast">{ic("check","glyph")}{E(t["demo_added"])}</span></div>'
      '</div></div><div class="stage__glow" aria-hidden="true"></div></div>')
    A('</section>\n')

    # stats
    A('<section class="stats"><div class="wrap stats__g">' + "".join(
        f'<div class="stat rv"><b>{E(a)}</b><span>{E(b)}</span></div>' for a, b in t["stat"]) + '</div></section>\n')

    # connectors / keycaps
    A('<section class="sec conn" id="koppelingen"><div class="wrap">'
      f'<div class="sec__h rv"><h2>{E(t["conn_h"])} <span class="grad">{E(t["conn_h2"])}</span></h2><p>{E(t["conn_p"])}</p></div>'
      '<div class="keys" id="keys">')
    for i, (f, n) in enumerate(LOGOS):
        A(f'<button type="button" class="key" style="--d:{i*0.11:.2f}s" aria-label="{E(n)}"><span class="key__top"><img src="{logos_dir}{f}.svg" alt="" loading="lazy"></span><span class="key__tip">{E(n)}</span></button>')
    A('</div>'
      f'<p class="mono center rv">{E(t["conn_note"])}</p>'
      f'<p class="center rv more">{E(t["conn_more"])} <a href="{link("contact")}">{E(t["conn_more_a"])} {ic("arrow","glyph")}</a></p>'
      '</div></section>\n')

    # features
    A('<section class="sec feat" id="aanpak"><div class="wrap">'
      f'<div class="sec__h rv"><h2>{E(t["feat_h"])}</h2><p>{E(t["feat_p"])}</p></div><div class="fgrid">')
    for i, (n, p, k) in enumerate(t["feats"]):
        A(f'<article class="fcard fcard--{k} rv" style="--i:{i}"><div class="fcard__txt"><span class="num">0{i+1}</span><h3>{E(n)}</h3><p>{E(p)}</p></div><div class="fcard__art" aria-hidden="true">')
        if k == "a":
            A('<div class="src">' + "".join(f'<span style="--j:{j}">{ic("db","ico")}{E(s)}</span>' for j, s in enumerate(t["ex_src"])) + '</div>'
              '<svg class="pipe" viewBox="0 0 120 80"><path d="M0 14 C50 14 50 40 100 40"/><path d="M0 40 L100 40"/><path d="M0 66 C50 66 50 40 100 40"/><circle r="3"><animateMotion dur="2.4s" repeatCount="indefinite" path="M0 14 C50 14 50 40 100 40"/></circle><circle r="3"><animateMotion dur="2.4s" begin="-.8s" repeatCount="indefinite" path="M0 40 L100 40"/></circle><circle r="3"><animateMotion dur="2.4s" begin="-1.6s" repeatCount="indefinite" path="M0 66 C50 66 50 40 100 40"/></circle></svg>'
              f'<div class="log"><b>{E(t["ex_log"])}</b><span class="count" data-to="1240">1.240</span><small>{E(t["ex_cases"])}</small></div>')
        elif k == "b":
            A('<div class="vars">' + "".join(f'<div class="vr" style="--w:{w}%;--j:{j}"><span>{E(n2)}</span><i></i></div>' for j, (n2, w) in enumerate(zip(t["var_names"], [100, 62, 24, 9]))) + '</div>')
        elif k == "c":
            A('<ul class="own">' + "".join(f'<li style="--j:{j}"><span>{E(a)}</span><i>{ic("arrow","glyph")}</i><b>{E(b)}</b></li>' for j, (a, b) in enumerate(t["own"])) + '</ul>')
        else:
            A(f'<div class="spark"><small>{E(t["dash_lbl"])}</small><svg viewBox="0 0 240 90" preserveAspectRatio="none"><defs><linearGradient id="sg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8b3dff" stop-opacity=".45"/><stop offset="1" stop-color="#8b3dff" stop-opacity="0"/></linearGradient></defs>'
              '<path class="sa" d="M0 60 L30 52 L60 58 L90 40 L120 46 L150 30 L180 38 L210 20 L240 24 L240 90 L0 90Z" fill="url(#sg)"/><path class="sl" pathLength="1" d="M0 60 L30 52 L60 58 L90 40 L120 46 L150 30 L180 38 L210 20 L240 24"/></svg><span class="live"><i></i>live</span></div>')
        A('</div></article>')
    A('</div></div></section>\n')

    # session + signals
    A('<section class="sec duo" id="handelen"><div class="wrap duo__g">')
    A(f'<article class="panel rv"><header><span class="panel__t">{ic("flag","ico")}{E(t["sess_t"])}</span><span class="tag">{E(t["sess_tag"])}</span></header>'
      f'<ul class="todo todo--big" id="todo2">' + "".join(f'<li style="--j:{j}"><span class="cb">{ic("check","glyph")}</span>{E(x)}</li>' for j, x in enumerate(t["todo"])) + '</ul>'
      f'<footer><h3>{E(t["two_h"])}</h3><p>{E(t["two_p"])}</p></footer></article>')
    A(f'<article class="panel rv"><header><span class="panel__t">{ic("bolt","ico")}{E(t["alerts_t"])}</span><span class="live"><i></i>live</span></header>'
      '<ul class="alerts" id="alerts">' + "".join(f'<li class="{c}"><b>{E(a)}</b><span>{E(b)}</span></li>' for a, b, c in t["alerts"]) + '</ul>'
      f'<footer><h3>{E(t["two2_h"])}</h3><p>{E(t["two2_p"])}</p></footer></article>')
    A('</div></section>\n')

    # pricing
    A('<section class="sec price" id="prijzen"><div class="wrap">'
      f'<div class="sec__h rv"><h2>{E(t["pr_h"])}</h2><p>{E(t["pr_p"])}</p></div><div class="pgrid">')
    for (n, tag, amt, per, one, sub, feats, b, href, hot) in t["plans"]:
        A(f'<article class="plan{" plan--hot" if hot else ""} rv"><div class="plan__glow" aria-hidden="true"></div>'
          f'<header><h3>{E(n)}</h3>' + (f'<span class="ptag">{E(tag)}</span>' if tag else '') + f'</header><p class="plan__for">{E(sub)}</p>'
          f'<p class="plan__amt">{E(amt)}<small>{E(per)}</small></p><p class="plan__one">{E(one)}</p>'
          '<ul>' + "".join(f'<li>{ic("check","glyph")}{E(f)}</li>' for f in feats) + '</ul>'
          f'<a class="btn {"btn--light" if hot else "btn--glass"}" href="{link(href)}">{E(b)}</a></article>')
    A('</div></div></section>\n')

    # faq
    A('<section class="sec faq"><div class="wrap wrap--s">'
      f'<div class="sec__h rv"><h2>{E(t["faq_h"])}</h2></div><div class="faql rv">' + "".join(
          f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in t["faq"]) + '</div></div></section>\n')

    # cta
    A('<section class="cta" id="cta"><div class="cta__bg" aria-hidden="true"></div><div class="wrap cta__in">'
      f'<img class="cta__mark rv" src="{imgs}neon-mark.webp" width="220" height="220" alt="" loading="lazy">'
      f'<h2 class="rv">{E(t["cta_h"])}</h2><p class="rv">{E(t["cta_p"])}</p>'
      f'<a class="btn btn--light btn--lg rv" href="{t["mail"]}">{E(t["cta_b"])} {ic("arrow","glyph")}</a></div></section>\n</main>\n')

    # footer
    cols = "".join(f'<div class="fcol"><h4>{E(h)}</h4><ul>' + "".join(
        f'<li><a href="{link(sl)}">{E(n)}</a></li>' for sl, n in items2) + '</ul></div>' for h, items2 in t["fcols"])
    A('<footer class="foot"><div class="wrap foot__top">'
      '<div class="foot__brand">'
      f'<img class="foot__logo" src="{imgs}neon-logo.webp" width="420" alt="processmining.nu" loading="lazy">'
      f'<p>{E(t["foot"])}</p>'
      f'<a class="foot__mail" href="mailto:info@processmining.nu">{ic("arrow","glyph")}info@processmining.nu</a>'
      f'<a class="btn btn--light btn--sm foot__cta" href="{t["mail"]}">{E(t["navcta"])}</a></div>'
      f'<nav class="foot__cols" aria-label="Footer">{cols}</nav></div>'
      f'<div class="wrap foot__legal"><span>{t["legal"]}</span>'
      f'<span class="foot__r"><a href="{link("privacy")}">Privacy</a><a href="{t["other"]}index.html" hreflang="{"en" if lang=="nl" else "nl"}">{t["other_l"]}</a></span></div>'
      '<div class="foot__wm" aria-hidden="true"><span>processmining.nu</span></div></footer>\n')
    A(f'<script>window.__PM={{items:{__import__("json").dumps([[i[0],i[2],i[3],i[4],i[5]] for i in items], ensure_ascii=False)},q:{__import__("json").dumps(t["demo_q"], ensure_ascii=False)}}};</script>\n')
    A(f'<script src="{js}" defer></script>\n</body>\n</html>\n')
    return "".join(h)


def main():
    os.makedirs(os.path.join(ROOT, "en"), exist_ok=True)
    for lang in ("nl", "en"):
        p = os.path.join(ROOT, T[lang]["dir"], "index.html")
        open(p, "w", encoding="utf-8").write(page(lang))
        print("wrote", os.path.relpath(p))


if __name__ == "__main__":
    main()


def write_src():
    """One-off: turn the draft into the homepage sources of the real site (_src/<lang>/index.html)."""
    import re, json
    global SRC
    SRC = True
    base = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_src")
    for lang in ("nl", "en"):
        t = T[lang]
        full = page(lang)
        main = re.search(r'<main id="main">\n(.*?)</main>', full, re.S).group(1)
        data = re.search(r'(<script>window\.__PM=.*?</script>)', full, re.S).group(1)
        meta = "<!--meta\ntitle: %s\ndesc: %s\n-->\n" % ({"nl": "Process mining als abonnement", "en": "Process mining as a subscription"}[lang], t["desc"])
        open(os.path.join(base, lang, "index.html"), "w", encoding="utf-8").write(meta + main.strip() + "\n" + data + "\n")
        print("wrote _src/%s/index.html" % lang)
