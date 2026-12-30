# Genera le pagine statiche di Backline Tales (IT + EN) da un'unica fonte.
# Uso: python3 build.py   (scrive i file .html accanto a questo script)
import os, html, hashlib

ROOT = os.path.dirname(os.path.abspath(__file__))
NOINDEX = True

def _v(rel):
    # versione del file nell'indirizzo, così il browser scarica sempre l'ultima
    return hashlib.sha256(open(os.path.join(ROOT, rel), 'rb').read()).hexdigest()[:10]  # metti False quando il sito è pronto per i motori di ricerca

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Libre+Caslon+Display&amp;family=Libre+Caslon+Text:ital,wght@0,400;0,700;1,400&amp;family=Jost:wght@400;500;600&amp;display=swap" rel="stylesheet">')

# Coppie di pagine equivalenti nelle due lingue
PAGES = {
    'home':    {'it': '/', 'en': '/en/'},
    'welcome': {'it': '/benvenute', 'en': '/en/welcome'},
    'about':   {'it': '/chi-sono', 'en': '/en/about'},
    'tools':   {'it': '/attrezzi', 'en': '/en/tools'},
    'paletta': {'it': '/storie/paletta-spezzata', 'en': '/en/stories/broken-headstock'},
    'scac': {'it': '/storie/salvando-una-scaccianuvole', 'en': '/en/stories/saving-a-scaccianuvole'},
}
FILES = {
    'home': {'it': 'index.html', 'en': 'en/index.html'},
    'welcome': {'it': 'benvenute.html', 'en': 'en/welcome.html'},
    'about': {'it': 'chi-sono.html', 'en': 'en/about.html'},
    'tools': {'it': 'attrezzi.html', 'en': 'en/tools.html'},
    'paletta': {'it': 'storie/paletta-spezzata.html', 'en': 'en/stories/broken-headstock.html'},
    'scac': {'it': 'storie/salvando-una-scaccianuvole.html', 'en': 'en/stories/saving-a-scaccianuvole.html'},
}

T = {
 'it': dict(stories='Storie', about='Chi sono', tools='Attrezzi', contact='Contatti', welcome='Benvenute', skip='Vai al contenuto',
            tagline='Riparazioni, modifiche e piccoli miracoli raccontati da dietro il palco.',
            footer='© 2026 Vincenzo Zingaro · Firenze', soon='In arrivo', badges='Da questa parte'),
 'en': dict(stories='Stories', about='About', tools='Tools', contact='Contact', welcome='Welcome', skip='Skip to content',
            tagline='Repairs, mods and small miracles, told from behind the stage.',
            footer='© 2026 Vincenzo Zingaro · Florence', soon='Coming soon', badges='On this side'),
}

# Sezioni pronte per essere online. Quello che è False resta qui come bozza ma non viene pubblicato.
READY = dict(tools=True, contacts=False, pass_photos=False, portrait=False)

BADGES = [
    ("Everyone’s Welcome", 'https://everyoneiswelcome.club/', '/assets/img/badges/everyone-is-welcome.svg'),
    ('Palestinian Youth Movement', 'https://www.palestinianyouthmovement.com/', '/assets/img/badges/palestinian-youth-movement.png'),
    ('Non Una Di Meno', 'https://nonunadimeno.wordpress.com/', '/assets/img/badges/non-una-di-meno.png'),
]

ONDA = '<svg class="onda" viewBox="0 0 300 16" aria-hidden="true"><path d="M4 10 Q 40 2 76 10 T 148 10 T 220 10 T 296 8" fill="none" stroke="#B4442F" stroke-width="5" stroke-linecap="round"/></svg>'

def page(key, lang, title, desc, body, og_image='/assets/img/icon-512.png', og_type='website'):
    t = T[lang]; p = PAGES[key]
    nav = lambda k, label, hash='': f'<a href="{PAGES[k][lang]}{hash}"{" aria-current=\"page\"" if k == key and not hash else ""}>{label}</a>'
    robots = '<meta name="robots" content="noindex">' if NOINDEX else ''
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
{robots}
<link rel="alternate" hreflang="it" href="https://backlinetales.org{p['it']}">
<link rel="alternate" hreflang="en" href="https://backlinetales.org{p['en']}">
<link rel="canonical" href="https://backlinetales.org{p[lang]}">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta name="theme-color" content="#FFC20E">
<meta property="og:site_name" content="Backline Tales">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="https://backlinetales.org{p[lang]}">
<meta property="og:type" content="{og_type}">
<meta property="og:image" content="https://backlinetales.org{og_image}">
<meta property="og:locale" content="{'it_IT' if lang == 'it' else 'en_GB'}">
<meta name="twitter:card" content="summary_large_image">
{FONTS}
<link rel="stylesheet" href="/assets/style.css?v={_v('assets/style.css')}">
</head>
<body>
<a class="skip" href="#contenuto">{t['skip']}</a>
<header class="wrap top">
<a class="logo" href="{PAGES['home'][lang]}">Backline <em>Tales</em></a>
<nav class="nav" aria-label="{'Menu principale' if lang=='it' else 'Main menu'}">
{nav('home', t['stories'])}
{nav('welcome', t['welcome'])}
{nav('about', t['about'])}
{nav('tools', t['tools']) if READY['tools'] else ''}
{nav('about', t['contact'], '#contatti') if READY['contacts'] else ''}
<span class="lang" role="group" aria-label="Lingua / Language"><a href="{p['it']}" hreflang="it" lang="it"{' aria-current="true"' if lang=='it' else ''}>IT</a><a href="{p['en']}" hreflang="en" lang="en"{' aria-current="true"' if lang=='en' else ''}>EN</a></span>
</nav>
</header>
<main id="contenuto">
{body}
</main>
<footer>
<div class="wrap">
<a class="logo" href="{PAGES['home'][lang]}">Backline <em>Tales</em></a>
<ul class="badges" aria-label="{t['badges']}">{''.join(f'<li><a href="{u}" target="_blank" rel="noopener"><img src="{img}" alt="{html.escape(n)}" height="40" loading="lazy"></a></li>' for n, u, img in BADGES)}</ul>
<small>{t['footer']}</small>
</div>
</footer>
<script src="/assets/site.js?v={_v('assets/site.js')}" defer></script>
</body>
</html>
'''

# --- Dati delle storie (una sola fonte per home e profilo) ---
STORIE = [
  dict(id='scac', tour='bb', artist='Bandabardò', tourname={'it':'Fandango Summer Tour 2025','en':'Fandango Summer Tour 2025'}, pass_='giallo',
       kind={'it':'Riparazioni · Video','en':'Repairs · Video'}, title={'it':'Salvando una Scaccianuvole','en':'Saving a Scaccianuvole'},
       dek={'it':'Il recupero post-tour dell’ammiraglia acustica di Andrea Orlandini (che fu di Erriquez): una tavola che cede e un Bridge Doctor.','en':'The post-tour recovery of Andrea Orlandini’s flagship acoustic (which once belonged to Erriquez): a sinking top and a Bridge Doctor.'},
       skills={'it':'liuteria, chitarre acustiche','en':'luthiery, acoustic guitars'}, published=True, cover='/assets/img/storie/scaccianuvole.jpg'),
  dict(id='paletta', tour='ar', artist='Arisa', tourname={'it':'Tour estivo 2026','en':'Summer tour 2026'}, pass_='',
       kind={'it':'Riparazioni','en':'Repairs'}, title={'it':'La paletta che si era spezzata','en':'The headstock that snapped'},
       dek={'it':'Una chitarra classica, una paletta in due pezzi e un po’ di pazienza per rimetterla insieme.','en':'A classical guitar, a headstock in two pieces and some patience to put it back together.'},
       skills={'it':'liuteria, incollaggi','en':'luthiery, glue repairs'}, published=False),
  dict(id='lauro', tour='al', artist='Achille Lauro', tourname={'it':'Palazzetti 2026','en':'Arena tour 2026'}, pass_='pist',
       kind={'it':'Diagnosi','en':'Troubleshooting'}, title={'it':'Il componente che non meritava fiducia','en':'The part that couldn’t be trusted'},
       dek={'it':'Un Audix T50K che si è rivelato inaffidabile, e come ne sono venuto a capo.','en':'An Audix T50K that proved unreliable, and how I sorted it out.'},
       skills={'it':'diagnosi di guasti','en':'troubleshooting'}, published=False),
  dict(id='contrabbasso', tour='bb', artist='Bandabardò', tourname={'it':'Fandango Tour 2025','en':'Fandango Tour 2025'}, pass_='giallo',
       kind={'it':'Riparazioni','en':'Repairs'}, title={'it':'Rimettere in voce un contrabbasso elettrico','en':'Bringing an electric upright bass back to life'},
       dek={'it':'[Cosa si era rotto e come l’hai riparato.]','en':'[What broke and how you fixed it.]'},
       skills={'it':'riparazione strumenti elettrificati','en':'electric instrument repair'}, published=False),
  dict(id='acustica', tour='bb', artist='Bandabardò', tourname={'it':'Fandango Tour 2025','en':'Fandango Tour 2025'}, pass_='giallo',
       kind={'it':'Modifiche','en':'Mods'}, title={'it':'Un’acustica, modificata','en':'An acoustic guitar, modified'},
       dek={'it':'Sullo stesso tour, dopo il contrabbasso: una modifica a una chitarra acustica.','en':'Same tour, after the bass: a mod on an acoustic guitar.'},
       skills={'it':'modifiche su chitarre','en':'guitar mods'}, published=False),
  dict(id='btron', tour='home', artist={'it':'Banco di casa','en':'Home bench'}, tourname={'it':'Behringer B-Tron III','en':'Behringer B-Tron III'}, pass_='',
       kind={'it':'Modifiche','en':'Mods'}, title={'it':'Il pedale che faceva «pop»','en':'The pedal that went “pop”'},
       dek={'it':'Via lo switch 3PDT, dentro un relay bypass e una pull-down da 220k.','en':'Out with the 3PDT, in with a relay bypass and a 220k pull-down.'},
       skills={'it':'elettronica dei pedali','en':'pedal electronics'}, published=False),
]
def L(v, lang): return v[lang] if isinstance(v, dict) else v

def card(s, lang):
    inner = (f'<span class="pass {s["pass_"]}"><b>{L(s["artist"],lang)}</b>{L(s["tourname"],lang)}</span>'
             f'<p class="kicker">{L(s["kind"],lang)}{"" if s["published"] else " · " + T[lang]["soon"]}</p>'
             f'<h3>{L(s["title"],lang)}</h3><p>{L(s["dek"],lang)}</p>')
    if s['published']:
        return f'<a class="card" href="{PAGES[s["id"]][lang]}">{inner}</a>'
    return f'<div class="card">{inner}</div>'

HEADSTOCK = '''<svg viewBox="0 0 400 320" aria-hidden="true" fill="none" stroke="#FBF7EC" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round">
<path d="M150 300 V200 Q150 180 140 170 L130 60 Q130 30 160 30 H240 Q270 30 270 60 L260 170 Q250 180 250 200 V300" fill="#FFC20E" stroke="#141414"/>
<rect x="165" y="60" width="22" height="80" rx="11" fill="#FBF7EC" stroke="#141414"/><rect x="213" y="60" width="22" height="80" rx="11" fill="#FBF7EC" stroke="#141414"/>
<circle cx="118" cy="80" r="10"/><circle cx="118" cy="115" r="10"/><circle cx="282" cy="80" r="10"/><circle cx="282" cy="115" r="10"/>
<path d="M140 165 l20 -8 l15 10 l18 -9 l17 9 l18 -8 l16 7" stroke="#141414"/>
<rect x="178" y="150" width="44" height="22" rx="6" transform="rotate(-14 200 161)" fill="#FBF7EC" stroke="#141414"/>
<path d="M193 158 v8 M200 156 v8 M207 154 v8" stroke="#141414" stroke-width="2" transform="rotate(-14 200 161)"/>
<path d="M60 60 l8 -8 M60 52 l8 8 M330 240 l10 -10 M330 230 l10 10" stroke="#FFC20E"/></svg>'''

def appeso(lang, colore, artist, tour, quante, img):
    return (f'<a class="appeso" href="{PAGES["about"][lang]}#tour"><span class="cordino" style="background:{colore}"></span><span class="clip"></span>'
            f'<span class="foto-pass"><!-- {img} -->{"Foto del pass" if lang=="it" else "Pass photo"}</span>'
            f'<span class="kicker">{artist}</span><span class="tour">{tour}</span><span class="quante">{quante}</span></a>')

def home_completa(lang):
    # Versione con hero, storie e collezione dei pass: si riattiva quando le storie sono pronte
    it = lang == 'it'
    cards =''.join(card(s, lang) for s in STORIE[1:])
    body = f'''<section class="wrap mast">
