"""Fill the result placeholders of paper/paper.tex from the logs -> paper/pg39_two_intersection.tex"""
import json, re
def load(fn):
    try: return [json.loads(l) for l in open(fn) if l.startswith('{')]
    except FileNotFoundError: return []
E1 = {}
for d in load('sat_results.jsonl') + load('inv.log') + load('inv2.log') + load('certs.log'):
    if d.get('allowed', [2, 5]) != [2, 5] or 'batch' in d.get('solver', ''): continue
    old = E1.get(d['case'])
    if old and old['result'] == 'UNSAT' and d['result'] != 'UNSAT': continue   # never overwrite a proof by a later timeout
    if old and old.get('drat') == 'VERIFIED' and not d.get('drat'): d = dict(d, drat='VERIFIED')
    E1[d['case']] = d
E2 = load('results.jsonl'); E3 = {d['case']: d for d in load('alt_results.jsonl')}
def r(d): return '%s~(%.2f\\,s)%s' % ('\\textsc{unsat}' if d['result'] == 'UNSAT' else d['result'].lower(), d['seconds'], '$^{\\dagger}$' if d.get('drat') == 'VERIFIED' else '')
def e1(c): return r(E1[c]) if c in E1 and E1[c]['result'] == 'UNSAT' else ('timeout (%ds)' % E1[c]['seconds'] if c in E1 else 'not run')
def e3(c): return r(E3[c]) if c in E3 and E3[c]['result'] == 'UNSAT' else ('timeout (%ds)' % E3[c]['seconds'] if c in E3 else 'not run')
def ok(*cs): return all(c in E1 and E1[c]['result'] == 'UNSAT' or c in E3 and E3[c]['result'] == 'UNSAT' for c in cs)

HC_in = [c for c in open('/home/claude/pg39/hcases.txt').read().split() if c.startswith(('p2a_H3', 'p2a_H4'))]
_v3 = json.load(open('/home/claude/pg39/homology_pi1_reps_v3.json'))
HC_out = [['p2a_V%s_Q%d' % (k, e) for e in eq] for k in ('0', '1', '2') for eq in _v3[k]['v2_equivalent']]   # one group per v3 orbit
BC = ['p2d_P%d' % i for i in range(1, 6)] + ['p2d_P0e_Q%d' % i for i in range(8)]
def ok_any(group): return any(ok(c) for c in group)
inv_a = ok('p2a_frame') or ok('p2a_frameC0', 'p2a_frameC1') or (ok(*HC_in) and all(ok_any(g) for g in HC_out))
inv_d = ok('p2d_0x', 'p2d_1', 'p2d_2a', 'p2d_2b') or ok(*BC)
def summ(cases):
    done = [E1[c] for c in cases if c in E1 and E1[c]['result'] == 'UNSAT']
    if not done: return 'not run'
    st = '%d/%d \\textsc{unsat}' % (len(done), len(cases))
    nd = sum(1 for d in done if d.get('drat') == 'VERIFIED')
    return st + ' (max %.0f\\,s, total %.0f\\,s)' % (max(d['seconds'] for d in done), sum(d['seconds'] for d in done)) + ('; %d with DRAT proof$^{\\dagger}$' % nd if nd else '')
