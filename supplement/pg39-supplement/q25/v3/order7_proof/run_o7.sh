#!/bin/sh
# Reproduce Proposition (order 7, q = 25).  About 15 minutes on one core.
set -e
python3 setup7.py                      | tee logs/setup7.log
python3 rank5.py                       | tee logs/rank5.log
python3 prep31.py 4 39 24 39           | tee logs/prep31.log
gcc -O2 -o enum31 enum31.c && ./enum31 enum31_sols.txt | tee logs/enum31.log
python3 classes31.py                   | tee logs/classes31.log
python3 enum31_np.py                   | tee logs/enum31_np.log
python3 lift93.py reps31.pkl 120 0 3000 8,13 > logs/lift93.log
python3 lift93_sat.py reps31.pkl 8,13  | tee logs/lift93_sat.log
# positive control: sets of type (1,6) with 126 points (unitals)
mkdir -p ctrl
python3 prep31.py 3 18 3 18            | tee logs/ctrl_prep31.log
gcc -O2 -o enum31_ctrl enum31.c && ./enum31_ctrl ctrl/sols.txt | tee logs/ctrl_enum31.log
python3 ctrl_classes.py                | tee logs/ctrl_classes.log
python3 lift93.py ctrl/reps.pkl 60 0 100 1,6 > logs/ctrl_lift93.log
python3 ctrl_verify.py                 | tee logs/ctrl_verify.log
python3 lift93_sat.py ctrl/reps.pkl 1,6 | tee logs/ctrl_lift93_sat.log
python3 prep31.py 4 39 24 39 > /dev/null   # restore the header for the main case
