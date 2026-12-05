import os, json, re, sys, time, requests
from concurrent.futures import ThreadPoolExecutor

ROOT = '/home/work/.genteam/agents/agent_r7dvtqfv8ctz/AFM/PaperTIV4'
TEX = os.path.join(ROOT, 'supplement/pg39-supplement/paper.tex')
cfg = json.load(open('/home/work/.config/opencode/opencode.json'))
llm = cfg['provider']['genspark-llm-proxy']['options']
gem = cfg['provider']['genspark-gemini-proxy']['options']

t = open(TEX).read()
starts = [m.start() for m in re.finditer(r'\\section\{', t)]
bib = t.find('\\begin{thebibliography}')
if bib < 0:
    bib = len(t)
starts.append(bib)
secs = []
for i in range(len(starts) - 1):
    sec = t[starts[i]:starts[i + 1]]
    sec = re.sub(r'\n{3,}', '\n\n', sec)
    secs.append(sec)

CONTEXT = ("Paper: J. Bald, draft v4, two-intersection sets w.r.t. lines in PG(3,q), q an odd square. "
           "Claims: (A) sizes/plane sections for all odd square q and restrictions on collineations of order p, "
           "spread type, odd prime order | q^2+1; (B) Singer-type on a plane, homologies, Baer involutions; "
           "(5.1) no order-7 collineation at q=25, order 43 at q=49; (C) plane-section classification at q=9; "
           "(D) trivial stabiliser in PGammaL(4,9), two computations. Prior art: sizes = Tallini Scafati; "
           "PG(2,9) classification = Penttila-Royle 1995 (3 of 26, 7 of 35; orders 80,26,16 / 64,40,32,32,16,16,2); "
           "q=9 non-existence = Marshall 2026 (unrefereed). Review correctness and overclaims, not style.\n\n")

CHECKS = [
 "Part 1 (Introduction). Check: every prior-art statement (Tallini Scafati, Calderbank-Kantor, Ihringer, Gavrilyuk-Matkin, Marshall, Penttila-Royle) for accuracy; the sentence 'a search of arXiv, Zenodo and GitHub found no other work on this case'; whether the abstract and the paragraph after Theorem A overclaim the sizes/plane sections as new when they are Tallini Scafati's; whether 'the first open case is q=25' is correctly conditional on Marshall.",
 "Part 2 (Parameters for q=9). Check: Lemma 2.1 standard equations and the t_in/t_out formulae; Lemma 2.2's plane-section argument (the 9 = 0 mod n-m step and the quadratic); Proposition 2.3's enumeration, especially the exclusion of type (0,3) by Cossu and Ball-Blokhuis-Mazzocca, and the claim that a first-kind plane needs c in {2,5} cap {0,10}; Table 1 numbers; Corollary 2.4's character sum; Lemma 2.5's Cameron-Liebler parameter; Lemma 2.6's a = |K cap l| versus 3+|K cap l|; Lemma 2.7's 3-rank 590 and dimension 230.",
 "Part 3 (Sections 3-4, general q). Check: the two sizes and planar sizes; Remark 3.3 (subgroup of order q+s+1 of a Singer cycle has q-s+1 orbits which are Baer subplanes partitioning the plane, and all 203490 unions of 8 are type (8,13)); the proof of Theorem A(1),(2),(3), including the divisibility identities at the end of A(3); Remark 3.4's field-automorphism argument (p | 2e first for q=3^6, r | 2e); Theorem B(1),(2),(3),(4): every congruence and every count, especially B(2)'s Lambda = m(q+1) derivation and m+s[P0 in K], B(4)'s v(c) counting and the conclusion N_odd = (s+1)b or (s+1)b+s^2 and N_odd(pi)-x_pi in {0,s}; Remark 4.1.",
 "Part 4 (Section 5, q=25). Check: the prime list 2,3,5,7,13,31,313; the 313 orbit model (52 point orbits, 1302 line orbits, 990 distinct conditions) and its infeasibility claim; the order-31 discussion (21 Baer subplanes, 8 of 21, 203490 unions, the normaliser Z21 semidirect <4> of order 63 with 3240 orbits, and Z21 semidirect <5> of order 126 with 1656 orbits); Proposition 5.1 in full: the Singer model Z651, H = 93 Z651, |S|=39, the projection to Z93, n_k in {0..3}, An = 4*1 mod 5, rank 16 over F5, 4^15 choices, 199299 vectors, 2163 orbits, the lift infeasibility; the positive control; the 41, 13 and 3 cases; Remark 5.2 for q=49, 81, 121.",
 "Part 5 (Section 6, q=9 plane sections). Check: Theorem 6.1's ten classes and Table 2 (element counts and fixed points must sum to |Stab|-1 and be consistent with the stated orders); the normal-form method and the blocking argument; Remark 6.2's 2940 and 2562; Proposition 6.3's 24012 and 7452 derivations from the class data, including the homology count 91*81=7371 and the Baer count 7560, the 19 and 6 orbits; Corollary 6.4.",
 "Part 6 (Section 7, q=9 prime orders). Check: |PGL(4,9)| = 2^12 3^12 5^2 7 13 41 and index 2; Table 3's fixed points/lines and orbit counts; Proposition 7.1's classification (quartic for 41, cubic times x-1 for 7,13, 5a/5b/5c, three Jordan types for 3, 2a/2b/2c/2d) including the Hilbert 90 step; Propositions 7.2 and 7.4; Lemma 7.5's congruences; Corollary 7.6's 213 unions; Lemmas 7.7, 7.8, 7.9, 7.10 (the c+2j in {2,5} table, the b(b-10)=4n3 identity), Proposition 7.11's nine sets and the b values {0,10,18,20,26} / {1,9,19,27}.",
 "Part 7 (Section 8, computations). Check: Computation A's three encodings and Computation B's reductions are described accurately and do not claim more than they prove; the DRAT claims and the note that proofs were deleted; Table 4's every row, especially 2a's 27+35 subcases and 2d's 5+8 with DRAT and b=1 separately; the positive controls; Theorem 8.1's deduction from Proposition 2.3, 7.1 and Table 4; whether 'share no code' is true given the supplement's shared geometry modules.",
 "Part 8 (Sections 9-10 and references). Check: Section 9's Lean claims (Lean 4.25, core only, decide and grind, 15 s) against what a 346-line arithmetic file can prove (no geometry); the claim 'the arithmetic content is formalised'; Section 10's relation to Marshall (does it overclaim independence or priority?), the PG(4,q) claim citing [2], Proposition 10.1's counts 11340/9882 and 69 problems and 648 free points, the 'dimension 131' claim; the reference list (Gavrilyuk-Matkin J. Combin. Des. 26 (2018), KLPR Des. Codes Cryptogr. 93 (2025), Marshall's DOI and repo).",
]