<h1>Backline <em class="tales">Tales</em></h1>
{ONDA}
<p class="dek">{T[lang]['tagline']}</p>
<div class="sticker" aria-hidden="true">{'Fresco di saldatura' if it else 'Freshly soldered'}</div>
</section>
<section class="wrap hero row">
<div class="illu">{HEADSTOCK}<span class="pass"><b>Arisa</b>{L(STORIE[0]['tourname'],lang)}</span></div>
<div>
<p class="kicker">{'Ultima storia · Riparazioni' if it else 'Latest story · Repairs'}</p>
<h2>{L(STORIE[0]['title'],lang)}</h2>
<p class="dek">{L(STORIE[0]['dek'],lang)}</p>
<p><a class="btn" href="{PAGES['paletta'][lang]}">{'Leggi la storia' if it else 'Read the story'} →</a></p>
</div>
</section>
<section class="wrap sezione">
<h2>{'Storie dalla strada' if it else 'Stories from the road'} <em>{'e qualcuna dal banco di casa' if it else 'and a few from the home bench'}</em></h2>
<div class="grid">{cards}</div>
</section>
<section class="wrap sezione">
<h2>{'La collezione dei pass' if it else 'The pass collection'} <em>{'ogni pass, una storia (o due)' if it else 'one pass, one story (or two)'}</em></h2>
<p>{'Da qui si entra nel backstage: scegli un tour e leggi cosa è successo.' if it else 'This is the way backstage: pick a tour and read what happened.'}</p>
<div class="collezione">
{appeso(lang,'#A8C686','Bandabardò','Fandango Tour 2025','2 storie →' if it else '2 stories →','assets/img/pass-bandabardo.jpg')}
{appeso(lang,'#0F5132','Achille Lauro',L(STORIE[1]['tourname'],lang),'1 storia →' if it else '1 story →','assets/img/pass-lauro.jpg')}
{appeso(lang,'#141414','Arisa',L(STORIE[0]['tourname'],lang),'1 storia →' if it else '1 story →','assets/img/pass-arisa.jpg')}
</div>
</section>
<section class="fascia">
<div class="wrap row">
<div class="ritratto"><!-- assets/img/andrea.jpg -->{'Foto' if it else 'Photo'}</div>
<div>
<h2>{'Ciao, sono Vincenzo.' if it else 'Hi, I’m Vincenzo.'}</h2>
<p>{'Faccio il backliner: accordo, sistemo, ripristino e, quando serve, invento. Qui racconto cosa succede agli strumenti quando sono in viaggio, e metto a disposizione quello che ho costruito per lavorare meglio.' if it else 'I’m a backliner: I tune, fix, restore and, when needed, invent. Here I tell what happens to instruments on the road, and I share what I’ve built to do the job better.'}</p>
<div class="bottoni"><a class="btn" href="{PAGES['about'][lang]}">{'Il mio profilo' if it else 'About me'}</a><a class="btn ghost" href="{PAGES['tools'][lang]}">{'Strumenti per le colleghe' if it else 'Tools for colleagues'}</a></div>
</div>
</div>
</section>'''
    return page('home', lang, 'Backline Tales', T[lang]['tagline'], body)

def paletta(lang):
    it = lang == 'it'
    s = STORIE[0]
    rows = [('Strumento','Instrument','Chitarra classica','Classical guitar'),('Problema','Problem','Paletta spezzata','Snapped headstock'),
            ('Intervento','Repair','Reincollaggio','Glue repair'),('Tempo','Time','[da completare]','[to be completed]'),('Esito','Outcome','[da completare]','[to be completed]')]
    tbody = ''.join(f'<tr><th scope="row">{a if it else b}</th><td>{c if it else d}</td></tr>' for a,b,c,d in rows)
    altre = ''.join(f'<div><small>{L(x["artist"],lang)} · {L(x["tourname"],lang)}</small><span style="font-family:var(--display);font-size:24px">{L(x["title"],lang)}</span></div>' for x in STORIE[1:4])
    body = f'''<article>
