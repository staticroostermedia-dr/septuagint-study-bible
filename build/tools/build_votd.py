#!/usr/bin/env python3
"""Daily Verses: build data/votd.json from build/votd/verses.tsv (ref<TAB>reason<TAB>source; 5 lines per calendar day, made by build/votd/pick.py).
Lines 5N-4 .. 5N (1-based) are shown on day N of a leap-year calendar (Jan 1 = 1, Feb 29 = 60, Mar 1 = 61 ... Dec 31 = 366), so a date
always gets the same five verses, in every year (1,830 verses, no repeats). Every ref must resolve to a verse in data/<book>/<ch>.json with Greek words and English
(LXX numbering, e.g. Ps 22:1 = Hebrew/English Ps 23:1). Latin comes from the content-checked Vulgate pairing (data/vp), if any (no Douay line).
Output: [[book, ch, verse, greek, english, latin], ...]"""
import json, os, re, sys
SITE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
D = os.path.join(SITE, 'data')
tsv = sys.argv[1] if len(sys.argv) > 1 else os.path.join(SITE, 'build', 'votd', 'verses.tsv')
rows = [l.rstrip('\n').split('\t') for l in open(tsv, encoding='utf-8') if l.strip()]
assert rows[0][:2] == ['ref', 'reason'], rows[0]
rows = rows[1:]
assert len(rows) == 366 * 5, len(rows)
books = {b['id']: b for b in json.load(open(os.path.join(D, 'books.json')))}
vulmap = json.load(open(os.path.join(D, 'vulmap.json'), encoding='utf-8'))
VUL_OVERRIDE = {
    '1Kgs 5:17': ('1KI', 5, '3'),
    '1Thess 4:15': ('1TH', 4, '14'),
    '2Cor 1:24': ('2CO', 1, '23'),
    'Bar 3:37': ('BAR', 3, '38'),
    'Dan 3:55': ('DAN', 3, '54'),
    'Dan 3:78': ('DAN', 3, '77'),
    'Dan 4:9': ('DAN', 4, '6'),
    'Dan 6:22': ('DAN', 6, '21'),
    'Dan 6:23': ('DAN', 6, '22'),
    'Eccl 7:16': ('ECC', 7, '17'),
    'Eccl 7:20': ('ECC', 7, '21'),
    'Exod 8:23': ('EXO', 8, '27'),
    'Exod 39:22': ('EXO', 39, '42'),
    'Isa 64:3': ('ISA', 64, '4'),
    'Isa 64:8': ('ISA', 64, '9'),
    'Jdt 6:19': ('JDT', 6, '15'),
    'Jdt 7:24': ('JDT', 7, '13'),
    'Jdt 7:28': ('JDT', 7, '19'),
    'Jdt 8:16': ('JDT', 8, '15'),
    'Jdt 8:27': None,
    'Jdt 8:29': None,
    'Jdt 8:33': ('JDT', 8, '32'),
    'Jdt 9:11': ('JDT', 9, '16'),
    'Jdt 11:8': ('JDT', 11, '6'),
    'Jdt 13:19': ('JDT', 13, '25'),
    'Jdt 16:13': ('JDT', 16, '15'),
    'Jdt 16:17': ('JDT', 16, '20'),
    'Jdt 16:19': ('JDT', 16, '23'),
    'Jer 9:3': ('JER', 9, '4'),
    'Jer 9:8': ('JER', 9, '9'),
    'Jer 27:4': ('JER', 50, '4'),
    'Jer 28:5': ('JER', 51, '5'),
    'Jer 28:10': ('JER', 51, '10'),
    'Jer 28:15': ('JER', 51, '15'),
    'Jer 30:10': ('JER', 49, '16'),
    'Jer 36:11': ('JER', 29, '11'),
    'Jer 37:17': ('JER', 30, '17'),
    'Jer 38:3': ('JER', 31, '3'),
    'Jer 38:7': ('JER', 31, '7'),
    'Jer 38:23': ('JER', 31, '23'),
    'Jer 38:31': ('JER', 31, '31'),
    'Jer 38:33': ('JER', 31, '33'),
    'Jer 39:27': ('JER', 32, '27'),
    'Jer 43:7': ('JER', 36, '7'),
    'Jer 46:18': ('JER', 39, '18'),
    'Jer 49:11': ('JER', 42, '11'),
    'Jer 51:21': ('JER', 44, '21'),
    'Job 40:8': ('JOB', 40, '3'),
    'Mark 9:50': ('MRK', 9, '49'),
    'Prov 24:61': ('PRO', 31, '9'),
    'Prov 31:10': ('PRO', 31, '10'),
    'Ps 10:5': ('PSA', 10, '6'),
    'Sir 1:1h': ('SIR', 1, '1'),
    'Sir 1:14': ('SIR', 1, '16'),
    'Sir 1:18': ('SIR', 1, '22'),
    'Sir 1:20': ('SIR', 1, '25'),
    'Sir 1:27': ('SIR', 1, '34'),
    'Sir 2:11': ('SIR', 2, '13'),
    'Sir 3:30': ('SIR', 3, '33'),
    'Sir 4:11': ('SIR', 4, '12'),
    'Sir 4:17': ('SIR', 4, '19'),
    'Sir 7:18': ('SIR', 7, '20'),
    'Sir 7:21': ('SIR', 7, '23'),
    'Sir 7:36': ('SIR', 7, '40'),
    'Sir 14:20': ('SIR', 14, '22'),
    'Sir 18:13': ('SIR', 18, '12'),
    'Sir 19:20': ('SIR', 19, '18'),
    'Sir 21:13': ('SIR', 21, '16'),
    'Sir 24:3': ('SIR', 24, '5'),
    'Sir 27:17': ('SIR', 27, '19'),
    'Sir 31:13': ('SIR', 34, '14'),
    'Sir 31:15': ('SIR', 34, '17'),
    'Sir 36:3': ('SIR', 33, '3'),
    'Sir 36:22': ('SIR', 36, '19'),
    'Sir 41:14': ('SIR', 41, '17'),
    'Sir 43:27': ('SIR', 43, '29'),
    'Sir 45:26': None,
    'Sir 46:15': ('SIR', 46, '18'),
    'Sir 47:8': ('SIR', 47, '9'),
    'Sir 50:27': ('SIR', 50, '29'),
    'Sir 51:26': ('SIR', 51, '34'),
    'Sir 51:29': ('SIR', 51, '37'),
    'Tob 4:5': ('TOB', 4, '6'),
    'Tob 4:7h': ('TOB', 4, '16'),
    'Tob 7:18': ('TOB', 7, '20'),
    'Tob 8:17': ('TOB', 8, '19'),
    'Tob 12:11': ('TOB', 12, '7'),
    'Tob 13:7': ('TOB', 13, '9'),
    'Tob 13:13': ('TOB', 13, '17'),
    'Tob 14:9': ('TOB', 14, '10'),
    'Zech 2:14': ('ZEC', 2, '10'),
    'Zech 2:17': ('ZEC', 2, '13'),
}
def vul_text(vb, vc, vv):
    p = os.path.join(D, 'vul', vb, str(vc) + '.json')
    if not os.path.exists(p): return ''
    for y in json.load(open(p, encoding='utf-8')):
        if str(y[0]) == str(vv) and y[1]: return y[1]
    return ''