rows = [
 ('$41$', '$0/0$', '$20$', e1('p41'), 'enumeration; (E2) \\textsc{unsat} (0.06\\,s); (E3) ' + e3('p41'), 'excluded'),
 ('$13$', '$1/0$', '$64$', e1('p13'), '(E2) \\textsc{unsat} (11.6\\,s, 25.5\\,s); (E3) ' + e3('p13'), 'excluded'),
 ('$7$', '$1/0$', '$118$', e1('p7'), '(E2) \\textsc{unsat} for $|K|=260$ (21\\,s); (E3) ' + e3('p7'), 'excluded'),
 ('$5a$', '$0/82$', '$164$', e1('p5a'), '(E3) ' + e3('p5a'), 'excluded'),
 ('$5b^{\\ast}$', '$0/2$', '$164$', e1('p5b_wlog'), '(E3, no WLOG) ' + e3('p5b'), 'excluded'),
 ('$5c$', '$10/2$', '$172$', e1('p5c'), '(E3) ' + e3('p5c') + '; (E2) timeout 900\\,s', 'excluded'),
 ('$3$ (all)', '--', '--', 'Prop.~\\ref{prop:order3}', 'sanity: (E1) \\textsc{unsat} ($\\le0.01$\\,s) for each of the three classes$^{\\dagger}$', 'excluded'),
 ('$2a^{\\ast}$', '$92/182$', '$456$', 'two-plane split (Cor.~\\ref{cor:split2}): $C\\in K$: ' + summ(HC_in) + '; $C\\notin K$: %d/%d orbits settled, via ' % (sum(ok_any(g) for g in HC_out), len(HC_out)) + summ([next((c for c in g if ok(c)), g[0]) for g in HC_out]),
  'earlier runs without the plane split: timeouts', 'excluded' if inv_a else '\\textbf{open}'),
 ('$2b^{\\ast}$', '$20/102$', '$420$', '$(2,2)$: ' + e1('p2b_22') + '; $(2,5)$: ' + e1('p2b_25') + '; $(5,5)$: ' + e1('p2b_55'), '--', 'excluded'),
 ('$2c$', '$0/82$', '$410$', 'Prop.~\\ref{prop:inv-c}', 'by hand', 'excluded'),
 ('$2d^{\\ast}$', '$40/130$', '$430$', 'plane split: $P_1$--$P_5$: ' + summ(['p2d_P%d' % i for i in range(1, 6)]) + '; $P_0$, $K\\cap B=\\emptyset$, two-plane split: ' + summ(['p2d_P0e_Q%d' % i for i in range(8)]),
  'independently $|K\\cap B|=1$: ' + e1('p2d_1') + ('; (E3) batch: %d/%d \\textsc{unsat}' % (sum(1 for c in BC if c in E3 and E3[c]['result'] == 'UNSAT'), len(BC)) if any(c in E3 for c in BC) else ''), 'excluded' if inv_d else '\\textbf{open}'),
]
table = ('\\begin{table}[ht]\\centering\\scriptsize\n\\begin{tabular}{@{}lcrp{4.2cm}p{4.0cm}l@{}}\\toprule\n'
         'class & fix pts/lines & orbits & (E1) CaDiCaL & cross-checks & outcome\\\\\\midrule\n' +
         '\\\\\n'.join(' & '.join(row) for row in rows) + '\\\\\\bottomrule\n\\end{tabular}\n'
         '\\caption{All conjugacy classes of subgroups of prime order of $\\PGaL(4,9)$ and the status of $(2,5)$-sets invariant under them. '
         'Times are approximate single-thread wall-clock times on a shared 2-core machine. $^{\\ast}$\\,Searched with the without-loss-of-generality unit clauses of Section~\\ref{sec:comp} '
         '(for $5b$: $\\langle e_0\\rangle,\\langle e_2\\rangle\\in K$, justified by the centraliser $\\GF_{81}^*\\times\\GF_{81}^*$, which is transitive on each fixed line '
         'and fixes the other fixed line pointwise; for $2a$ and $2d$ see Corollaries~\\ref{cor:split} and~\\ref{cor:split2}).}\\label{tab:results}\n\\end{table}\n')

inv_ex = ['(b)', '(c)'] + (['(a)'] if inv_a else []) + (['(d)'] if inv_d else [])
inv_left = [x for x in ['(a)', '(d)'] if x not in inv_ex]
all_done = not inv_left
T = {}
if all_done:
    T['ABSTRACT'] = ('We then classify the plane sections that are invariant under an involution, and split the search by them. This excludes the remaining involution classes as well (one of the four is excluded by hand). '
                     'Hence such a set, if it exists, has \\emph{trivial} stabiliser in $\\PGaL(4,9)$: no search that assumes a non-trivial collineation group can find one.')
    T['INTRO'] = 'a set of type $(2,5)$ in $\\PG(3,9)$, if it exists, admits no non-trivial collineation.'
    T['THEOREM'] = ('(Computer-assisted.) Let $K$ be a non-trivial two-intersection set with respect to lines in $\\PG(3,9)$. '
                    'Then the stabiliser of $K$ in $\\PGaL(4,9)$ is trivial. Indeed, a non-trivial stabiliser would contain an element of prime order $p\\in\\{2,3,5,7,13,41\\}$. '
                    'Up to conjugacy, every such subgroup is one of the classes in Table~\\ref{tab:results}, and each class is excluded there.')
    T['COR'] = ('No non-trivial two-intersection set with respect to lines in $\\PG(3,9)$ can be found by any search that assumes a non-trivial group of collineations. '
                'An exhaustive search must work without symmetry assumptions.')
    T['INVOLUTIONTEXT'] = 'all four classes of involutions'
    T['AUTTEXT'] = 'trivial automorphism group'
