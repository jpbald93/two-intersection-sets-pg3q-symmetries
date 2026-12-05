#!/bin/sh
# Create a working directory with code and data side by side and rewrite the absolute paths
# used during development (/home/claude/tis) to it.  Usage: sh scripts/setup.sh [workdir]
set -e
HERE=$(cd "$(dirname "$0")/.." && pwd)
W=${1:-$HERE/work}
mkdir -p "$W"
cp "$HERE"/code/*.py "$W"/
cp "$HERE"/data/*.pkl "$W"/
cd "$W"
sed -i "s#/home/claude/tis#$W#g" *.py
python3 test_pg9.py          # builds P2.pkl / P3.pkl and runs the geometry self-tests
echo "work directory ready: $W"
