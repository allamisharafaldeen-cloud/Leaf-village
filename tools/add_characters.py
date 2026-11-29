"""Add the characters waiting in new-characters/ to Tsunade's shop.

Each character is two files in new-characters/ with the same name:
  todoroki.jpg   the Gemini picture (full body on plain grey, like the others)
  todoroki.txt   a few lines, for example:
      name: Shoto Todoroki
      anime: My Hero Academia
      rarity: rare
      mission: reps 3000
  Optional lines: shelf (bonus or original), short name, mission name, hint, color (#rrggbb),
  effect (red, orange, gold, green, blue, purple or white: an effect of that colour that sticks out of the body
  goes to the aura layer).

The script cuts each picture (tools/make_guest.py), adds the form to leaf-engine.js (CUSTOM_FORMS) and its picture box
to index.html (GUEST_ART), keeps the original in guests/originals/, removes the two files from new-characters/ and
notes the character in new-characters/ADDED.md. Missions count from the day after the character is added.
If anything is wrong with any character, nothing at all is changed and the reasons are printed.
Run:  python3 tools/add_characters.py            (or --check to only read and check the files)
"""
import sys, os, re, json, datetime, glob
REPO = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
INBOX = os.path.join(REPO, 'new-characters')
RARITIES = ['common', 'uncommon', 'rare', 'epic', 'legendary']
EFFECTS = {   # colour rules for tools/make_guest.py trim_fx (R, G, B, mx = brightest channel, sat = saturation)
  'red':    '(R>190)&(G<130)&(B<130)&(sat>.45)',
  'orange': '(R>200)&(B<150)&((R-B)>110)&(sat>.5)',
  'gold':   '(R>200)&(G>150)&(B<150)&(sat>.3)&((R-B)>90)',
  'green':  '(G>190)&((G-R)>60)&((G-B)>60)',
  'blue':   '(B>170)&((B-R)>60)&(sat>.4)',
  'purple': '(B>150)&(R>120)&(G<110)&(sat>.35)',
  'white':  '(B>170)&((B-R)>12)&(mx>175)&(sat<.35)'}
EFFECTS['yellow'] = EFFECTS['gold']
MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
PIC = ('.jpg', '.jpeg', '.png', '.webp')

def engine_kinds():
    s = open(os.path.join(REPO, 'leaf-engine.js'), encoding='utf-8').read()
    block = s[s.index('const CUSTOM_KINDS = {'):s.index('};', s.index('const CUSTOM_KINDS = {'))]
    return {m.group(1): (m.group(2), m.group(3)) for m in re.finditer(r"'([a-z-]+)':\s*\{need:'((?:[^'\\]|\\.)*)', unit:'([^']*)'\}", block)}

def existing_ids():
    s = open(os.path.join(REPO, 'leaf-engine.js'), encoding='utf-8').read()
    return set(re.findall(r"\{id:'([a-z0-9]+)'", s)) | {f['id'] for f in custom_list(s)}

def custom_list(s):
    m = re.search(r'^const CUSTOM_FORMS = (\[.*\]); // CUSTOM-FORMS$', s, re.M)
    if not m: raise SystemExit('leaf-engine.js: the CUSTOM-FORMS line is missing')
    return json.loads(m.group(1))

def read_card(path):
    out = {}
    for line in open(path, encoding='utf-8-sig').read().splitlines():
        line = line.strip()
        if not line or line.startswith('#'): continue
        if ':' not in line: raise ValueError(f'this line has no ":" in it: "{line}"')
        k, v = line.split(':', 1); out[re.sub(r'[\s_-]+', ' ', k.strip().lower())] = v.strip()
    return out

def baghdad_today():
    return (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=3)).date()

def check_all():
    kinds = engine_kinds(); taken = existing_ids(); todo = []; problems = []
    cards = sorted(glob.glob(os.path.join(INBOX, '*.txt')))
    pics = [p for p in glob.glob(os.path.join(INBOX, '*')) if p.lower().endswith(PIC)]
    for p in pics:
        if not os.path.exists(os.path.splitext(p)[0] + '.txt'): problems.append(f'{os.path.basename(p)}: there is no {os.path.splitext(os.path.basename(p))[0]}.txt next to it')
    for card in cards:
        base = os.path.splitext(os.path.basename(card))[0]
        if base.upper() in ('README', 'ADDED', 'EXAMPLE'): continue
        tag = base + '.txt'
        fid = re.sub(r'[^a-z0-9]', '', base.lower())
        pic = next((p for p in pics if os.path.splitext(os.path.basename(p))[0] == base), None)
        try: c = read_card(card)
        except ValueError as e: problems.append(f'{tag}: {e}'); continue
        errs = []
        if not fid: errs.append('the file name needs letters or numbers (for example todoroki.txt)')
        elif fid in taken: errs.append(f'a character called "{fid}" is already in the shop: rename both files')
        if not pic: errs.append(f'there is no picture called {base}.jpg (or .png / .webp) next to it')
        for key in ('name', 'anime', 'rarity', 'mission'):
            if not c.get(key): errs.append(f'the "{key}:" line is missing')
        rar = c.get('rarity', '').lower()
        if rar and rar not in RARITIES: errs.append(f'rarity must be one of {", ".join(RARITIES)} (not "{rar}")')
        shelf = c.get('shelf', 'bonus').lower()
        if shelf not in ('bonus', 'original'): errs.append('shelf must be bonus or original')
        kind = goal = None
        if c.get('mission'):
            m = re.match(r'^([a-z-]+)\s+([\d,]+)$', c['mission'].lower())
            if not m or m.group(1) not in kinds: errs.append(f'mission must be one of the kinds in new-characters/README.md followed by a number, for example "reps 3000" (not "{c["mission"]}")')
            else:
                kind, goal = m.group(1), int(m.group(2).replace(',', ''))
                if goal < 1 or goal > 1000000: errs.append('the mission number must be between 1 and 1,000,000')
        eff = c.get('effect', '').lower()
        if eff and eff not in EFFECTS: errs.append(f'effect must be one of {", ".join(sorted(EFFECTS))}')
        col = c.get('color') or c.get('colour') or ''
        if col and not re.match(r'^#[0-9a-fA-F]{6}$', col): errs.append('color must look like #ff5a3c')
        for key in ('name', 'anime', 'short name', 'mission name', 'hint'):
            if len(c.get(key, '')) > 80: errs.append(f'"{key}" is too long (80 characters at most)')
        if errs: problems += [f'{tag}: {e}' for e in errs]; continue
        taken.add(fid)
        todo.append(dict(id=fid, base=base, card=card, pic=pic, c=c, kind=kind, goal=goal, rarity=rar, shelf=shelf, effect=eff, color=col))
    return todo, problems, kinds

