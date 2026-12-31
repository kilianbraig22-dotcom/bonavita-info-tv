#!/usr/bin/env python3
"""Prüf-Agent: testet training/show.html + content.json. Exit 0 = ok, 1 = Fehler.
Aufruf: python3 tools/check.py [--shots ordner]"""
import json, subprocess, sys, time, os, re, threading, http.server, socketserver
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
shots = None
if '--shots' in sys.argv:
    shots = Path(sys.argv[sys.argv.index('--shots')+1]); shots.mkdir(parents=True, exist_ok=True)
errs, warns = [], []

# 1) content.json
try:
    c = json.load(open(ROOT/'training/content.json', encoding='utf-8'))
except Exception as e:
    print('FEHLER content.json ungültig:', e); sys.exit(1)
for k in '0123456':
    if not c.get('motto', {}).get(k): errs.append(f'motto[{k}] fehlt')
    al = c.get('mottoAlt', {}).get(k, [])
    for t in [c['motto'].get(k, '')] + al:
        if len(t) > 60: errs.append(f'Spruch zu lang ({len(t)}): {t[:40]}…')
if len(c.get('fakten', [])) < 20: errs.append('weniger als 20 Fakten')
for f in c.get('fakten', []):
    if len(f) > 150: errs.append(f'Fakt zu lang ({len(f)}): {f[:40]}…')
for a in c.get('aktionen', []):
    if not a.get('title') or len(a['title']) > 70: errs.append(f'Aktion Titel fehlt/zu lang: {a}')
    if len(a.get('text', '')) > 200: errs.append('Aktion Text zu lang')
    if a.get('quiz') is not None and a.get('quizPhysio') is None: warns.append(f"Quiz {a.get('von')}: quizPhysio fehlt (Wartebereich zeigt dann nur die Fragen ohne Training)")
    if any(q.get('k') == 'Training' for q in a.get('quizPhysio') or []): errs.append(f"Quiz {a.get('von')}: quizPhysio darf keine Trainingslehre enthalten")
    for qz in (a.get('quiz'), a.get('quizPhysio')):
        if qz is not None:
            if not 5 <= len(qz) <= 10: errs.append(f"Quiz {a.get('von')}: {len(qz)} Fragen (5-10 erlaubt, normal 8)")
            for q in qz:
                if len(q.get('f', '')) > 110: errs.append(f"Quiz Frage zu lang: {q.get('f','')[:40]}")
                if not 2 <= len(q.get('o', [])) <= 3 or any(len(x) > 40 for x in q.get('o', [])): errs.append(f"Quiz Optionen 2-3, je max 40 Zeichen: {q.get('f','')[:40]}")
                if q.get('r') not in range(len(q.get('o', []))): errs.append(f"Quiz r ungültig: {q.get('f','')[:40]}")
                if len(q.get('e', '')) > 200 or not q.get('e'): errs.append(f"Quiz Erklärung fehlt/zu lang: {q.get('f','')[:40]}")
                if q.get('k') not in ('Medizin', 'Ernährung', 'Training'): errs.append(f"Quiz Kategorie ungültig: {q.get('k')}")
                if re.search(r'aufw[äa]rm|warm-?up', json.dumps(q, ensure_ascii=False), re.I): errs.append('Quiz: Aufwärmen ist tabu')
    for m in a.get('mitmachen') or []:
        typ, f = m.get('typ'), m.get('f', '')
        if typ not in ('mythos', 'schaetzen', 'muskel'): errs.append(f"Mitmachen {a.get('von')}: typ ungültig: {typ}")
        if m.get('k') not in ('Medizin', 'Ernährung', 'Training'): errs.append(f"Mitmachen Kategorie ungültig: {m.get('k')}")
        if not f or len(f) > 90: errs.append(f"Mitmachen Frage/Aussage fehlt oder zu lang: {f[:40]}")
        if not m.get('e') or len(m['e']) > 200: errs.append(f"Mitmachen Erklärung fehlt/zu lang: {f[:40]}")
        if typ == 'mythos' and not isinstance(m.get('fakt'), bool): errs.append(f"Mitmachen Mythos braucht fakt true/false: {f[:40]}")
        if typ == 'schaetzen' and (not m.get('a') or len(m['a']) > 22): errs.append(f"Mitmachen Schätzantwort fehlt/zu lang (max 22): {f[:40]}")
        if typ == 'muskel':
            if m.get('m') not in ('deltamuskel','hinterer_deltamuskel','brustmuskel','bauchmuskel','schraege_bauchmuskeln','bizeps','quadrizeps','adduktoren','schienbeinmuskel','trapezmuskel','latissimus','trizeps','rueckenstrecker','gesaessmuskel','beinbeuger','wadenmuskel'): errs.append(f"Mitmachen Muskel unbekannt: {m.get('m')}")
            if not 2 <= len(m.get('o', [])) <= 3 or any(len(x) > 40 for x in m.get('o', [])) or m.get('r') not in range(len(m.get('o', []))): errs.append(f"Mitmachen Muskel-Optionen/r ungültig: {m.get('m')}")
        if re.search(r'aufw[äa]rm|warm-?up', json.dumps(m, ensure_ascii=False), re.I): errs.append('Mitmachen: Aufwärmen ist tabu')
        if re.search(r'\b(du|dich|dir|dein\w*)\b', json.dumps(m, ensure_ascii=False), re.I): errs.append(f'Mitmachen: Du-Form: {f[:40]}')
    for k in ('von', 'bis'):
        if a.get(k) and not re.fullmatch(r'\d{4}-\d\d-\d\d', a[k]): errs.append(f'Aktion {k} Format: {a[k]}')

