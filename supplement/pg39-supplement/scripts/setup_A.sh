#!/bin/sh
# Computation A: create a working directory, rewrite the development path (/home/claude/pg39) to it,
# and build the PG(3,9) cache pg39.pkl.  Usage: sh scripts/setup_A.sh [workdir]
# DRAT checking (sat_inv.py) needs drat-trim (github.com/marijnheule/drat-trim); set DRAT_TRIM to its path
# before running this script (default: drat-trim on PATH).
set -e
HERE=$(cd "$(dirname "$0")/.." && pwd)
W=${1:-$HERE/workA}
mkdir -p "$W"
cp "$HERE"/computation_A/*.py "$HERE"/computation_A/*.json "$HERE"/computation_A/*.txt \
   "$HERE"/computation_A/*.sh "$HERE"/computation_A/*.jsonl "$W"/
cd "$W"
sed -i "s#/home/claude/pg39#$W#g" *.py *.sh
sed -i "s#/home/claude/tools/drat-trim/drat-trim#${DRAT_TRIM:-drat-trim}#g" *.py
python3 -c "import pickle, geom; G = geom.PG(3); pickle.dump(G, open('pg39.pkl', 'wb')); print('PG(3,9):', G.N, 'points')"
echo "work directory ready: $W   (e.g. python3 verify_p41.py; python3 search.py p7 600 287)"