def aura_colour(fid):
    from PIL import Image
    import numpy as np
    a = np.asarray(Image.open(os.path.join(REPO, 'guests', f'{fid}-aura.webp')).convert('RGBA')).astype(float)
    rgb, al = a[..., :3], a[..., 3]; mx = rgb.max(2); sat = (mx - rgb.min(2)) / np.maximum(mx, 1)
    sel = (al > 120) & (mx > 120) & (sat > .25)
    if sel.sum() < 200: return '#f2c14e'
    r, g, b = [int(v) for v in np.median(rgb[sel], axis=0)]
    return '#%02x%02x%02x' % (r, g, b)

def main():
    only_check = '--check' in sys.argv
    todo, problems, kinds = check_all()
    if problems:
        print('Nothing was added. Fix these and upload again:'); [print(' - ' + p) for p in problems]
        return 1
    if not todo: print('No characters waiting in new-characters/.'); return 0
    if only_check: print('All good:', ', '.join(t['id'] for t in todo)); return 0
    sys.path.insert(0, os.path.join(REPO, 'tools'))
    import make_guest as G
    from PIL import Image
    start = baghdad_today() + datetime.timedelta(days=1)
    from_s = start.isoformat(); from_txt = f'{start.day} {MONTHS[start.month - 1]}'
    eng_path, idx_path = os.path.join(REPO, 'leaf-engine.js'), os.path.join(REPO, 'index.html')
    eng = open(eng_path, encoding='utf-8').read(); idx = open(idx_path, encoding='utf-8').read()
    forms = custom_list(eng)
    ga_m = re.search(r'const GUEST_ART = (\{.*?\});\n', idx); art = json.loads(ga_m.group(1))
    log = []
    for t in todo:
        fid, c = t['id'], t['c']
        im = Image.open(t['pic']).convert('RGB')
        if im.height < 1400: print(f'{fid}: the picture is small ({im.width}x{im.height}); it will look soft on the stage. A full-size download looks better.')
        im = im.resize((round(im.width * 2528 / im.height), 2528), Image.LANCZOS)
        orig = os.path.join(REPO, 'guests', 'originals', f'{fid}.jpg'); im.save(orig, quality=95)
        if t['effect']: G.HAND[fid] = {'fx': EFFECTS[t['effect']]}
        box, face = G.build(fid, orig); art[fid] = box
        need, unit = kinds[t['kind']]
        need = need.replace("\\'", "'").replace('{n}', f"{t['goal']:,}") + f', counted from {from_txt}'
        form = {'id': fid, 'name': c['name'], 'world': c['anime'], 'color': (t['color'] or aura_colour(fid)).lower(),
                'mission': c.get('mission name') or 'Hidden Mission', 'hint': c.get('hint') or 'A mission of your own making.',
                'need': need, 'goal': t['goal'], 'unit': unit, 'from': from_s, 'kind': t['kind'], 'rarity': t['rarity'], 'shelf': t['shelf']}
        if c.get('short name'): form['short'] = c['short name']
        forms.append(form)
        print(f"{fid}: added ({t['rarity']}, {t['shelf']} shelf) · {need}", flush=True)
        log.append(f"- {start.isoformat()} · **{c['name']}** ({c['anime']}) · {t['rarity']} · {t['shelf']} shelf · {need}")
    eng = re.sub(r'^const CUSTOM_FORMS = \[.*\]; // CUSTOM-FORMS$', lambda m: 'const CUSTOM_FORMS = ' + json.dumps(forms, ensure_ascii=False) + '; // CUSTOM-FORMS', eng, flags=re.M)
    idx = idx.replace(ga_m.group(0), 'const GUEST_ART = ' + json.dumps(art) + ';\n')
    open(eng_path, 'w', encoding='utf-8').write(eng); open(idx_path, 'w', encoding='utf-8').write(idx)
    for t in todo: os.remove(t['card']); os.remove(t['pic'])
    added = os.path.join(INBOX, 'ADDED.md')
    head = '' if os.path.exists(added) else '# Characters added from this folder\n\n'
    with open(added, 'a', encoding='utf-8') as f: f.write(head + '\n'.join(log) + '\n')
    return 0

if __name__ == '__main__':
    sys.exit(main())