# Größe: der Design-Agent soll aufräumen statt anhäufen (Fire TV lädt die ganze Datei)
if (ROOT/'training/show.html').stat().st_size > 450_000: errs.append('training/show.html größer als 450 KB – erst aufräumen')
# zeiten.json: eine Quelle für Öffnungszeiten und Schließtage beider TVs
try:
    z = json.load(open(ROOT/'zeiten.json', encoding='utf-8'))
    for k in ('physio', 'training', 'reception'):
        if set(z['hours'].get(k, {})) != set('0123456'): errs.append(f'zeiten.json: hours.{k} braucht die Tage 0-6')
    for d in z.get('closed', []) + list(z.get('special', {})):
        if not re.fullmatch(r'\d{4}-\d\d-\d\d', d): errs.append(f'zeiten.json: Datum {d} nicht JJJJ-MM-TT')
    # Ersatzwerte in show.html (falls zeiten.json nicht lädt) müssen gleich sein
    for tv in ('training', 'physio'):
        m = re.search(r'closed: (\[[^\]]*\])', (ROOT/tv/'show.html').read_text(encoding='utf-8'))
        if not m or json.loads(m.group(1)) != z.get('closed', []): errs.append(f'{tv}/show.html: Ersatz-Schließtage weichen von zeiten.json ab')
except Exception as e:
    errs.append(f'zeiten.json ungültig: {e}')

# Gäste werden gesiezt
rotierend = [t for k in '0123456' for t in [c.get('motto', {}).get(k, '')] + c.get('mottoAlt', {}).get(k, [])] + c.get('fakten', [])
alle = rotierend + [a.get(k, '') for a in c.get('aktionen', []) for k in ('title', 'text')]
for t in alle:
    if re.search(r'\b(du|dich|dir|dein(e|en|em|er|es)?|euch|euer|eure[nmrs]?)\b', t, re.I): errs.append(f'Du-Form statt Sie-Form: {t[:60]}')
# Rotierende Texte erscheinen an beliebigen Wochen: kein Bezug auf einen bestimmten Tag
for t in rotierend:
    if re.search(r'\b(morgen|übermorgen|gestern)\b', t.replace('Guten Morgen', ''), re.I): errs.append(f'Zeitbezug in rotierendem Text (erscheint auch am falschen Tag): {t[:60]}')

