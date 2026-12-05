#!/bin/sh
# q = 25 (and q = 49, 81) material: create a working directory, rewrite the development path
# (/home/claude/tis) to it, and build the PG(2,25)/PG(3,25) models (about 1 minute).
# Usage: sh scripts/setup_q25.sh [workdir]
# Then, e.g.:  cd <workdir>/order7_proof && sh run_o7.sh      (Proposition 5.1, about 15 minutes)
#              cd <workdir>/other_q && python3 gen_proj.py ...  (Remark 5.2; see README.md)
set -e
HERE=$(cd "$(dirname "$0")/.." && pwd)
W=${1:-$HERE/work25}
mkdir -p "$W" "$W/o31" "$W/plan"
cp "$HERE"/q25/*.py "$HERE"/q25/v3/make_pg25.py "$HERE"/q25/v3/order31/*.py "$HERE"/q25/v3/orders7_13/*.py "$W"/
cp "$HERE"/q25/v3/data/*.pkl "$W"/
cp -r "$HERE"/q25/v3/order7_proof "$HERE"/q25/v3/other_q "$W"/
cd "$W"
find . -name '*.py' -o -name '*.sh' -o -name '*.c' | xargs sed -i "s#/home/claude/tis#$W#g"
python3 make_pg25.py
echo "work directory ready: $W"