<div class="art-head">
<p class="kicker">{'Riparazioni · Liuteria' if it else 'Repairs · Luthiery'}</p>
<h1>{'La paletta che si era <em>spezzata</em>' if it else 'The headstock that <em>snapped</em>'}</h1>
{ONDA}
<p class="dek">{L(s['dek'],lang)}</p>
<p class="meta">{'di' if it else 'by'} Vincenzo Zingaro · [{'data' if it else 'date'}]</p>
</div>
<div class="wrap foto-duo">
<figure><div class="foto"><!-- assets/img/paletta-prima.jpg -->{'Foto: prima' if it else 'Photo: before'}</div><figcaption><strong>{'Prima.' if it else 'Before.'}</strong> [{'Didascalia' if it else 'Caption'}]</figcaption></figure>
<figure><div class="foto verde"><!-- assets/img/paletta-dopo.jpg -->{'Foto: dopo' if it else 'Photo: after'}</div><figcaption><strong>{'Dopo.' if it else 'After.'}</strong> [{'Didascalia' if it else 'Caption'}]</figcaption></figure>
</div>
<div class="wrap art-body">
<div class="testo">
<p>{'Durante il tour estivo di Arisa, nel 2026, mi è arrivata tra le mani una chitarra classica con la paletta spezzata. [Racconta qui come è successo e quanto tempo avevi.]' if it else 'During Arisa’s 2026 summer tour, a classical guitar with a snapped headstock landed on my bench. [Tell here how it happened and how much time you had.]'}</p>
<h2>{'Leggere la frattura' if it else 'Reading the break'}</h2>
<p>{'[Com’era la rottura, perché si poteva incollare, cosa hai controllato prima di decidere.]' if it else '[What the break looked like, why it could be glued, what you checked before deciding.]'}</p>
<div class="nota"><p class="kicker">{'Nota dal banco' if it else 'Bench note'}</p><p>{'[Un consiglio pratico: la colla, il morsetto, il tempo di asciugatura.]' if it else '[A practical tip: the glue, the clamp, the drying time.]'}</p></div>
<h2>{'Incollare, aspettare, riaccordare' if it else 'Glue, wait, retune'}</h2>
<p>{'[Il procedimento, passo per passo, e com’è andata sul palco.]' if it else '[The process, step by step, and how it went on stage.]'}</p>
<!-- Video: sostituisci VIDEO_ID con l'ID del video YouTube e togli i commenti
<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/VIDEO_ID" title="Video" allowfullscreen loading="lazy"></iframe></div> -->
<p class="fine" aria-hidden="true">✻ ✻ ✻</p>
</div>
<aside class="lato">
<div class="pass-art"><span class="cordino"></span><span class="clip"></span><span class="foto-pass"><!-- assets/img/pass-arisa.jpg -->{'Foto del pass' if it else 'Pass photo'}</span>
<p class="kicker" style="margin-top:18px;font-size:12px">Arisa</p><p style="margin:2px 0 0;font-style:italic;font-size:18px">{L(s['tourname'],lang)}</p>
<a href="{PAGES['about'][lang]}#tour" style="font-family:var(--sans);font-size:14px">{'Altre storie da questo tour →' if it else 'More stories from this tour →'}</a></div>
<div><p class="kicker" style="font-size:13px;margin-bottom:12px">{'In breve' if it else 'At a glance'}</p>
<table class="t"><thead><tr><th scope="col" style="width:40%">{'Voce' if it else 'Item'}</th><th scope="col" style="width:60%">{'Dettaglio' if it else 'Detail'}</th></tr></thead><tbody>{tbody}</tbody></table></div>
<p>{''.join(f'<span class="tag">{x}</span>' for x in (['liuteria','chitarra classica','incollaggi'] if it else ['luthiery','classical guitar','glue repairs']))}</p>
</aside>
</div>
</article>
<section class="fascia"><div class="wrap"><h2 style="font-size:36px">{'Altre storie dalla strada' if it else 'More stories from the road'}</h2><div class="altre">{altre}</div></div></section>'''
    return page('paletta', lang, f"{L(s['title'],lang)} — Backline Tales", L(s['dek'],lang), body)

def about_completa(lang):
    # Versione con pass filtrabili, "Come lavoro" e contatti: si riattiva quando i contenuti sono pronti
    it = lang == 'it'
    tours =[('tutti', 'Tutti' if it else 'All', 'i tour' if it else 'tours', '', False),
             ('bb','Bandabardò','Fandango Tour 2025','giallo', True),
             ('al','Achille Lauro',L(STORIE[1]['tourname'],lang),'pist', True),
             ('ar','Arisa',L(STORIE[0]['tourname'],lang),'oro', True),
             ('home','Banco di casa' if it else 'Home bench','fuori tour' if it else 'off tour','', False)]
    def n(t): c = len(STORIE) if t=='tutti' else sum(1 for s in STORIE if s['tour']==t); return f'{c} {"storia" if c==1 else "storie"}' if it else f'{c} {"story" if c==1 else "stories"}'
    btns = ''.join(f'<button type="button" class="passbtn {c}" data-valore="{k}" aria-pressed="{"true" if k=="tutti" else "false"}">'
                   + (f'<span class="foto-pass"><!-- assets/img/pass-{k}.jpg -->{"Foto del pass" if it else "Pass photo"}</span>' if foto else '<span aria-hidden="true" style="display:block;width:28px;height:6px;margin:0 auto 8px;border-radius:3px;background:#141414"></span>')
                   + f'<b>{a}</b><i>{tn}</i><small>{n(k)}</small></button>' for k,a,tn,c,foto in tours)
    storie = ''.join((f'<a href="{PAGES[s["id"]][lang]}"' if s['published'] else '<a') + f' data-cat="{s["tour"]}"><p class="kicker" style="font-size:12px">{L(s["artist"],lang)} · {L(s["tourname"],lang)}</p><h3>{L(s["title"],lang)}</h3><p>{"Cosa racconta di me" if it else "What it says about me"}: <strong>{L(s["skills"],lang)}</strong>{"" if s["published"] else " · " + T[lang]["soon"]}</p></a>' for s in STORIE)
    chips = (['Liuteria e incollaggi','Riparazione strumenti elettrificati','Modifiche su chitarre','Diagnosi di guasti','Elettronica dei pedali','Logistica backline','Strumenti digitali per il palco'] if it else
             ['Luthiery and glue repairs','Electric instrument repair','Guitar mods','Troubleshooting','Pedal electronics','Backline logistics','Digital stage tools'])
    body = f'''<section class="wrap profilo row">