# 2) Browser
from playwright.sync_api import sync_playwright
os.chdir(ROOT)
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = socketserver.TCPServer(('127.0.0.1', 0), Q); port = srv.server_address[1]
threading.Thread(target=srv.serve_forever, daemon=True).start()
base = f'http://127.0.0.1:{port}/training/show.html'
days = ['11-19','11-25','11-28','11-29','12-01','12-05','12-06','12-14','12-24','12-31','01-05']
with sync_playwright() as p:
    b = p.chromium.launch()
    for day in days:
        for tv in (False, True):
            ctx = b.new_context(viewport={'width':1920,'height':1080},
                user_agent='Mozilla/5.0 (Linux; Android 9; AFTMM Build/PS7233) Silk/100 like Chrome/100 Safari/537.36' if tv else None)
            pg = ctx.new_page(); logs = []
            # Google Fonts sind für den Check irrelevant (Fallback-Schrift); in gesperrten Netzen nicht als Fehler werten
            pg.route(re.compile(r'https://fonts\.(googleapis|gstatic)\.com/.*'), lambda r: r.fulfill(status=200, content_type='text/css', body=''))
            # Wetter-Abruf (open-meteo) ebenfalls abfangen: der Check soll nicht vom Netz der Umgebung abhängen
            pg.route(re.compile(r'https://api\.open-meteo\.com/.*'), lambda r: r.fulfill(status=200, content_type='application/json', body='{"current":{"weather_code":3,"cloud_cover":50,"wind_speed_10m":5,"is_day":1}}'))
            pg.on('pageerror', lambda e: logs.append(str(e)))
            pg.on('console', lambda m: m.type == 'error' and logs.append(m.text))
            try:
                pg.goto(f'{base}?sday={day}&hold=1&manual=1', wait_until='load')
                pg.wait_for_timeout(600)
                n = pg.evaluate("document.querySelectorAll('.slide').length")
                if n < 8: errs.append(f'{day}{" TV" if tv else ""}: nur {n} Folien')
                # jede Folie: Text darf nicht aus der Bühne laufen
                bad = pg.evaluate("""()=>{const o=[];document.querySelectorAll('.slide').forEach((s,i)=>{s.classList.add('on');s.querySelectorAll('h1,h2,h3,p,li').forEach(e=>{const r=e.getBoundingClientRect();if(r.width&&(r.right>1925||r.bottom>1085))o.push((s.id||('#'+i))+': '+(e.textContent||'').slice(0,40))});s.classList.remove('on')});return o}""")
                for x in bad[:3]: errs.append(f'{day}{" TV" if tv else ""}: Text ragt raus – {x}')
                # Zeitstrahl: Bereichsname darf nicht in den Balken laufen (mindestens 8px Abstand)
                eng = pg.evaluate("""()=>[...document.querySelectorAll('#tl .tl-row')].filter(r=>{const g=document.createRange();g.selectNode(r.querySelector('.tl-name').firstChild);return g.getBoundingClientRect().right>r.querySelector('.tl-track').getBoundingClientRect().left-8}).map(r=>r.querySelector('.tl-name').firstChild.textContent)""")
                for x in eng: errs.append(f'{day}{" TV" if tv else ""}: Text stößt an den Zeitbalken – {x}')
                # Öffnungszeiten-Karten: Text darf nicht höher sein als die Karte (wird sonst abgeschnitten)
                knapp = pg.evaluate("[...document.querySelectorAll('.ozc')].filter(c=>c.clientHeight&&c.scrollHeight>c.clientHeight).map(c=>c.textContent)")
                for x in knapp[:3]: errs.append(f'{day}{" TV" if tv else ""}: Text in Öffnungszeiten-Karte abgeschnitten – {x}')
                # 15-Sekunden-Takt darf keine Folie neu einhängen (sonst verschwindet ihr Inhalt kurz und blendet neu ein)
                neu = pg.evaluate("()=>{const m=new MutationObserver(()=>{});m.observe(document.body,{childList:true,subtree:true});tick();const n=m.takeRecords().reduce((a,r)=>a+[...r.removedNodes].filter(e=>e.classList&&e.classList.contains('slide')).length,0);m.disconnect();return n}")
                if neu: errs.append(f'{day}{" TV" if tv else ""}: tick() hängt {neu} Folie(n) neu ein – sichtbare Folie wird kurz leer')
                # Außerhalb von Halloween keine Halloween-Figuren laden (Fire TV: Speicher), außerhalb vom Herbst keine Herbstfiguren
                if day in ('12-24', '01-05'):
                    zuviel = pg.evaluate("[...document.querySelectorAll('img.skel[src]:not(.xm-sk)')].map(e=>e.getAttribute('src'))")
                    if zuviel: errs.append(f'{day}: {len(zuviel)} Saisonbilder außerhalb ihrer Saison geladen, z. B. {zuviel[0]}')
                if shots and not tv and day in ('11-19','11-29','12-06','12-24'):
                    pg.wait_for_timeout(2500)
                    pg.screenshot(path=str(shots/f'{day}.png'))
            except Exception as e:
                errs.append(f'{day}: {e}')
            for l in logs:
                if 'content.json' not in l and 'favicon' not in l: errs.append(f'{day}{" TV" if tv else ""} JS-Fehler: {l[:120]}')
            ctx.close()
    # Titelfolie, unabhängig vom heutigen Wochentag: jeder Spruch passt, der Festtagsgruß bleibt stehen
    for season, day, unten in (('au', '11-19', 1075), ('xm', '12-06', 1000)):
        ctx = b.new_context(viewport={'width':1920,'height':1080}); pg = ctx.new_page()
        pg.route(re.compile(r'https://fonts\.(googleapis|gstatic)\.com/.*'), lambda r: r.fulfill(status=200, content_type='text/css', body=''))
        pg.route(re.compile(r'https://api\.open-meteo\.com/.*'), lambda r: r.fulfill(status=200, content_type='application/json', body='{"current":{"weather_code":3,"cloud_cover":50,"wind_speed_10m":5,"is_day":1}}'))
        try:
            pg.goto(f'{base}?sday={day}&season={season}&hw=0&hold=1&manual=1', wait_until='load')
            pg.wait_for_timeout(3000)
            if season == 'au':
                texte = rotierend[:len(rotierend) - len(c.get('fakten', []))]
            else:
                gruss = pg.evaluate("document.getElementById('motto').textContent")
                pg.evaluate("tick()")
                danach = pg.evaluate("document.getElementById('motto').textContent")
                if gruss != danach: errs.append(f'Titelfolie {season}: Festtagsgruß „{gruss}“ wird überschrieben durch „{danach}“')
                texte = [danach]
            for t in texte:
                u = pg.evaluate("t=>{const m=document.getElementById('motto');m.textContent=t;const g=document.createRange();g.selectNodeContents(m);return Math.round(g.getBoundingClientRect().bottom)}", t)
                if u > unten: errs.append(f'Titelfolie {season}: Spruch unten verdeckt/abgeschnitten ({u}px > {unten}px): {t[:50]}')
        except Exception as e:
            errs.append(f'Titelfolie {season}: {e}')
        ctx.close()
    # Jede Folie (auch alle rotierenden Tipp-Folien): kein Text per CSS auf Höhe oder Breite null zusammengedrückt (unsichtbar)
    ctx = b.new_context(viewport={'width':1920,'height':1080}); pg = ctx.new_page()
    pg.route(re.compile(r'https://fonts\.(googleapis|gstatic)\.com/.*'), lambda r: r.fulfill(status=200, content_type='text/css', body=''))
    pg.route(re.compile(r'https://api\.open-meteo\.com/.*'), lambda r: r.fulfill(status=200, content_type='application/json', body='{"current":{"weather_code":3,"cloud_cover":50,"wind_speed_10m":5,"is_day":1}}'))
    for season, day in (('au', '11-19'), ('xm', '12-06')):
        for per in range(12):
            try:
                pg.goto(f'{base}?sday={day}&season={season}&per={per}&hw=0&hold=1&manual=1', wait_until='load')
                pg.wait_for_timeout(500)
                # Ruhezustand prüfen: was ohne laufende Animation null groß ist, bleibt nach der Einblendung unsichtbar
                pg.add_style_tag(content='*{animation:none!important;transition:none!important}')
                weg = pg.evaluate("""()=>{const o=[];document.querySelectorAll('.slide').forEach((s,i)=>{s.querySelectorAll('h1,h2,h3,p,li,b').forEach(e=>{const r=e.getBoundingClientRect();if(e.textContent.trim()&&e.offsetHeight&&e.offsetWidth&&(r.height<1||r.width<1))o.push(e.textContent.trim().slice(0,40))})});return o}""")
                for x in weg: errs.append(f'Folie {season}: Text unsichtbar (zusammengedrückt) – {x}')
                # Atem-Beschriftung: die Box darf nicht auf Breite null fallen, sonst steht das Wort neben dem Kreis
                schief = pg.evaluate("[...document.querySelectorAll('.slide .blabel span')].filter(e=>e.offsetParent&&e.offsetParent.offsetHeight&&!e.offsetWidth).map(e=>e.textContent)")
                for x in schief: errs.append(f'Folie {season}: Beschriftung nicht unter dem Kreis zentriert (Breite null) – {x}')
                # Adventskranz darf bei der gerade sichtbaren Folie keinen Text verdecken
                verdeckt = pg.evaluate("""()=>{const o=[],k=document.querySelector('.sdcand');if(!k)return o;const n=document.querySelectorAll('.slide').length;for(let i=0;i<n;i++){show(i);const q=k.getBoundingClientRect();if(!q.width)continue;const w=document.createTreeWalker(document.querySelector('.slide.active'),NodeFilter.SHOW_TEXT);let t;while(t=w.nextNode()){if(!t.textContent.trim())continue;const g=document.createRange();g.selectNodeContents(t);for(const r of g.getClientRects())if(r.width&&r.height<300&&r.right>q.left&&r.left<q.right&&r.bottom>q.top&&r.top<q.bottom)o.push(t.textContent.trim().slice(0,40))}}return o}""")
                for x in verdeckt: errs.append(f'Folie {season}: Adventskranz verdeckt Text – {x}')
                # Christbaumkugeln und Kakaotasse dürfen ebenfalls keinen Text verdecken
                deko = pg.evaluate("""()=>{const o=[],n=document.querySelectorAll('.slide').length;for(let i=0;i<n;i++){show(i);const ds=[...document.querySelectorAll('.sdkg circle,.sdcup > path')].map(e=>e.getBoundingClientRect()).filter(q=>q.width>8);const w=document.createTreeWalker(document.querySelector('.slide.active'),NodeFilter.SHOW_TEXT);let t;while(t=w.nextNode()){if(!t.textContent.trim())continue;const g=document.createRange();g.selectNodeContents(t);for(const r of g.getClientRects())if(r.width&&r.height<300&&ds.some(q=>r.right>q.left+4&&r.left<q.right-4&&r.bottom>q.top+4&&r.top<q.bottom-4))o.push(t.textContent.trim().slice(0,40))}}return o}""")
                for x in deko: errs.append(f'Folie {season}: Deko (Kugel/Tasse) verdeckt Text – {x}')
            except Exception as e:
                errs.append(f'Sichtbarkeit {season} per={per}: {e}')
    ctx.close()
    # Christbaumkugeln samt Faden dürfen das Datum oben nicht berühren (längstes Datum, größter Ausschlag bei Sturm)
    ctx = b.new_context(viewport={'width':1920,'height':1080}); pg = ctx.new_page()
    pg.route(re.compile(r'https://fonts\.(googleapis|gstatic)\.com/.*'), lambda r: r.fulfill(status=200, content_type='text/css', body=''))
    pg.route(re.compile(r'https://api\.open-meteo\.com/.*'), lambda r: r.fulfill(status=200, content_type='application/json', body='{"current":{"weather_code":3,"cloud_cover":50,"wind_speed_10m":5,"is_day":1}}'))
    try:
        pg.goto(f'{base}?sday=12-14&season=xm&hw=0&hold=1&manual=1', wait_until='load'); pg.wait_for_timeout(600)
        nah = pg.evaluate("""()=>{const d=document.getElementById('date');d.textContent='Donnerstag, 24. Dezember';const g=document.createRange();g.selectNodeContents(d);const q=g.getBoundingClientRect(),o=[],ks=[...document.querySelectorAll('.sdkg')];if(!ks.length)return['keine Kugeln gefunden'];ks.forEach((k,i)=>{k.style.animation='none';[-9,0,30].forEach(w=>{k.style.transform='rotate('+w+'deg)';k.querySelectorAll('path,circle').forEach(e=>{const r=e.getBoundingClientRect();if(r.right>q.left&&r.left<q.right&&r.bottom>q.top&&r.top<q.bottom)o.push('Kugel '+(i+1)+' bei '+w+' Grad')})})});return [...new Set(o)]}""")
        for x in nah: errs.append(f'Christbaumkugel verdeckt das Datum – {x}')
    except Exception as e:
        errs.append(f'Christbaumkugeln/Datum: {e}')
    ctx.close()
    # Kaminmoment-Folien: der Kamin darf keinen Text verdecken (alle Einträge an ihrem ersten Tag)
    ctx = b.new_context(viewport={'width':1920,'height':1080}); pg = ctx.new_page()
    # ?sday= kennt nur Monat und Tag und nimmt das laufende Jahr. Tests mit festem Datum geben ihr Jahr mit (&jahr=JJJJ),
    # sonst schlagen sie nach dem Jahreswechsel fehl. Wirkt nur hier im Check, nicht auf den TVs.
    pg.add_init_script("""(()=>{const m=location.search.match(/[?&]jahr=(\\d{4})/);if(!m)return;const R=Date,z=new R();z.setFullYear(+m[1]);const off=z-R.now();window.Date=class extends R{constructor(...a){if(a.length)super(...a);else super(R.now()+off)}static now(){return R.now()+off}}})()""")
    pg.route(re.compile(r'https://fonts\.(googleapis|gstatic)\.com/.*'), lambda r: r.fulfill(status=200, content_type='text/css', body=''))
    pg.route(re.compile(r'https://api\.open-meteo\.com/.*'), lambda r: r.fulfill(status=200, content_type='application/json', body='{"current":{"weather_code":3,"cloud_cover":50,"wind_speed_10m":5,"is_day":1}}'))
    for von in sorted({a['von'] for a in c.get('aktionen', []) if a.get('von') and a.get('kicker', '').startswith('Kamin')}):
        try:
            pg.goto(f'{base}?sday={von[5:]}&jahr={von[:4]}&season=xm&hw=0&hold=1&manual=1', wait_until='load')
            pg.wait_for_timeout(500)
            zu = pg.evaluate("""()=>{const o=[],all=[...document.querySelectorAll('.slide')];document.querySelectorAll('.slide.kam').forEach(s=>{show(all.indexOf(s));const k=s.querySelector('.kamf svg').getBoundingClientRect();const w=document.createTreeWalker(s,NodeFilter.SHOW_TEXT);let t;while(t=w.nextNode()){if(!t.textContent.trim()||t.parentElement.closest('.kamf'))continue;const g=document.createRange();g.selectNodeContents(t);for(const r of g.getClientRects())if(r.width&&r.right>k.left+10&&r.bottom>k.top&&r.top<k.bottom){o.push(t.textContent.trim().slice(0,40));break}}});return o}""")
            for x in zu: errs.append(f'Kaminmoment {von}: Kamin verdeckt Text – {x}')
        except Exception as e:
            errs.append(f'Kaminmoment {von}: {e}')
    # Schließtage-Vorschau: beide TVs zeigen kommende Schließtage aus zeiten.json (Testdaten nur für 2026/27)
    if '2026-12-24' in z.get('closed', []) and '2027-01-06' in z.get('closed', []):
        for url, muss in ((base.replace('training/', 'physio/') + '?sday=12-18&jahr=2026&hold=1&manual=1', '24.12.'), (base + '?sday=12-28&jahr=2026&hold=1&manual=1', '06.01.')):
            try:
                pg.goto(url, wait_until='load'); pg.wait_for_timeout(500)
                t = pg.evaluate("[...document.querySelectorAll('.slide')].map(s=>s.textContent).filter(t=>/Demnächst geschlossen|Geänderte Öffnungszeiten/.test(t)).join(' ')")
                if muss not in t: errs.append(f'Schließtage-Vorschau fehlt ({url.split("/")[-2]}, {muss})')
            except Exception as e:
                errs.append(f'Schließtage-Vorschau: {e}')
    # Wartebereich-TV: Quiz des Tages muss laufen, ohne Trainingslehre
    for a in [a for a in c.get('aktionen', []) if a.get('quiz') and a.get('von')][:1]:
        try:
            pg.goto(base.replace('training/', 'physio/') + f"?sday={a['von'][5:]}&jahr={a['von'][:4]}&hold=1&manual=1", wait_until='load'); pg.wait_for_timeout(500)
            n = pg.evaluate("document.querySelectorAll('.slide.qz2').length")
            if n != 1: errs.append(f"Wartebereich-TV {a['von']}: Quiz-Folie fehlt ({n})")
        except Exception as e:
            errs.append(f'Wartebereich-TV Quiz: {e}')
    # „Heute geöffnet“ auf beiden TVs: Status-Schild darf nicht über den Zeilenrand laufen (sonst verdeckt der Schneemann den Text).
    # Atem-Beschriftung: muss auch im Wartebereich mittig unter dem Kreis stehen
    for tv in ('training', 'physio'):
        try:
            pg.goto(base.replace('training/', tv + '/') + '?sday=12-14&season=xm&hw=0&hold=1&manual=1', wait_until='load'); pg.wait_for_timeout(500)
            for on in (False, True):
                for txt in ('Für heute geschlossen', 'Heute geschlossen', 'Jetzt geöffnet', 'Öffnet um 13:00 Uhr'):
                    ueber = pg.evaluate("([t,on])=>{const s=document.getElementById('tl').closest('.slide');show([...document.querySelectorAll('.slide')].indexOf(s));return Math.max(...[...document.querySelectorAll('#tl .tl-row')].map(r=>{const p=r.querySelector('.pill');p.textContent=t;p.className='pill'+(on?' on':'');return p.offsetLeft+p.offsetWidth-r.offsetLeft-r.offsetWidth}))}", [txt, on])
                    if ueber > 1: errs.append(f'{tv} Heute geöffnet: Schild „{txt}“ ragt {round(ueber)}px über den Rand')
            schief = pg.evaluate("[...document.querySelectorAll('.slide .blabel span')].filter(e=>!e.offsetWidth).map(e=>e.textContent)")
            for x in schief: errs.append(f'{tv}: Atem-Beschriftung nicht unter dem Kreis zentriert – {x}')
        except Exception as e:
            errs.append(f'{tv} Heute geöffnet: {e}')
    # Schild am Weihnachts-Teamfoto: passt zum Gruß der Titelfolie (nach dem 26.12. kein „Frohe Weihnachten“ mehr)
    for day, soll in (('12-14', 'Frohe Weihnachten'), ('12-25', 'Frohe Weihnachten'), ('12-28', 'Einen guten Rutsch'), ('01-05', 'Frohes neues Jahr')):
        try:
            pg.goto(f'{base}?sday={day}&season=xm&hw=0&hold=1', wait_until='load'); pg.wait_for_timeout(500)
            ist = pg.evaluate("(document.querySelector('.tmbase')||{}).textContent||''")
            if ist != soll: errs.append(f'Teamfoto-Schild {day}: „{ist}“ statt „{soll}“')
        except Exception as e:
            errs.append(f'Teamfoto-Schild {day}: {e}')
    # Titelfolie beider TVs: Gruß und Countdown müssen den 15-Sekunden-Takt überstehen (ohne manual=1, sonst fehlen sie im Wartebereich)
    for tv in ('training', 'physio'):
        for season, day, soll in (('au', '11-19', 'Advent'), ('xm', '12-14', 'Weihnachten'), ('xm', '12-28', 'Silvester'), ('xm', '01-05', '')):
            try:
                pg.goto(base.replace('training/', tv + '/') + f'?sday={day}&season={season}&hw=0&hold=1', wait_until='load'); pg.wait_for_timeout(500)
                lies = "()=>{const h=document.getElementById('hwcount');return [document.getElementById('motto').textContent,h.classList.contains('on')?h.textContent:'']}"
                vor = pg.evaluate(lies); pg.evaluate("tick()"); nach = pg.evaluate(lies)
                if season == 'xm' and vor[0] != nach[0]: errs.append(f'{tv} Titelfolie {day}: Gruß „{vor[0]}“ wird überschrieben durch „{nach[0]}“')
                if vor[1] != nach[1]: errs.append(f'{tv} Titelfolie {day}: Countdown „{vor[1]}“ wird überschrieben durch „{nach[1]}“')
                if (soll not in nach[1]) if soll else nach[1]: errs.append(f'{tv} Titelfolie {day}: Countdown „{nach[1]}“ passt nicht (erwartet: {soll or "keiner"})')
            except Exception as e:
                errs.append(f'{tv} Titelfolie {day}: {e}')
    # Mitmach-Folie: auf beiden TVs vorhanden, wenn es für den Tag Inhalte gibt
    for a in [a for a in c.get('aktionen', []) if a.get('mitmachen') and a.get('von')][:1]:
        for tv in ('training', 'physio'):
            try:
                pg.goto(base.replace('training/', tv + '/') + f"?sday={a['von'][5:]}&jahr={a['von'][:4]}&hold=1&manual=1", wait_until='load'); pg.wait_for_timeout(500)
                if pg.evaluate("document.querySelectorAll('.slide.mm').length") != 1: errs.append(f"{tv} {a['von']}: Mitmach-Folie fehlt")
            except Exception as e:
                errs.append(f'Mitmach-Folie {tv}: {e}')
    # Wartebereich-TV: Spruch der Titelfolie darf im Winter nicht im Schnee verschwinden
    try:
        pg.goto(base.replace('training/', 'physio/') + '?sday=12-14&season=xm&hw=0&hold=1&manual=1', wait_until='load')
        pg.wait_for_timeout(2500)
        u = pg.evaluate("()=>{const g=document.createRange();g.selectNodeContents(document.getElementById('motto'));return Math.round(g.getBoundingClientRect().bottom)}")
        if u > 1000: errs.append(f'Wartebereich-TV: Spruch unten verdeckt ({u}px > 1000px)')
    except Exception as e:
        errs.append(f'Wartebereich-TV: {e}')
    # Wartebereich-TV: Hinweis unter den Öffnungszeiten darf nicht hinter Schneehügel oder Tannenbaum liegen (ohne manual=1, sonst fehlt die Winterdeko)
    try:
        pg.goto(base.replace('training/', 'physio/') + '?sday=12-14&season=xm&hw=0&hold=1', wait_until='load'); pg.wait_for_timeout(500)
        pg.add_style_tag(content='*{animation:none!important;transition:none!important}')
        tief = pg.evaluate("""()=>{const f=document.querySelector('#week+.fine'),b=document.querySelector('.sdground');if(!f||!b)return 'Hinweis oder Schneehügel fehlt';show([...document.querySelectorAll('.slide')].indexOf(f.closest('.slide')));const g=document.createRange();g.selectNodeContents(f);const u=g.getBoundingClientRect().bottom,o=b.getBoundingClientRect().top;return u>o+8?Math.round(u)+'px > '+Math.round(o+8)+'px':''}""")
        if tief: errs.append(f'Wartebereich-TV Öffnungszeiten: Hinweis liegt im Schnee ({tief})')
    except Exception as e:
        errs.append(f'Wartebereich-TV Öffnungszeiten: {e}')
    ctx.close()
    # Beide TVs mit laufender Saisondeko (ohne manual=1, sonst fehlt sie): keine JS- oder Grafikfehler in der Konsole
    for tv in ('training', 'physio'):
        for season, day in (('au', '11-19'), ('xm', '12-14'), ('xm', '12-28')):
            ctx = b.new_context(viewport={'width':1920,'height':1080}); pg = ctx.new_page(); logs = []
            pg.route(re.compile(r'https://fonts\.(googleapis|gstatic)\.com/.*'), lambda r: r.fulfill(status=200, content_type='text/css', body=''))
            pg.route(re.compile(r'https://api\.open-meteo\.com/.*'), lambda r: r.fulfill(status=200, content_type='application/json', body='{"current":{"weather_code":3,"cloud_cover":50,"wind_speed_10m":5,"is_day":1}}'))
            pg.on('pageerror', lambda e: logs.append(str(e)))
            pg.on('console', lambda m: m.type == 'error' and logs.append(m.text))
            try:
                pg.goto(base.replace('training/', tv + '/') + f'?sday={day}&season={season}&hw=0&hold=1', wait_until='load'); pg.wait_for_timeout(800)
            except Exception as e:
                errs.append(f'{tv} Saisondeko {day}: {e}')
            for l in logs:
                if 'favicon' not in l: errs.append(f'{tv} Saisondeko {day}: Fehler in der Konsole – {l[:120]}')
            ctx.close()
    b.close()
srv.shutdown()
errs = list(dict.fromkeys(errs))
for w in warns: print('Hinweis:', w)
if errs:
    print('FEHLER:'); [print(' -', e) for e in errs]; sys.exit(1)
print('OK: content.json gültig, 8 Testtage x (PC+TV) ohne Fehler')
