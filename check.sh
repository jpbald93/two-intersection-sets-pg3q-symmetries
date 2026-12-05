#!/bin/sh
set -e
lake build
lake env lean TIV4/Axioms.lean
! grep -rn "sorry\|admit\|native_decide" TIV4 TIV4.lean
echo "gate PASS: build, axioms, no forbidden construct"
