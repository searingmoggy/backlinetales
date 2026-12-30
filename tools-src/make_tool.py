# Genera le due pagine dello strumento "Rientro materiali" a partire dall'originale (tools-src/rientro-materiali.html)
import re
SRC = open('tools-src/rientro-materiali.html', encoding='utf-8').read()
PAGE = {
 'it': dict(url='/attrezzi/rientro-materiali', other='/en/tools/gear-return-list', back='/attrezzi', backtxt='← Backline Tales · Cassetta degli attrezzi',
            xlsx='/assets/download/rientro-materiali-modello.xlsx', xlsxtxt='Scarica il modello Excel', out='attrezzi/rientro-materiali.html'),
 'en': dict(url='/en/tools/gear-return-list', other='/attrezzi/rientro-materiali', back='/en/tools', backtxt='← Backline Tales · Toolbox',
            xlsx='/assets/download/gear-return-list-template.xlsx', xlsxtxt='Download the Excel template', out='en/tools/gear-return-list.html'),
}
def build(lang):
    p = PAGE[lang]; h = SRC
    def rep(a, b, count=1):
        nonlocal h; assert a in h, a[:60]; h = h.replace(a, b, count)
    rep('<html lang="it">', f'<html lang="{lang}">')
    h = re.sub(r'<meta name="claude:search"[^>]*>\n', '', h)
    rep('<title>Rientro materiali</title>', f'<title>{"Rientro materiali" if lang=="it" else "Gear return list"} — Backline Tales</title>\n'
        '<meta name="robots" content="noindex, nofollow">\n<link rel="icon" href="/favicon.ico" sizes="48x48">\n<link rel="icon" href="/favicon.svg" type="image/svg+xml">\n'
        f'<link rel="alternate" hreflang="it" href="https://backlinetales.org{PAGE["it"]["url"]}">\n<link rel="alternate" hreflang="en" href="https://backlinetales.org{PAGE["en"]["url"]}">')
    rep('<body>\n', '<body>\n<style>.bt-bar{background:#FFC20E;color:#141414;font:600 14px/1.3 Inter,system-ui,sans-serif}.bt-bar .wrap{display:flex;flex-wrap:wrap;gap:6px 18px;justify-content:space-between;align-items:center;min-height:44px}.bt-bar a{color:#141414;text-decoration-thickness:2px;text-underline-offset:3px}</style>\n'
        f'<nav class="bt-bar noprint"><div class="wrap"><a href="{p["back"]}">{p["backtxt"]}</a><a href="{p["xlsx"]}" download>{p["xlsxtxt"]} (.xlsx)</a></div></nav>\n')
    # la lingua la decide la pagina: il pulsante dell'altra lingua porta all'altra pagina
    rep('const KEY="rientro-materiali-v1";', f'const KEY="rientro-materiali-v1",PAGE_LANG="{lang}";')
    rep('S=data&&data.S?data.S:saved&&saved.v===1?saved:example((navigator.language||"it").startsWith("it")?"it":"en");',
        'S=saved&&saved.v===1&&!(saved.sample&&saved.lang!==PAGE_LANG)?saved:example(PAGE_LANG);S.lang=PAGE_LANG;')
    rep('$("l-it").onclick=()=>{S.lang="it";save();apply();if($("dSetup").open)renderSetup()};', f'$("l-it").onclick=()=>{{location.href="{PAGE["it"]["url"]}"}};')
    rep('$("l-en").onclick=()=>{S.lang="en";save();apply();if($("dSetup").open)renderSetup()};', f'$("l-en").onclick=()=>{{location.href="{PAGE["en"]["url"]}"}};')
    rep('window.claude?.hot?.snapshot?.(()=>({S,ui}));\nwindow.claude?.hot?.ready?window.claude.hot.ready(start):start(window.claude?.hot?.data??{});', 'start({});')
    if lang == 'en':  # testi statici iniziali in inglese (prima che lo script li sostituisca)
        for a, b in [('data-t="title">Rientro materiali', 'data-t="title">Gear return list'),
                     ("Elenca ogni pezzo, indica dove deve tornare, spunta quando è a posto.</p>", "List every item, set where it goes back to, tick it once it's there.</p>")]:
            rep(a, b)
    return h
for lang in ('it', 'en'):
    open(PAGE[lang]['out'], 'w', encoding='utf-8').write(build(lang)); print('ok', PAGE[lang]['out'])
