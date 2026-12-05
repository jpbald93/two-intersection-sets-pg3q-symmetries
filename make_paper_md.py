#!/usr/bin/env python3
"""paper.tex -> PAPER.md (house markdown) for PaperTIV4.  Reproducible."""
import re, subprocess, sys

TEX = 'paper.tex'
RAW = '/tmp/tiv4_paper_raw.md'
OUT = 'PAPER.md'

subprocess.run(['pandoc', '-f', 'latex', '-t', 'markdown', '--wrap=preserve',
                TEX, '-o', RAW], check=True)
raw = open(RAW, encoding='utf8').read()
raw = re.sub(r'\n\[\^1\]:.*?\n(?:    .*\n)*', '\n', raw)

lines = raw.splitlines()
if lines and lines[0].startswith('*Final version'):
    k = 0
    while k < len(lines) and not lines[k].rstrip().endswith('*'):
        k += 1
    lines = lines[k+1:]
raw = '\n'.join(lines).lstrip()

num = {'Introduction': 1, 'Setting and statements': 2, 'Parameters for $q=9$': 3,
       'Sizes and plane sections for general odd square order': 4,
       'Further restrictions: Theorem B': 5, 'The case $q=25$': 6,
       'The case $q=9$: plane sections': 7,
       'The case $q=9$: collineations of prime order': 8,
       'The case $q=9$: the computations': 9, 'What the Lean tree checks': 10,
       'Verification': 11, 'Prior art and what is new': 12, 'Limits and open cases': 13}
sub = {'The theorem': '1.1', 'What is formalised in Lean': '1.2', 'What is not claimed': '1.3',
       'Computation A': '9.1', 'Computation B': '9.2', 'Results': '9.3'}

out = []
for line in raw.splitlines():
    m = re.match(r'^# (.+?)(?: \{.*\})?$', line)
    if m:
        t = m.group(1)
        if t == 'Abstract':
            out.append('## Abstract')
        elif t == 'Acknowledgements and use of AI':
            out.append('## Acknowledgements and use of AI')
        elif t in num:
            out.append(f'## {num[t]}. {t}')
        else:
            out.append('## ' + t)
        continue
    m = re.match(r'^## (.+?)(?: \{.*\})?$', line)
    if m:
        t = m.group(1)
        out.append(f'### {sub[t]} {t}' if t in sub else '### ' + t)
        continue
    out.append(line)
md = '\n'.join(out)

md = re.sub(r'^::: \{#.*?\.(?:lemma|proposition|theorem|corollary)\}\s*\n', '', md, flags=re.M)
md = re.sub(r'^::: (?:theoremA|theoremB|theoremC|theoremD|proof|remark|definition)\s*\n', '', md, flags=re.M)
md = re.sub(r'^:::.*$', '', md, flags=re.M)
md = re.sub(r'\*Theorem ([ABCD]) \d+\*\.', r'**Theorem \1.**', md)
md = re.sub(r'\*\*Theorem ([ABCD]) \d+\*\*\.', r'**Theorem \1.**', md)
md = re.sub(r'\[([^\]]*)\]\(#[^)]*\)\{[^}]*\}', r'\1', md)
md = re.sub(r'\[\\\[([^\]]*)\\\]\]\(#[^)]*\)\{[^}]*\}', r'\1', md)

tex = open(TEX, encoding='utf8').read()
keys = re.findall(r'\\bibitem\{([^}]+)\}', tex)
nummap = {k: i + 1 for i, k in enumerate(keys)}


def cite(m):
    nums, locs = [], []
    for p in [p.strip() for p in m.group(1).split(';')]:
        mm = re.match(r'@([A-Za-z0-9]+)(.*)', p)
        if not mm:
            continue
        k, loc = mm.group(1), mm.group(2).strip()
        if k in nummap:
            nums.append(nummap[k])
        if loc:
            locs.append(loc)
    s = ', '.join(str(x) for x in nums)
    return '[' + (s + ', ' + ', '.join(locs) if locs else s) + ']'


md = re.sub(r'\[(@[^\]]+)\]', cite, md)

title = ('# Symmetries of two-intersection sets with respect to lines in PG(3,q), q an odd square: '
         'general restrictions, the case q = 25, and a check for q = 9')
final = ''   # no title-block preamble: removed at Josh's request, 2026-12-05

md = md.lstrip()
i = md.index('\nJ. Bald, Cameron--Liebler')
head, refs = md[:i].rstrip(), [r for r in md[i:].strip().split('\n') if r.strip()]
body = head + '\n\n## References\n\n' + '\n'.join('* ' + r for r in refs) + '\n'
head_md = title + '\n\n' + (final + '\n\n' if final else '')
open(OUT, 'w', encoding='utf8').write(head_md + body)
print('PAPER.md', len(body), 'bytes,', len(refs), 'refs')