<div class="foto-tonda"><div class="ritratto"><!-- assets/img/andrea.jpg -->{'Ritratto' if it else 'Portrait'}</div><span class="badge">{'Saldatore sempre in borsa' if it else 'Soldering iron always packed'}</span></div>
<div>
<p class="kicker">{'Chi sono' if it else 'About'}</p>
<h1>Vincenzo <em>Zingaro</em></h1>
<p class="dek">{'Backliner. Il curriculum, qui, si legge per storie.' if it else 'Backliner. Here, the CV reads as stories.'}</p>
<p style="font-size:19px;max-width:600px">{'[Due o tre frasi su di te: da quanto lavori in tour, cosa ti piace aggiustare, cosa ti chiedono più spesso. Base a Firenze, disponibile in Italia e all’estero.]' if it else '[Two or three sentences about you: how long you have toured, what you love fixing, what people ask you most. Based in Florence, available in Italy and abroad.]'}</p>
<div class="bottoni"><a class="btn" href="#contatti">{'Scrivimi' if it else 'Get in touch'}</a><a class="btn ghost" href="#contatti">{'CV in PDF' if it else 'CV (PDF)'}</a></div>
</div>
</section>
<section id="tour" class="scura tour-sez">
<div class="wrap">
<h2>{'I tour, attraverso le storie' if it else 'The tours, through the stories'}</h2>
<p class="dek" style="font-size:19px">{'Ognuno di questi è un pass vero. Sceglilo per vedere cosa è successo su quel tour.' if it else 'Each of these is a real pass. Pick one to see what happened on that tour.'}</p>
<div class="passbtns" role="group" aria-label="{'Filtra per tour' if it else 'Filter by tour'}" data-filtro="storie-tour">{btns}</div>
<div class="storie-filtrate" id="storie-tour">{storie}</div>
</div>
</section>
<section class="wrap row" style="padding-top:64px;padding-bottom:64px">
<div style="flex:3 1 480px"><h2 style="font-size:42px">{'Cosa so fare' if it else 'What I do'} <em style="font-size:24px">{'(e dove l’ho fatto)' if it else '(and where I did it)'}</em></h2>
<ul class="chips">{''.join(f'<li>{c}</li>' for c in chips)}</ul></div>
<div class="come" style="flex:2 1 340px"><h2>{'Come lavoro' if it else 'How I work'}</h2>
<p><strong>{'Uno.' if it else 'One.'}</strong> [{'Prima guardo, fotografo, poi smonto.' if it else 'First I look and photograph, then I take apart.'}]</p>
<p><strong>{'Due.' if it else 'Two.'}</strong> [{'Il rumore è un guasto, anche quando nessuno lo sente.' if it else 'Noise is a fault, even when nobody hears it.'}]</p>
<p><strong>{'Tre.' if it else 'Three.'}</strong> [{'Quello che costruisco lo condivido.' if it else 'What I build, I share.'}]</p></div>
</section>
<section id="contatti" class="fascia">
<div class="wrap row" style="justify-content:space-between">
<h2 style="font-size:48px">{'Hai un tour in partenza? <em>Parliamone.</em>' if it else 'Got a tour coming up? <em>Let’s talk.</em>'}</h2>
<p style="font-family:var(--sans);font-size:17px;flex:0 1 auto">[email@backlinetales.org]<br>[{'Telefono' if it else 'Phone'}] · [Instagram] · [LinkedIn]</p>
</div>
</section>'''
    return page('about', lang, ('Chi sono' if it else 'About') + ' — Backline Tales', 'Vincenzo Zingaro, backliner: il curriculum raccontato per storie.' if it else 'Vincenzo Zingaro, backliner: a CV told through stories.', body)

ATTREZZI = [dict(
  id='rientro', img={'it': '/assets/img/attrezzi/rientro-materiali-it.jpg', 'en': '/assets/img/attrezzi/rientro-materiali-en.jpg'},
  url={'it': '/attrezzi/rientro-materiali', 'en': '/en/tools/gear-return-list'},
  xlsx={'it': '/assets/download/rientro-materiali-modello.xlsx', 'en': '/assets/download/gear-return-list-template.xlsx'},
  tipo={'it': 'Strumento web + modello Excel', 'en': 'Web tool + Excel template'},
  titolo={'it': 'Rientro materiali', 'en': 'Gear return list'},
  desc={'it': 'Fine lavoro, palco da smontare, e mille pezzi che devono tornare ognuno al suo posto: al service, al noleggio, alla produzione, alla batterista. Qui elenchi ogni pezzo, gli dai una destinazione colorata e lo spunti quando è tornato a casa.',
        'en': 'End of the job, a stage to strike, and a thousand pieces that each need to go back where they belong: to the audio vendor, the rental, production, the drummer. Here you list every item, give it a colour-coded destination and tick it off once it is home.'},
  punti={'it': ['destinazioni colorate e reparti (backline, batteria, monitor, F.O.H.);',
                'una colonna «Da verificare» per i pezzi orfani e i dubbi;',
                'riepilogo per destinazione, esportazione in CSV e stampa;',
                'in italiano e in inglese; i dati restano solo nel tuo browser.'],
         'en': ['colour-coded destinations and departments (backline, drums, monitors, FOH);',
                'a “To check” column for orphaned items and doubts;',
                'a summary per destination, CSV export and printing;',
                'in English and Italian; your data stays in your browser only.']},
  xlsx_nota={'it': 'Preferisci un foglio di calcolo? Il modello Excel fa le stesse cose, con riepilogo automatico, e si apre anche in Google Sheets.',
             'en': 'Prefer a spreadsheet? The Excel template does the same, with an automatic summary, and also opens in Google Sheets.'},
)]

def tools(lang):
    it = lang == 'it'
    def voce(i, a):
        return f'''<article class="attrezzo">
<a class="att-img" href="{a['url'][lang]}"><img src="{a['img'][lang]}" alt="{'Anteprima dello strumento' if it else 'Preview of the tool'} {a['titolo'][lang]}" width="1200" height="760" loading="lazy"></a>
<div class="att-testo"><p class="kicker" style="font-size:12px">{i+1:02d} · {a['tipo'][lang]}</p>
<h2>{a['titolo'][lang]}</h2>
<p>{a['desc'][lang]}</p>
<ul class="elenco">{''.join(f'<li>{x}</li>' for x in a['punti'][lang])}</ul>
<div class="bottoni"><a class="btn" href="{a['url'][lang]}">{'Apri lo strumento' if it else 'Open the tool'} →</a><a class="btn ghost" href="{a['xlsx'][lang]}" download>{'Scarica il modello Excel' if it else 'Download the Excel template'}</a></div>
<p class="nota-xlsx">{a['xlsx_nota'][lang]}</p></div>
</article>'''
    body = f'''<div class="wrap">
