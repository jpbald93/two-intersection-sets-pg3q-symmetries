#!/bin/sh
# Fast checks (a few minutes on one core).  Run after scripts/setup.sh.
set -e
HERE=$(cd "$(dirname "$0")/.." && pwd)
W=${1:-$HERE/work}
cd "$W"
python3 verify_planar.py "$HERE/data/planar_25_sets.txt"     # Theorem C data
python3 mod3.py | head -3                                     # GF(3) ranks of orbit models
python3 baer_classify.py | tail -10                           # Proposition 7.11 (9 fixed parts)
python3 odd_cases.py 7 60                                     # order 7: no invariant 35-section
python3 five_a.py 60                                          # order 5, Q+1+1
python3 symsearch.py 2,5 60 41                                # order 41
