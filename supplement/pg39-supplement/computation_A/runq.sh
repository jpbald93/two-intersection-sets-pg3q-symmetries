# usage: runq.sh LIMIT case1 case2 ...   (E1 CaDiCaL via sat_inv.py, hard wall-clock limit)
cd /home/claude/pg39
L=$1; shift
for c in "$@"; do
  timeout $((L+40)) python3 sat_inv.py $c $L >> inv2.log 2>&1
  rc=$?
  if [ $rc -eq 124 ]; then echo "{\"case\": \"$c\", \"solver\": \"CaDiCaL-1.5.3 (line constraints + WLOG units)\", \"result\": \"TIMEOUT\", \"seconds\": $L}" >> inv2.log; fi
  if [ $rc -ne 0 ] && [ $rc -ne 124 ]; then echo "ERROR $c rc=$rc" >> inv2.log; fi
done