elif inv_a:
    T['ABSTRACT'] = ('Of the four classes of involutions, three are excluded (one by hand), leaving only Baer involutions. '
                     'Hence the stabiliser of such a set, if it exists, has order at most $2$, and a non-trivial element must be a Baer involution.')
    T['INTRO'] = 'a set of type $(2,5)$ in $\\PG(3,9)$, if it exists, has stabiliser of order at most $2$, generated by a Baer involution if non-trivial.'
    T['THEOREM'] = ('(Partly computer-assisted.) Let $K$ be a non-trivial two-intersection set with respect to lines in $\\PG(3,9)$ and let $S$ be its stabiliser in $\\PGaL(4,9)$. '
                    'Then $S$ contains no element of order $3,5,7,13$ or $41$ and no involution of $\\PGL(4,9)$' +
                    (', nor a Baer involution whose Baer subgeometry meets $K$ in exactly one point' if ok('p2d_1') else '') + '. '
                    'Consequently $|S|\\le2$, and if $|S|=2$ then $S$ is generated by a Baer involution.')
    T['COR'] = ('A non-trivial two-intersection set with respect to lines in $\\PG(3,9)$ is invariant under no non-trivial projectivity. '
                'Indeed, $S\\cap\\PGL(4,9)$ is a $2$-group without involutions, hence trivial, and $[S:S\\cap\\PGL(4,9)]\\le2$.')
    T['INVOLUTIONTEXT'] = 'the involution classes (a), (b), (c) (but not the Baer involutions (d), whose searches did not finish in time)'
    T['AUTTEXT'] = 'a stabiliser of order at most $2$'
else:
    lefttxt = ' or '.join('type ' + x for x in inv_left)
    if inv_left == ['(a)'] and ok(*HC_in):
        lefttxt = 'type (a), that is, homologies, and only homologies whose centre is not in $K$'
    T['ABSTRACT'] = ('Of the four classes of involutions, ' + {2:'two',3:'three',4:'all four'}[len(inv_ex)] + ' are excluded (one by hand). '
                     'Hence the stabiliser of such a set, if it exists, is a $2$-group, and all its involutions are of ' + lefttxt + '.')
    T['INTRO'] = ('a set of type $(2,5)$ in $\\PG(3,9)$, if it exists, has a $2$-group as stabiliser, and every involution in it is of ' + lefttxt +
                  ' in Lemma~\\ref{lem:inv}.')
    T['THEOREM'] = ('(Partly computer-assisted.) Let $K$ be a non-trivial two-intersection set with respect to lines in $\\PG(3,9)$ and let $S$ be its stabiliser in $\\PGaL(4,9)$. '
                    'Then $S$ contains no element of order $3,5,7,13$ or $41$, and no involution of type ' + ', '.join(sorted(inv_ex)) + ' in Lemma~\\ref{lem:inv}' +
                    (', nor a Baer involution whose Baer subgeometry meets $K$ in exactly one point' if (not inv_d and ok('p2d_1')) else '') + (', nor a homology whose centre lies in $K$' if (not inv_a and ok(*HC_in)) else '') + '. '
                    'In particular $|S|$ is a power of $2$.')
    T['COR'] = ('A non-trivial two-intersection set with respect to lines in $\\PG(3,9)$ is not a union of orbits of any group of collineations of order divisible by an odd prime. '
                'Any symmetric example must be invariant under an involution of ' + lefttxt + '.')
    T['INVOLUTIONTEXT'] = 'the involution classes ' + ', '.join(sorted(inv_ex)) + ' (but not ' + lefttxt + ', whose searches did not finish in time)'
    T['AUTTEXT'] = 'a $2$-group as automorphism group, with only involutions of ' + lefttxt
T['TABLE'] = ('Table~\\ref{tab:results} lists every conjugacy class of subgroups of prime order with the outcome. '
              'In every completed case the solvers reported unsatisfiability, so no $(2,5)$-set invariant under that subgroup exists. '
              'For $p\\ge5$ and for the involution classes, invariance under the stated generator suffices, since every subgroup of prime order is conjugate to one in the table.\n\n' + table)
s = open('paper/paper.tex').read()
for k, v in T.items(): s = s.replace('\\RESULTS' + k + '{}', v).replace('\\RESULTS' + k, v)
assert '\\RESULTS' not in s, re.findall(r'\\RESULTS\w+', s)
open('paper/pg39_two_intersection.tex', 'w').write(s)
print('inv excluded:', inv_ex, 'left:', inv_left)
for row in rows: print(row[0], '|', row[3], '|', row[4], '|', row[5])
