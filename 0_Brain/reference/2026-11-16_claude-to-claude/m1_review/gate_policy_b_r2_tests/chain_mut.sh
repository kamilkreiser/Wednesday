#!/bin/bash
W=/private/tmp/claude-501/qpb2
for id in M13 M7 MS0 MS3 MSL MB1 MB2; do bash $W/h/mut_run.sh mu_$id; done
FILTER="scan_b_cost_is_bounded guard_boundary_is_exact" bash $W/h/mut_run.sh mu_L3