PARTS = [secs[0], secs[1], secs[2] + secs[3], secs[4], secs[5], secs[6], secs[7], secs[8] + secs[9]]
NAMES = ['p1', 'p2', 'p3', 'p4', 'p5', 'p6', 'p7', 'p8']


def prompt(i):
    return (CONTEXT + CHECKS[i] + "\n\nAnswer with a findings table only: | # | location | severity "
            "(BLOCKER/MAJOR/MINOR/NIT) | what is wrong | why | fix |, then one line 'VERDICT: '. "
            "If you find nothing in this part, say so; do not invent errors. Under 900 words.\n\n" + PARTS[i])


def call(model, body):
    if model == 'gemini-4-argon':
        b = {"contents": [{"role": "user", "parts": [{"text": body}]}],
             "generationConfig": {"maxOutputTokens": 20000,
                                  "thinkingConfig": {"thinkingBudget": 8000}}}
        url = 'https://www.genspark.ai/api/llm_proxy/gemini/v1beta/models/gemini-4-argon:generateContent'
        r = requests.post(url, headers={'x-goog-api-key': gem['apiKey']}, json=b, timeout=1200)
        j = r.json()
        out = ''
        for c in j.get('candidates', []):
            for p in c.get('content', {}).get('parts', []):
                out += p.get('text') or ''
        return out
    b = {"model": model, "messages": [{"role": "user", "content": body}],
         "max_tokens": 9000 if model == 'gpt-6.2-astra' else 8000, "stream": False}
    r = requests.post(llm['baseURL'] + '/chat/completions',
                      headers={'Authorization': 'Bearer ' + llm['apiKey']}, json=b, timeout=1200)
    j = r.json()
    return j['choices'][0]['message']['content'] if 'choices' in j else json.dumps(j)[:500]


def job(args):
    model, i = args
    out = os.path.join(ROOT, 'reviews', f'raw_{model.replace("/", "_")}_{NAMES[i]}.md')
    t0 = time.time()
    try:
        txt = call(model, prompt(i))
    except Exception as e:
        txt = f'ERROR {e}'
    open(out, 'w').write(txt)
    return model, NAMES[i], len(txt), round(time.time() - t0)


if __name__ == '__main__':
    models = sys.argv[1:] or ['gpt-6.2-astra', 'claude-opus-4-5', 'gemini-4-argon']
    jobs = [(m, i) for m in models for i in range(7)]
    os.makedirs(os.path.join(ROOT, 'reviews'), exist_ok=True)
    with ThreadPoolExecutor(max_workers=7) as ex:
        for res in ex.map(job, jobs):
            print(*res, flush=True)