<section class="att-hero">
<p class="kicker">{'Per le colleghe · prendete pure' if it else 'For fellow techs · help yourselves'}</p>
<h1>{'Cassetta degli <em>attrezzi</em>' if it else 'The <em>toolbox</em>'}</h1>
<p style="font-size:20px;max-width:640px;margin:18px 0 0">{'Strumenti nati per risolvere problemi veri durante il tour. Prendi, usa, adatta: gratis, a patto di riconoscere chi ha fatto cosa.' if it else 'Tools born from real problems on tour. Take them, use them, adapt them: free, as long as you credit who made what.'}</p>
</section>
<div class="attrezzi">{''.join(voce(i, a) for i, a in enumerate(ATTREZZI))}</div>
</div>'''
    return page('tools', lang, ('Cassetta degli attrezzi' if it else 'Toolbox') + ' — Backline Tales', 'Strumenti per backliner e tecnici di tour: gratis, da usare e adattare.' if it else 'Tools for backline and touring techs: free to use and adapt.', body, og_image=ATTREZZI[0]['img'][lang])


def condividi(lang, path, titolo, teaser=None):
    from urllib.parse import quote
    it = lang == 'it'
    url = 'https://backlinetales.org' + path
    u, t = quote(url, safe=''), quote(titolo + ' — Backline Tales', safe='')
    links = [('WhatsApp', f'https://wa.me/?text={t}%20{u}'), ('Telegram', f'https://t.me/share/url?url={u}&text={t}'),
             ('Facebook', f'https://www.facebook.com/sharer/sharer.php?u={u}'), ('Bluesky', f'https://bsky.app/intent/compose?text={t}%20{u}'),
             ('Email', f'mailto:?subject={t}&body={u}')]
    msg_ig = ('Link copiato! Su Instagram incollalo in una storia (sticker “Link”) o in un messaggio.' if it else 'Link copied! On Instagram, paste it into a story (“Link” sticker) or a message.')
    return (f'<div class="condividi" data-url="{url}" data-title="{html.escape(titolo)}" data-ig="{html.escape(msg_ig)}" data-ok="{"Link copiato!" if it else "Link copied!"}">'
            f'<p class="kicker" style="font-size:13px;margin:0 0 10px">{"Condividi la storia" if it else "Share the story"}</p><div class="tasti">'
            f'<button type="button" class="btn" data-azione="ig">Instagram</button>'
            + ''.join(f'<a class="btn ghost" href="{h}" target="_blank" rel="noopener">{n}</a>' for n, h in links) +
            f'<button type="button" class="btn ghost" data-azione="copia">{"Copia link" if it else "Copy link"}</button>'
            f'<button type="button" class="btn ghost" data-azione="nativa" hidden>{"Altro…" if it else "More…"}</button></div>'
            f'<p class="esito" role="status" aria-live="polite"></p>'
            + (f'<div class="teaser"><p><strong>{"Il teaser verticale (1 minuto)" if it else "The vertical teaser (1 minute)"}</strong>: '
               f'{"dal telefono puoi condividerlo direttamente come storia, reel o post." if it else "from your phone you can share it straight as a story, reel or post."}</p>'
               f'<div class="tasti"><button type="button" class="btn" data-azione="file" data-file="{teaser}" hidden>{"Condividi il teaser" if it else "Share the teaser"}</button>'
               f'<a class="btn ghost" href="{teaser}" download>{"Scarica il teaser" if it else "Download the teaser"}</a></div></div>' if teaser else '')
            + '</div>')

# --- Prima storia: Salvando una Scaccianuvole ---
# Video: quando è online, metti qui l'indirizzo per incorporarlo (YouTube nocookie, Vimeo, Internet Archive...)
VIDEO_SCAC = {'it': '/video/scaccianuvole/it/index.m3u8', 'en': '/video/scaccianuvole/en/index.m3u8'}

SCAC = {
 'it': dict(kicker='Riparazioni · Bandabardò', title='Salvando una <em>Scaccianuvole</em>', plain='Salvando una Scaccianuvole',
   dek='Il recupero post-tour dell’ammiraglia acustica di Andrea Orlandini (che fu di Erriquez).',
   meta='di Vincenzo Zingaro · intervento di gennaio 2026',
   alt='La Martin JC-16RGTE vista dall’alto: tavola, buca e ponte',
   video_t='Il video', video_note='Voce e sottotitoli in italiano. Otto minuti, con attrezzi, misure e passaggi in ordine.',
   desc_t='Di cosa parla',
   desc=['Questa Martin ha cantato amore alle persiane, alle piazze e ai cuori di migliaia di persone tra le mani di Enrico Greppi, il “nostro” Erriquez. Ma se nulla si crea né si distrugge, solo si trasforma, lei è solo passata al lato “stonesiano” della forza: ora suona nelle mani di Orla, Andrea Orlandini. Dopo l’estate 2025 la tavola si era deformata: sotto la tensione delle corde, il ponte stava sprofondando.',
         'Nel gennaio 2026 l’ho curata senza aprire la cassa: un foro nel ponte, un sostegno montato all’interno (il <a href="https://www.jldguitar.net/warped_tops/fixtop.html" rel="noopener">JLD Bridge Doctor</a>) e una regolazione a piccoli passi.'],
   short='In breve', rows=[('Strumento','Martin JC-16RGTE, 2007. Tavola in abete Sitka, fasce e fondo in palissandro indiano'),('Problema','Tavola deformata, ponte che sprofonda'),('Intervento','Installazione di un JLD Bridge Doctor'),('Riposo','Uno o due giorni senza corde'),('Esito','Tavola molto più in piano, ponte sostenuto dall’interno')],
   tags=['liuteria','chitarre acustiche','Bridge Doctor'], device=('Il dispositivo','<a href="https://www.jldguitar.net/warped_tops/fixtop.html" rel="noopener">JLD Bridge Doctor</a>: sito del produttore.','Dove acquistarlo in Europa? Sembra disponibile da <a href="https://maderasbarber.com/it/ponticello-sellette-e-cordali/8524-jld-bridge-doctor-bd-1p.html" rel="noopener">Maderas Barber</a> (Spagna). Se ne trovano anche versioni artigianali su eBay e altrove, ma non ne ho esperienza diretta e non me la sento né di suggerirne né di scoraggiarne l’utilizzo.','Non sono in alcun modo affiliato a questi siti: nessuna commissione, nessun codice sconto.'), music='Musica: “Driving On Country Roads” di Dagored (freetouse.com).', tour='Fandango Summer Tour 2025', more='Torna alle storie'),
 'en': dict(kicker='Repairs · Bandabardò', title='Saving a <em>Scaccianuvole</em>', plain='Saving a Scaccianuvole',
   dek='The post-tour recovery of Andrea Orlandini’s flagship acoustic (which once belonged to Erriquez).',
   meta='by Vincenzo Zingaro · repair from January 2026',
   alt='The Martin JC-16RGTE seen from above: top, soundhole and bridge',
   video_t='The video', video_note='English voiceover and subtitles. Eight minutes, with tools, measurements and steps in order.',
   desc_t='What it is about',
   desc=['This Martin sang love to window shutters, to town squares and to the hearts of thousands of people in the hands of Enrico Greppi, “our” Erriquez. But if nothing is created or destroyed, only transformed, she has simply crossed over to the “Stonesian” side of the Force: now she plays in the hands of Orla, Andrea Orlandini. After the summer of 2025 its top had warped: under the tension of the strings, the bridge was sinking.',
         'In January 2026 I treated it without opening the body: a hole in the bridge, a support fitted inside (the <a href="https://www.jldguitar.net/warped_tops/fixtop.html" rel="noopener">JLD Bridge Doctor</a>) and a gradual adjustment.'],
   short='In short', rows=[('Instrument','Martin JC-16RGTE, 2007. Sitka spruce top, East Indian rosewood back and sides'),('Problem','Warped top, sinking bridge'),('Repair','JLD Bridge Doctor installed'),('Rest','One or two days without strings'),('Result','A much flatter top, a bridge supported from inside')],
   tags=['luthiery','acoustic guitars','Bridge Doctor'], device=('The device','<a href="https://www.jldguitar.net/warped_tops/fixtop.html" rel="noopener">JLD Bridge Doctor</a>: the maker’s website.','Where to buy it in Europe? It seems to be available from <a href="https://maderasbarber.com/it/ponticello-sellette-e-cordali/8524-jld-bridge-doctor-bd-1p.html" rel="noopener">Maderas Barber</a> (Spain). You can also find handmade versions on eBay and elsewhere, but I have no direct experience with them and I would rather neither recommend nor discourage them.','I am not affiliated with these sites in any way: no commission, no discount code.'), music='Music: “Driving On Country Roads” by Dagored (freetouse.com).', tour='Fandango Summer Tour 2025', more='Back to the stories'),
}

def scaccianuvole(lang):
    c = SCAC[lang]
    v = VIDEO_SCAC[lang]
    video = (f'<h2>{c["video_t"]}</h2><div class="video"><video controls playsinline preload="none" poster="/assets/img/storie/scaccianuvole-poster-{lang}.jpg" data-hls="{v}" title="{c["plain"]}"></video></div><p class="nota-video">{c["video_note"]} {c["music"]}</p>'
             '<script src="/assets/hls.min.js" defer></script>'
             '<script>addEventListener("DOMContentLoaded",function(){document.querySelectorAll("video[data-hls]").forEach(function(v){var u=v.dataset.hls;if(v.canPlayType("application/vnd.apple.mpegurl")){v.src=u}else if(window.Hls&&Hls.isSupported()){var h=new Hls();h.loadSource(u);h.attachMedia(v)}})})</script>') if v else ''
    rows = ''.join(f'<tr><th scope="row">{k}</th><td>{val}</td></tr>' for k, val in c['rows'])
    body = f'''<article>
<div class="art-head">
<p class="kicker">{c['kicker']}</p>
<h1>{c['title']}</h1>
{ONDA}
<p class="dek">{c['dek']}</p>
<p class="meta">{c['meta']}</p>
</div>
<div class="wrap"><figure class="copertina"><img src="/assets/img/storie/scaccianuvole.jpg" alt="{c['alt']}" width="900" height="858"></figure></div>
<div class="wrap art-body">
<div class="testo">
<h2 style="margin-top:0">{c['desc_t']}</h2>
{''.join(f'<p>{p}</p>' for p in c['desc'])}
{video}
{condividi(lang, PAGES['scac'][lang], c['plain'], f'/video/scaccianuvole/teaser-{lang}.mp4')}
<p class="fine" aria-hidden="true">✻ ✻ ✻</p>
<p><a class="btn ghost" href="{PAGES['home'][lang]}">← {c['more']}</a></p>
</div>
<aside class="lato">
<div class="pass-art"><span class="cordino" style="background:#A8C686"></span><span class="clip"></span><span class="foto-pass"><img src="/assets/img/pass/bandabardo-fandango-2025.jpg" alt="Pass Bandabardò, {c['tour']}"></span>
<p class="kicker" style="margin-top:18px;font-size:12px">Bandabardò</p><p style="margin:2px 0 0;font-style:italic;font-size:18px">{c['tour']}</p></div>
<div><p class="kicker" style="font-size:13px;margin-bottom:12px">{c['short']}</p>
<table class="t"><thead><tr><th scope="col" style="width:38%">{'Voce' if lang=='it' else 'Item'}</th><th scope="col" style="width:62%">{'Dettaglio' if lang=='it' else 'Detail'}</th></tr></thead><tbody>{rows}</tbody></table></div>
<div class="dispositivo"><p class="kicker" style="font-size:13px;margin:0 0 10px">{c['device'][0]}</p><p>{c['device'][1]}</p><p>{c['device'][2]}</p><p class="nota-aff">{c["device"][3]}</p></div>
<p>{''.join(f'<span class="tag">{t}</span>' for t in c['tags'])}</p>
</aside>
</div>
</article>'''
    return page('scac', lang, f"{c['plain']} — Backline Tales", c['dek'], body, og_image=f'/assets/img/storie/scaccianuvole-poster-{lang}.jpg', og_type='article')


# --- Versioni attuali: solo ciò che è pronto ---

def home(lang):
    it = lang == 'it'
    pronte = [s for s in STORIE if s['published']]
    if pronte:
        h = pronte[0]
        storie = (f'<div class="hero row"><a class="foto-hero" href="{PAGES[h["id"]][lang]}"><img src="{h["cover"]}" alt="" width="900" height="858"><span class="pass {h["pass_"]}"><b>{L(h["artist"],lang)}</b>{L(h["tourname"],lang)}</span></a>'
                  f'<div><p class="kicker">{"Ultima storia" if it else "Latest story"} · {L(h["kind"],lang)}</p><h2><a href="{PAGES[h["id"]][lang]}" style="text-decoration:none">{L(h["title"],lang)}</a></h2><p class="dek">{L(h["dek"],lang)}</p>'
                  f'<p><a class="btn" href="{PAGES[h["id"]][lang]}">{"Leggi la storia" if it else "Read the story"} →</a></p></div></div>')
        if pronte[1:]:
            storie += f'<div class="grid">{"".join(card(s, lang) for s in pronte[1:])}</div>'
    else:
        storie = f'<p class="attesa">{"Le prime storie sono in preparazione. Torna a trovarmi presto." if it else "The first stories are on their way. Come back soon."}</p>'
    tools_btn = f'<a class="btn ghost" href="{PAGES["tools"][lang]}">{"Strumenti per le colleghe" if it else "Tools for fellow techs"}</a>' if READY['tools'] else ''
    body = f'''<section class="wrap mast">
