# Genera le pagine statiche di Backline Tales (IT + EN) da un'unica fonte.
# Uso: python3 build.py   (scrive i file .html accanto a questo script)
import os, html

ROOT = os.path.dirname(os.path.abspath(__file__))
NOINDEX = True  # metti False quando il sito è pronto per i motori di ricerca

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Libre+Caslon+Display&amp;family=Libre+Caslon+Text:ital,wght@0,400;0,700;1,400&amp;family=Jost:wght@400;500;600&amp;display=swap" rel="stylesheet">')

# Coppie di pagine equivalenti nelle due lingue
PAGES = {
    'home':    {'it': '/', 'en': '/en/'},
    'about':   {'it': '/chi-sono', 'en': '/en/about'},
    'tools':   {'it': '/attrezzi', 'en': '/en/tools'},
    'paletta': {'it': '/storie/paletta-spezzata', 'en': '/en/stories/broken-headstock'},
}
FILES = {
    'home': {'it': 'index.html', 'en': 'en/index.html'},
    'about': {'it': 'chi-sono.html', 'en': 'en/about.html'},
    'tools': {'it': 'attrezzi.html', 'en': 'en/tools.html'},
    'paletta': {'it': 'storie/paletta-spezzata.html', 'en': 'en/stories/broken-headstock.html'},
}

T = {
 'it': dict(stories='Storie', about='Chi sono', tools='Attrezzi', contact='Contatti', skip='Vai al contenuto',
            tagline='Riparazioni, modifiche e piccoli miracoli raccontati da dietro il palco.',
            footer='[email] · [Instagram] · [LinkedIn] · Firenze', soon='In arrivo'),
 'en': dict(stories='Stories', about='About', tools='Tools', contact='Contact', skip='Skip to content',
            tagline='Repairs, mods and small miracles, told from behind the stage.',
            footer='[email] · [Instagram] · [LinkedIn] · Florence', soon='Coming soon'),
}

ONDA = '<svg class="onda" viewBox="0 0 300 16" aria-hidden="true"><path d="M4 10 Q 40 2 76 10 T 148 10 T 220 10 T 296 8" fill="none" stroke="#B4442F" stroke-width="5" stroke-linecap="round"/></svg>'

