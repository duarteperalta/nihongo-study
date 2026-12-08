#!/usr/bin/env python3
"""Compile grammar/*.txt (lesson DSL) into grammar.json and report problems."""
import json, re, sys, glob, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the source folder
FURI = re.compile(r'([0-9０-９一-龯㐀-䶿々〆ヶ]+)\[([^\]]+)\]')
BAD_BRACKET = re.compile(r'(^|[^0-9０-９一-龯㐀-䶿々〆ヶ])\[')
BLANK = '＿＿'

def kana(s):
    return FURI.sub(lambda m: m.group(2), s)

def plain(s):
    return FURI.sub(lambda m: m.group(1), s)

def check_text(s, where, errs):
    if BAD_BRACKET.search(s):
        errs.append(f'{where}: "[" not after kanji: {s}')
    if s.count('[') != s.count(']'):
        errs.append(f'{where}: unbalanced brackets: {s}')

def main():
    points, errs = [], []
    files = sorted(glob.glob(os.path.join(ROOT, 'grammar', 'l*.txt')))
    lesson, cur = None, None
    for f in files:
        for no, raw in enumerate(open(f, encoding='utf-8'), 1):
            line = raw.rstrip('\n').strip()
            where = f'{os.path.basename(f)}:{no}'
            if not line:
                continue
            tag, _, rest = line.partition(' ')
            fields = [x.strip() for x in rest.split(' | ')]
            if tag == 'L':
                lesson = int(rest); idx = 0; continue
            if tag == '@':
                idx += 1
                cur = {'id': f'{lesson}.{idx}', 'l': lesson, 't': fields[0], 's': fields[1] if len(fields) > 1 else '', 'x': '', 'e': [], 'q': []}
                points.append(cur); check_text(fields[0], where, errs); continue
            if cur is None:
                errs.append(f'{where}: content before first point'); continue
            for x in fields:
                check_text(x, where, errs)
            if tag == '=':
                cur['x'] = (cur['x'] + ' ' + rest).strip()
            elif tag == 'e':
                if len(fields) != 2: errs.append(f'{where}: example needs jp | en')
                cur['e'].append(fields[:2])
            elif tag == 'c':
                if len(fields) != 3: errs.append(f'{where}: choice needs 3 fields'); continue
                opts = [o.strip() for o in fields[1].split(' / ')]
                if len(opts) != 4: errs.append(f'{where}: choice needs 4 options, got {len(opts)}')
                if len(set(opts)) != len(opts): errs.append(f'{where}: duplicate options')
                if BLANK not in fields[0]: errs.append(f'{where}: no blank')
                cur['q'].append({'k': 'c', 's': fields[0], 'o': opts, 'en': fields[2]})
            elif tag == 't':
                if len(fields) != 3: errs.append(f'{where}: typed needs 3 fields'); continue
                ans = []
                for a in fields[1].split(' / '):
                    k = kana(a.strip()).replace(' ', '')
                    if re.search(r'[一-龯々]', k): errs.append(f'{where}: answer has kanji without reading: {a}')
                    if k not in ans: ans.append(k)
                if BLANK not in fields[0]: errs.append(f'{where}: no blank')
                pl = []
                for a in fields[1].split(' / '):
                    x = plain(a.strip()).replace(' ', '')
                    if x not in ans and x not in pl: pl.append(x)
                cur['q'].append({'k': 't', 's': fields[0], 'a': ans, 'ap': pl, 'en': fields[2]})
            elif tag == 'o':
                if len(fields) != 2: errs.append(f'{where}: order needs chunks | en'); continue
                ch = [c.strip() for c in fields[0].split(' / ')]
                if len(ch) < 3: errs.append(f'{where}: order needs 3+ chunks')
                if len(set(ch)) != len(ch): errs.append(f'{where}: duplicate chunks')
                cur['q'].append({'k': 'o', 'p': ch, 'en': fields[1]})
            else:
                errs.append(f'{where}: unknown tag {tag}')
    for p in points:
        if not p['x']: errs.append(f"{p['id']}: no explanation")
        if not p['e']: errs.append(f"{p['id']}: no example")
        if len(p['q']) < 2: errs.append(f"{p['id']}: fewer than 2 exercises")
    lessons = sorted({p['l'] for p in points})
    out = {'v': 1, 'points': points}
    with open(os.path.join(os.path.dirname(ROOT), 'data', 'grammar.json'), 'w', encoding='utf-8') as fh:
        json.dump(out, fh, ensure_ascii=False, separators=(',', ':'))
    nq = sum(len(p['q']) for p in points)
    print(f'lessons {lessons[0] if lessons else "-"}..{lessons[-1] if lessons else "-"} ({len(lessons)}), points {len(points)}, exercises {nq}')
    missing = [n for n in range(1, (lessons[-1] if lessons else 0) + 1) if n not in lessons]
    if missing: print('MISSING lessons', missing)
    for e in errs: print('ERR', e)
    return 1 if errs else 0

if __name__ == '__main__':
    sys.exit(main())