<h1>Backline <em class="tales">Tales</em></h1>
{ONDA}
<p class="dek">{T[lang]['tagline']}</p>
<div class="sticker" aria-hidden="true">{'Fresco di saldatura' if it else 'Freshly soldered'}</div>
<p class="inizia"><a href="{PAGES['welcome'][lang]}">{'Nuova da queste parti? Inizia da qui' if it else 'New around here? Start here'} →</a></p>
</section>
<section class="wrap sezione">
<h2>{'Storie dalla strada' if it else 'Stories from the road'} <em>{'e qualcuna dal banco di casa' if it else 'and a few from the home bench'}</em></h2>
{storie}
</section>
<section class="wrap sezione">
<h2>{'La collezione dei pass' if it else 'The pass collection'} <em>{'ogni pass, una storia (o due)' if it else 'one pass, one story (or two)'}</em></h2>
<p>{'Ogni pass apre il backstage del suo tour. Gli altri arriveranno insieme alle loro storie.' if it else 'Each pass opens the backstage of its tour. The others will arrive with their stories.'}</p>
<div class="collezione"><a class="appeso" href="{PAGES['scac'][lang]}"><span class="cordino" style="background:#A8C686"></span><span class="clip"></span><span class="foto-pass"><img src="/assets/img/pass/bandabardo-fandango-2025.jpg" alt="Pass Bandabardò, Fandango Summer Tour 2025"></span><span class="kicker">Bandabardò</span><span class="tour">Fandango Summer Tour 2025</span><span class="quante">{'1 storia' if it else '1 story'} →</span></a>{''.join(f'<span class="appeso" aria-hidden="true"><span class="cordino" style="background:{c}"></span><span class="clip"></span><span class="foto-pass"></span></span>' for c in ('#0F5132','#141414'))}</div>
</section>
<section class="fascia">
<div class="wrap">
<h2>{'Ciao, sono Vincenzo.' if it else 'Hi, I’m Vincenzo.'}</h2>
<p>{'Faccio il backliner: accordo, sistemo, ripristino e, quando serve, invento. Qui raccolgo quello che succede agli strumenti quando sono in viaggio, e quello che succede a me mentre faccio questo lavoro meraviglioso.' if it else 'I’m a backliner: I tune, fix, restore and, when needed, invent. Here I collect what happens to instruments on the road, and what happens to me while doing this wonderful job.'}</p>
<div class="bottoni"><a class="btn" href="{PAGES['welcome'][lang]}">{'Perché questo blog' if it else 'Why this blog'}</a><a class="btn ghost" href="{PAGES['about'][lang]}">{'Chi sono' if it else 'About me'}</a>{tools_btn}</div>
</div>
</section>'''
    return page('home', lang, 'Backline Tales', T[lang]['tagline'], body)

def welcome(lang):
    it = lang == 'it'
    if it:
        kicker = 'Questa home non è un albergo (ma si entra senza bussare)'
        testo = '''<p>Partiamo dalle cose ovvie, che sono sempre le più sottovalutate: là fuori, sui palchi d’Europa, d’Italia e del mondo, ci sono colleghe infinitamente più esperte e geniali di me. Gente che risolve con un cacciavite e un pezzo di nastro americano problemi che io affronterei con un trattato in tre volumi. Quindi no: qui non si insegna niente a nessuna. Niente cattedre, niente lavagne, niente «best practice» calate dall’alto come le tavole della legge.</p>
<p>Questo posto è un <strong>raccoglitore aperto</strong>, un po’ diario di bordo e un po’ workcase: ci finisce dentro quello che mi capita facendo il mestiere più bello del mondo (sì, lo penso davvero, anche alle 4:00 di notte durante il carico). Serve soprattutto a me, per quando la memoria comincerà a perdere colpi: saprò di poter tornare qui e regalarmi un «wow!» per tutto quello che ho avuto la fortuna di vivere e condividere. Come una madeleine proustiana, ma al gusto di flussante e di nastro gaffer. (Brrr…)</p>
<p>Vorrei che questo posto diventasse anche un modo per darci una mano: confrontarci, scambiarci idee, progetti e visioni, emanciparci un po’ da sole e ricavarne tutte qualcosa di buono. Un luogo sicuro, che di questi tempi non è poco.</p>'''
        intro = 'Ho provato a renderlo un posto inclusivo e allergico ai soldi. Da qui, il regolamento di condominio:'
        regole = ['<strong>Usiamo preferibilmente il femminile sovraesteso.</strong> Non il maschile «universale», non lo schwa: il femminile, per tutte. Ci si abitua in fretta, ed è comodissimo.',
                  '<strong>Qui non si vende niente.</strong> Niente Patreon, niente abbonamenti, niente newsletter, niente email promozionali che ti inseguono come i volantini della pizzeria. Mai.',
                  '<strong>Quello che trovi, prendilo.</strong> Puoi usarlo liberamente, a una sola condizione: riconoscere chi ha fatto cosa. Gratis, sì; anonimo, no.']
        chiusa = 'E per finire, ma non per importanza: qui dentro fascismo, discriminazione, prevaricazione, opportunismo e ghettizzazione non sono opinioni da rispettare. Sono roba da combattere, senza esitazioni e senza «però».'
        firma = '— Vincenzo, da lato palco'
    else:
        kicker = 'This home is not a hotel (but no need to knock)'
        testo = '''<p>Let’s start with the obvious, which is always the most underrated: out there, on stages across Europe, Italy and the world, there are colleagues infinitely more skilled and brilliant than me. People who fix with a screwdriver and a strip of gaffer tape what I would tackle with a three-volume treatise. So no: nobody is teaching anybody anything here. No lecterns, no blackboards, no “best practices” handed down like stone tablets.</p>
<p>This place is an <strong>open binder</strong>, part logbook and part workcase: in goes whatever happens to me while doing the best job in the world (yes, I mean it, even at 4:00 a.m. during load-out). It is mostly for me, for when my memory starts to slip: I will know I can come back here and treat myself to a “wow!” for everything I have been lucky enough to live and share. Like a Proustian madeleine, but flavoured with solder flux and gaffer tape. (Brrr…)</p>
<p>I would like this place to also become a way to lend each other a hand: to compare notes, swap ideas, projects and visions, emancipate ourselves a little and all get something good out of it. A safe place, which these days is no small thing.</p>'''
        intro = 'I have tried to make it inclusive and allergic to money. Hence the house rules:'
        regole = ['<strong>The Italian pages preferably use the generic feminine.</strong> Not the “universal” masculine, not the schwa: the feminine, for everyone. You get used to it fast, and it is very handy.',
                  '<strong>Nothing is for sale here.</strong> No Patreon, no subscriptions, no newsletter, no promo emails chasing you like pizza flyers. Ever.',
                  '<strong>Whatever you find, take it.</strong> Use it freely, on one condition: credit who made what. Free, yes; anonymous, no.']
        chiusa = 'Last but not least: in here, fascism, discrimination, abuse of power, opportunism and ghettoisation are not opinions to be respected. They are things to fight, without hesitation and without “buts”.'
        firma = '— Vincenzo, from side stage'
    body = f'''<article>