def page(key, lang, title, desc, body):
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
{FONTS}
<link rel="stylesheet" href="/assets/style.css">
</head>
<body>
<a class="skip" href="#contenuto">{t['skip']}</a>
<header class="wrap top">
<a class="logo" href="{PAGES['home'][lang]}">Backline <em>Tales</em></a>
<nav class="nav" aria-label="{'Menu principale' if lang=='it' else 'Main menu'}">
{nav('home', t['stories'])}
{nav('about', t['about'])}
{nav('tools', t['tools'])}
{nav('about', t['contact'], '#contatti')}
<span class="lang" role="group" aria-label="Lingua / Language"><a href="{p['it']}" hreflang="it" lang="it"{' aria-current="true"' if lang=='it' else ''}>IT</a><a href="{p['en']}" hreflang="en" lang="en"{' aria-current="true"' if lang=='en' else ''}>EN</a></span>
</nav>
</header>
<main id="contenuto">
{body}
</main>
<footer>
<div class="wrap">
<a class="logo" href="{PAGES['home'][lang]}">Backline <em>Tales</em></a>
<small>{t['footer']}</small>
</div>
</footer>
<script src="/assets/site.js" defer></script>
</body>
</html>
'''

# --- Dati delle storie (una sola fonte per home e profilo) ---
STORIE = [
  dict(id='paletta', tour='ar', artist='Arisa', tourname={'it':'Tour estivo 2026','en':'Summer tour 2026'}, pass_='',
       kind={'it':'Riparazioni','en':'Repairs'}, title={'it':'La paletta che si era spezzata','en':'The headstock that snapped'},
       dek={'it':'Una chitarra classica, una paletta in due pezzi e un po’ di pazienza per rimetterla insieme.','en':'A classical guitar, a headstock in two pieces and some patience to put it back together.'},
       skills={'it':'liuteria, incollaggi','en':'luthiery, glue repairs'}, published=True),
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

def home(lang):
    it = lang == 'it'
    cards = ''.join(card(s, lang) for s in STORIE[1:])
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
<h2>{'Ciao, sono Andrea.' if it else 'Hi, I’m Andrea.'}</h2>
<p>{'Faccio il backliner: accordo, sistemo, ripristino e, quando serve, invento. Qui racconto cosa succede agli strumenti quando sono in viaggio, e metto a disposizione quello che ho costruito per lavorare meglio.' if it else 'I’m a backliner: I tune, fix, restore and, when needed, invent. Here I tell what happens to instruments on the road, and I share what I’ve built to do the job better.'}</p>
<div class="bottoni"><a class="btn" href="{PAGES['about'][lang]}">{'Il mio profilo' if it else 'About me'}</a><a class="btn ghost" href="{PAGES['tools'][lang]}">{'Strumenti per colleghi' if it else 'Tools for colleagues'}</a></div>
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
<p class="meta">{'di' if it else 'by'} Andrea [{'Cognome' if it else 'Surname'}] · [{'data' if it else 'date'}]</p>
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

def about(lang):
    it = lang == 'it'
    tours = [('tutti', 'Tutti' if it else 'All', 'i tour' if it else 'tours', '', False),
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
<h1>Andrea <em>[{'Cognome' if it else 'Surname'}]</em></h1>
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
    return page('about', lang, ('Chi sono' if it else 'About') + ' — Backline Tales', 'Andrea, backliner: il curriculum raccontato per storie.' if it else 'Andrea, backliner: a CV told through stories.', body)

def tools(lang):
    it = lang == 'it'
    voci = [('software','Software','HTML · CC BY-NC-SA 4.0','Metronomo visivo' if it else 'Visual metronome',
             'Ascolta il click audio in ingresso e lo mostra come flash a schermo, riconoscendo il primo movimento dall’altezza della nota e contando 1-2-3-4.' if it else 'Listens to the incoming click and turns it into on-screen flashes, spotting the downbeat by pitch and counting 1-2-3-4.', 'Apri' if it else 'Open'),
            ('modello','Modello' if it else 'Template','Foglio Google' if it else 'Google Sheet','Ricollocazione materiali' if it else 'Gear relocation sheet',
             'Il foglio per ricollocare backline, audio e strumenti a fine lavoro, condiviso con gli altri reparti.' if it else 'The sheet for putting backline, audio and instruments back where they belong after a job, shared across departments.', 'Copia' if it else 'Copy'),
            ('guida','Guida' if it else 'Guide','Pedali' if it else 'Pedals','Relay bypass al posto del 3PDT' if it else 'Relay bypass instead of a 3PDT',
             'Dal B-Tron III: sostituzione dello switch, recupero del LED originale e pull-down contro il pop.' if it else 'From the B-Tron III: swapping the switch, keeping the original LED and a pull-down against the pop.', 'Leggi' if it else 'Read')]
    lista = ''.join(f'<div class="voce" data-cat="{c}"><span class="num">{i+1:02d}</span><div><p class="kicker" style="font-size:12px">{tipo} · {meta}</p><h2>{tit}</h2><p>{desc}</p></div><span class="btn" aria-disabled="true">{cta} · {T[lang]["soon"]}</span></div>' for i,(c,tipo,meta,tit,desc,cta) in enumerate(voci))
    filtri = [('tutti','Tutti' if it else 'All'),('software','Software'),('modello','Modelli' if it else 'Templates'),('guida','Guide' if it else 'Guides')]
    body = f'''<div class="wrap">
<section class="att-hero">
<p class="kicker">{'Per colleghe e colleghi · prendete pure' if it else 'For fellow techs · help yourselves'}</p>
<h1>{'Cassetta degli <em>attrezzi</em>' if it else 'The <em>toolbox</em>'}</h1>
<p style="font-size:20px;max-width:640px;margin:18px 0 0">{'Software, modelli e guide nati per risolvere problemi veri durante il tour. Prendi, usa, adatta: e se migliori qualcosa, raccontamelo.' if it else 'Software, templates and guides born from real problems on tour. Take them, use them, adapt them, and if you improve something, tell me.'}</p>
</section>
<div class="filtri" role="group" aria-label="{'Filtra per tipo' if it else 'Filter by type'}" data-filtro="lista-attrezzi">{''.join(f'<button type="button" data-valore="{k}" aria-pressed="{"true" if k=="tutti" else "false"}">{v}</button>' for k,v in filtri)}</div>
<div class="lista" id="lista-attrezzi">{lista}</div>
<div class="cta"><p>{'Hai un attrezzo da proporre o una correzione da segnalare?' if it else 'Got a tool to suggest or a fix to report?'}</p><a class="btn" href="{PAGES['about'][lang]}#contatti">{'Scrivimi' if it else 'Get in touch'}</a></div>
</div>'''
    return page('tools', lang, ('Cassetta degli attrezzi' if it else 'Toolbox') + ' — Backline Tales', 'Strumenti per backliner: software, modelli e guide.' if it else 'Tools for backline techs: software, templates and guides.', body)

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

for lang in ('it', 'en'):
    write(FILES['home'][lang], home(lang))
    write(FILES['about'][lang], about(lang))
    write(FILES['tools'][lang], tools(lang))
    write(FILES['paletta'][lang], paletta(lang))
write('404.html', notfound())
print('OK')