out, seen, bad = [], set(), []
for ref, why, *_ in rows:
    m = re.fullmatch(r'(\S+) (\d+):(\w+)', ref)
    if not m or m.group(1) not in books: bad.append(ref); continue
    b, c, v = m.groups()
    if ref in seen: bad.append('dup ' + ref); continue
    seen.add(ref)
    p = os.path.join(D, b, c + '.json')
    vs = {x[0]: x for x in json.load(open(p, encoding='utf-8'))} if os.path.exists(p) else {}
    x = vs.get(v)
    if not x or not x[1] or not x[2]: bad.append(ref); continue
    gk = ' '.join(t[0] for t in x[1])
    la = ''
    vpp = os.path.join(D, 'vp', b, c + '.json')
    if os.path.exists(vpp):
        pm = json.load(open(vpp, encoding='utf-8')).get(v)
        if pm: la = vul_text(pm[0], pm[1], pm[2])
    if ref in VUL_OVERRIDE:
        ov = VUL_OVERRIDE[ref]
        la = vul_text(*ov) if ov else ''
    elif not la:
        for entry in vulmap.get(f'{b}/{c}', []):
            la = vul_text(entry[0], entry[1], v)
            if la: break
    out.append([b, c, v, gk, x[2], la])
if bad: sys.exit('REFUSED: unresolved refs: ' + ', '.join(bad))
json.dump(out, open(os.path.join(D, 'votd.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print(len(out), 'verses →', os.path.join(D, 'votd.json'), os.path.getsize(os.path.join(D, 'votd.json')), 'bytes;', sum(1 for o in out if o[5]), 'with Latin')