<div class="art-head">
<p class="kicker">{kicker}</p>
<h1>{'Benvenute' if it else 'Welcome'}</h1>
{ONDA}
</div>
<div class="wrap manifesto">
<div class="testo">{testo}</div>
<div class="regole">
<p><strong>{intro}</strong></p>
<ul>{''.join(f'<li>{r}</li>' for r in regole)}</ul>
</div>
<p class="firma">{firma}</p>
</div>
</article>
<section class="fascia chiusa"><div class="wrap"><p>{chiusa}</p></div></section>'''
    return page('welcome', lang, ('Benvenute' if it else 'Welcome') + ' — Backline Tales',
                'Perché esiste Backline Tales: un raccoglitore aperto, senza cattedre né monetizzazione.' if it else 'Why Backline Tales exists: an open binder, with no lecterns and no monetisation.', body)

BIO = {
'it': [
 ('Andria (BT), fine anni ’90', [
  'Ho circa 13 anni, sono ad Andria (BT) davanti al televisore e con mia sorella ci stiamo ammazzando di “Coloradio” su TMC2. Poi arriva MTV, arriva <em>Supersonic</em> di Enrico Silvestrin, arrivano dei live stratosferici in prima serata e allora basta: voglio suonare anch’io.',
  'Ora sono al liceo e inizio a prendere lezioni di chitarra, ma interrompo presto perché sono un disastro in matematica (ma “hai voluto fare lo scientifico!”) e, per i miei genitori, risolvere (senza successo) quel disastro diventa una priorità. Allora devo trovare un modo di progredire, perciò cambio campionato e inizio a interessarmi ai primissimi sintetizzatori VST, che nei tardi ’90 - primi 2000 affioravano più o meno gratuitamente: sì, li “suono” con la tastiera del computer e li carico su una versione arcaica di Cubase usando la scheda audio interna del PC (remember “Creative”?).',
  'Inseguo i Pink Floyd e Björk, ma nel frattempo conosco i Marlene Kuntz e da lì i Sonic Youth e gli Einstürzende Neubauten, e capisco che rumori, fischi, maltrattamenti liuteristici ed esperimenti vari possono benissimo essere musica. Allora inizio a mettere le mie chitarre fastidiose e riverberate nel suono di alcune band locali, registro cose in alcuni studi e intanto imparo a saldare, ché sono squattrinato e non mi posso permettere le scatolette della redenzione e dello stupore che vorrei (pedali), quindi provo a imparare a costruirmele.']),
 ('Firenze', [
  'Chiaramente, è l’inizio della fine: vado avanti a forza di arrosti finché, come tante mie coetanee del Sud, il liceo finisce e ho la possibilità di trasferirmi altrove per l’università. Decido di andare a Firenze, e qui succedono tre cose:',
  ('ul', ['inizio a suonare con alcune band con cui incido qualcosa di rilevante (Cpt Nice, Combo De La Muerte e Unmade Bed);',
          'incontro il professor Fabrizio Desideri, allora Ordinario, ora Emerito di Estetica all’Università di Firenze;',
          'm’innamoro di persone (tra cui la donna della mia vita) e cose, inizio a fumare e smetto di farlo – proprio come i componenti dei miei circuiti! – e per tutto il tempo bazzico service audio e backline rental locali: un po’ per crescere, un po’ per sostenermi, un po’ per un grave, sebbene mai diagnosticato, iperattivismo.']),
  'Con le band va benone: ho la fortuna immensa di conoscere musiciste ed esseri umani straordinari con cui suonare in giro e vedere realtà che non avrei mai immaginato. Ho anche la sfortuna d’incappare in “produttori” che non dovrebbero esistere e, chiaramente, questo deprime morale, tasche e aspirazioni.']),
 ('La domanda', [
  'Nel frattempo, però, continuo a chiedermi una cosa davvero banale: “perché i Radiohead non piacciono a tutti? E perché piacciono a così tante persone?”. Il tentativo di rispondere a quella domanda mi fa scoppiare dinanzi agli occhi Kant, Benjamin e Adorno. Improvvisamente capisco che la musica m’interessa il giusto: capisco che in realtà m’interessa il suono, ma m’interessa anche capire cosa sia, perché esista, come lo si possa classificare, se è “suono” già quella corrente elettrica che passa attraverso i circuiti che assemblo.',
  '<em>Sicché</em>, dopo la laurea magistrale, provo a proseguire gli studi concorrendo per un dottorato in filosofia: lo vinco nel 2017 e per tre anni, duri ma splendidi, ho l’autentico onore di lavorare con il professor Desideri alla ricerca di quelle risposte.']),
 ('Ricercatore (junior) in Estetica', [
  'Ne viene fuori un libro che, assieme ad altre pubblicazioni e a un altro concorso, mi vale la vittoria di un posto da ricercatore “junior” in Estetica per tre anni presso l’Università di Firenze.',
  'Qui, però, gli interrogativi cambiano, così come i ruoli: devo rispondere a domande che non sono stato io a porre e devo tenere lezione a persone cui non mi sento in grado d’insegnare nulla. Devo prendere parte a discussioni di tesi che a stento ho il tempo di leggere e dare voti per esami in cui chi parla mi sembra saperne più di me. Io che, in fondo, non sono lì perché ambisca a nessuna carriera accademica ma solo perché cercavo risposte.']),
 ('31 dicembre 2024', [
  'Finiscono i tre anni, è il 31 dicembre del 2024 e la sindrome dell’impostore è ormai, per me, all’ultimo stadio: perciò sono felice di veder scadere il mio contratto di lavoro, e la prima cosa cui penso è: “mi piacerebbe riabbracciare gli strumenti musicali”.',
  'Fortuna sfacciata vuole che un mio amico e collega, Simone Bellomo, mi lasci il suo posto al timone della backline della Bandabardò per il tour del disco appena pubblicato dalla Banda, <em>Fandango</em>. Sarà il primo tour per l’immenso Finaz nella veste anche di frontman, oltre che di chitarrista, e sarà il primo col cuore a pezzi per la perdita di Erriquez, ma nell’estate del 2025 faremo 42 date e quello che avevo visto, intravisto, pensato dei palchi in tour diventerà “conoscenza”.',
  'Grazie a Reality Bites (altra realtà di Firenze), nel 2025 avrò tante altre fortune sfacciate: quella di lavorare per la prima volta con gli adorati Marlene Kuntz, quella di lavorare con gli Almamegretta e quella di lavorare con Alex Wyse e conoscere un chitarrista straordinario: Riccardo “Kosmos” Castelli.']),
 ('I palazzetti', [
  'Non ricordo di aver venduto l’anima al diavolo, ma è probabile che l’abbia fatto mentre dormivo. A ogni modo, è plausibile che sia questo il motivo per il quale Riccardo mi propone di seguirlo per un tour nei palazzetti nel 2026. C’è solo un piccolissimo dettaglio: è il tour di 13 date, interamente sold out, di <strong>Achille Lauro</strong>.',
  'Non avevo mai messo piede sul palco di un palazzetto in vita mia, prima di quel momento, e ritengo sia doveroso non farne mistero, perciò “metto in guardia” la produzione e i miei colleghi, ovvero: Jaco Cecconi, Gianrocco Bruno (Gutta Stage Management), Riccardo Marinelli, Marco Ziliani, Edoardo Manzi.',
  'Queste persone straordinarie, dal primo all’ultimo minuto, mi aiutano, mi insegnano tutto, mi sostengono e mi supportano persino nella mia prima esperienza con un crollo nervoso. Di fatto, mi prendono per mano concedendomi l’ingresso tra i professionisti di questo lavoro.']),
 ('La girandola', [
  'Con questo tour, e grazie anche alla fiducia di <strong>Alessandro Scalamonti</strong> (Mari & Monti Stage Management) e di <strong>Matteo Bianchi</strong> (Artist First), inizia una girandola incredibile. Uno dopo l’altro, affronto: il primo tour nei palazzetti di <strong>Blanco</strong> e la sua leg estiva; il tour estivo 2026 e quello nei teatri di <strong>Arisa</strong>; i primi tre stadi di <strong>Achille Lauro</strong> (e che stadi: Rimini, l’Olimpico di Roma e il Meazza di San Siro a Milano, da cui vengono estratti un disco e una diretta tv su Mediaset); l’ultima parte del tour di <strong>Ermal Meta</strong> nonché la prima Arena di Verona e i primi palazzetti di <strong>Alfa</strong>.',
  'Nel tempo di riprendere fiato ho deciso di aprire questo spazio, proprio per condividere e non perdere un centimetro di questa montagna russa da cui spero di non scendere mai più.']),
],
'en': [
 ('Andria (BT), late ’90s', [
  'I am about 13, in Andria (BT), in front of the TV, and my sister and I are binge-watching “Coloradio” on TMC2 until we drop. Then MTV arrives, Enrico Silvestrin’s <em>Supersonic</em> arrives, out-of-this-world live shows arrive in prime time, and that’s it: I want to play too.',
  'Now I am in high school and I start taking guitar lessons, but I stop soon because I am a disaster at maths (but “you wanted the science lyceum!”) and, for my parents, fixing that disaster (without success) becomes the priority. So I have to find a way to keep going: I switch leagues and get into the very first VST synthesizers, which in the late ’90s and early 2000s were popping up more or less for free. Yes, I “play” them with the computer keyboard and load them into an archaic version of Cubase through the PC’s built-in sound card (remember “Creative”?).',
  'I chase Pink Floyd and Björk, but meanwhile I discover Marlene Kuntz and, through them, Sonic Youth and Einstürzende Neubauten, and I realise that noise, squeals, instrument abuse and all sorts of experiments can very well be music. So I start putting my annoying, reverb-drenched guitars into the sound of a few local bands, I record things in a few studios, and meanwhile I learn to solder, because I am broke and cannot afford the little boxes of redemption and wonder I long for (pedals), so I try to learn to build them myself.']),
 ('Florence', [
  'Obviously, it is the beginning of the end: I keep going on burnt-out circuits until, like so many people my age from the South, high school ends and I get the chance to move away for university. I choose Florence, and three things happen here:',
  ('ul', ['I start playing with a few bands and record something worthwhile with them (Cpt Nice, Combo De La Muerte and Unmade Bed);',
          'I meet Professor Fabrizio Desideri, then Full Professor, now Emeritus, of Aesthetics at the University of Florence;',
          'I fall in love with people (including the woman of my life) and things, I start smoking and I quit – just like the components in my circuits! – and all the while I hang around local audio rental and backline companies: partly to grow, partly to support myself, partly because of a severe, though never diagnosed, hyperactivity.']),
  'Things go great with the bands: I have the immense luck of meeting extraordinary musicians and human beings, playing around with them and seeing worlds I would never have imagined. I also have the misfortune of running into “producers” who should not exist and, obviously, that drags down morale, wallets and ambitions.']),
 ('The question', [
  'Meanwhile, though, I keep asking myself a truly banal question: “why doesn’t everyone like Radiohead? And why do so many people like them?”. Trying to answer it makes Kant, Benjamin and Adorno explode before my eyes. Suddenly I understand that music interests me only so much: what really interests me is sound, but I also want to understand what it is, why it exists, how it can be classified, whether the electric current running through the circuits I put together is already “sound”.',
  '<em>And so</em>, after my master’s degree, I try to carry on studying and apply for a PhD in philosophy: I win a place in 2017 and, for three hard but wonderful years, I have the true honour of working with Professor Desideri in search of those answers.']),
 ('Junior researcher in Aesthetics', [
  'A book comes out of it which, together with other publications and another competition, wins me a three-year post as a “junior” researcher in Aesthetics at the University of Florence.',
  'Here, though, the questions change, and so do the roles: I have to answer questions I did not ask, and teach people I do not feel able to teach anything. I have to take part in thesis defences I barely have time to read and grade exams where the person speaking seems to know more than I do. And deep down I am not there because I aspire to any academic career, only because I was looking for answers.']),
 ('31 December 2024', [
  'The three years end, it is 31 December 2024 and my impostor syndrome is in its final stage, so I am happy to see my contract expire, and the first thing I think is: “I would love to get my hands back on musical instruments”.',
  'As shameless luck would have it, a friend and colleague of mine, Simone Bellomo, hands me his place at the helm of Bandabardò’s backline for the tour of the band’s new album, <em>Fandango</em>. It will be the first tour with the immense Finaz as frontman as well as guitarist, and the first with a broken heart after losing Erriquez, but in the summer of 2025 we will play 42 shows, and what I had seen, glimpsed and imagined about touring stages will become “knowledge”.',
  'Thanks to Reality Bites (another Florence company), in 2025 I will have plenty of other shameless luck: working for the first time with the beloved Marlene Kuntz, working with Almamegretta, and working with Alex Wyse and meeting an extraordinary guitarist, Riccardo “Kosmos” Castelli.']),
 ('The arenas', [
  'I do not remember selling my soul to the devil, but I probably did it in my sleep. Anyway, that may well be why Riccardo asks me to follow him on an arena tour in 2026. There is just one tiny detail: it is <strong>Achille Lauro</strong>’s 13-date tour, completely sold out.',
  'I had never set foot on an arena stage in my life before that moment, and I feel it is only right not to hide it, so I “warn” the production and my colleagues, namely: Jaco Cecconi, Gianrocco Bruno (Gutta Stage Management), Riccardo Marinelli, Marco Ziliani, Edoardo Manzi.',
  'These extraordinary people, from the first minute to the last, help me, teach me everything, back me up and stand by me even through my first experience of a nervous breakdown. In fact, they take me by the hand and let me in among the professionals of this job.']),
 ('The merry-go-round', [
  'With this tour, and thanks also to the trust of <strong>Alessandro Scalamonti</strong> (Mari & Monti Stage Management) and <strong>Matteo Bianchi</strong> (Artist First), an incredible merry-go-round begins. One after another, I take on: <strong>Blanco</strong>’s first arena tour and its summer leg; <strong>Arisa</strong>’s 2026 summer tour and her theatre tour; <strong>Achille Lauro</strong>’s first three stadiums (and what stadiums: Rimini, the Stadio Olimpico in Rome and San Siro’s Meazza in Milan, which gave us a live album and a live TV broadcast on Mediaset); the last part of <strong>Ermal Meta</strong>’s tour, as well as <strong>Alfa</strong>’s first Arena di Verona show and his first arena dates.',
  'While catching my breath, I decided to open this space, precisely to share and not lose a single inch of this rollercoaster, which I hope I never have to get off.']),
]}

def about(lang):
    it = lang == 'it'
    def blocco(x):
        if isinstance(x, tuple): return '<ul class="elenco">' + ''.join(f'<li>{i}</li>' for i in x[1]) + '</ul>'
        return f'<p>{x}</p>'
    capitoli = ''.join(f'<section class="capitolo"><p class="kicker">{t}</p>{"".join(blocco(x) for x in ps)}</section>' for t, ps in BIO[lang])
    chips = (['Liuteria e incollaggi','Riparazione di strumenti elettrificati','Modifiche su chitarre','Diagnosi di guasti','Elettronica dei pedali','Logistica del backline','Strumenti digitali per il palco'] if it else
             ['Luthiery and glue repairs','Electric instrument repair','Guitar mods','Troubleshooting','Pedal electronics','Backline logistics','Digital stage tools'])
    body = f'''<section class="wrap profilo bio">
<div class="bio-testa">
<div class="pass-ritratto"><span class="cordino" style="background:#0F5132"></span><span class="clip"></span>
<span class="foto-pass"><img src="/assets/img/chi-sono/vincenzo.jpg" alt="{'Vincenzo Zingaro brinda con un bicchiere in mano, all’aperto, tra le palme' if it else 'Vincenzo Zingaro raising a glass outdoors, among palm trees'}" width="900" height="900"></span>
<span class="pass-nome">ALL AREAS</span></div>
<div><p class="kicker">{'Chi sono' if it else 'About'}</p>
<h1>Vincenzo <em>Zingaro</em></h1>
<p class="dek">{'Backliner, ex ricercatore in Estetica, saldatore autodidatta. Da Andria a San Siro, passando per Kant.' if it else 'Backliner, former researcher in Aesthetics, self-taught solderer. From Andria to San Siro, by way of Kant.'}</p></div>
</div>
<div class="racconto">{capitoli}<p class="firma">{'— Vincenzo' if it else '— Vincenzo'}</p></div>
<h2 style="font-size:42px;margin-top:56px">{'Cosa so fare' if it else 'What I do'}</h2>
<ul class="chips">{''.join(f'<li>{c}</li>' for c in chips)}</ul>
<p style="margin-top:40px"><a class="btn ghost" href="{PAGES['welcome'][lang]}">{'Perché questo blog' if it else 'Why this blog'} →</a></p>
</section>'''
    return page('about', lang, ('Chi sono' if it else 'About') + ' — Backline Tales', 'Vincenzo Zingaro, backliner: da Andria ai palazzetti, passando per l’Estetica.' if it else 'Vincenzo Zingaro, backliner: from Andria to the arenas, by way of Aesthetics.', body, og_image='/assets/img/chi-sono/vincenzo.jpg')

def notfound():
    body = '''<section class="wrap mast" style="padding-bottom:96px">
<h1>Oops<em class="tales">.</em></h1>
<p class="dek">Questa pagina non c’è (ancora). · This page doesn’t exist (yet).</p>
<p class="bottoni" style="justify-content:center"><a class="btn" href="/">Home</a><a class="btn ghost" href="/en/">English</a></p>
</section>'''
    return page('home', 'it', 'Backline Tales — 404', 'Pagina non trovata', body)

def write(rel, content):
    path = os.path.join(ROOT, rel); os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w', encoding='utf-8').write(content)

def remove(rel):
    path = os.path.join(ROOT, rel)
    if os.path.exists(path): os.remove(path)

for lang in ('it', 'en'):
    write(FILES['home'][lang], home(lang))
    write(FILES['welcome'][lang], welcome(lang))
    write(FILES['about'][lang], about(lang))
    write(FILES['scac'][lang], scaccianuvole(lang))
    # Pagine pubblicate solo quando sono pronte; altrimenti il file viene tolto dal sito
    (write(FILES['tools'][lang], tools(lang)) if READY['tools'] else remove(FILES['tools'][lang]))
    (write(FILES['paletta'][lang], paletta(lang)) if next(x for x in STORIE if x['id']=='paletta')['published'] else remove(FILES['paletta'][lang]))
write('404.html', notfound())
print('OK')
