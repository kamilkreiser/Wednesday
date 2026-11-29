#!/bin/bash
# B1 — the lane's suite once, then ALL its mutants, from the checker's byte copy outside the repository.
# Outputs go to the scratch (/private/tmp/qa4nb/o) and are copied into raw/ afterwards.
L=/private/tmp/qa4nb/run/WEDNESDAY/2_Project_Files/nas-backup; O=/private/tmp/qa4nb/o
{ date; uptime; df -h / | tail -1; shasum -a 256 $L/nb_core.py $L/tests/run.sh $L/tests/mutants.sh; } > $O/01_suite_run.txt 2>&1
bash $L/tests/run.sh /private/tmp/qa4nb/suite >> $O/01_suite_run.txt 2>&1; echo "suite exit: $?" >> $O/01_suite_run.txt
{ date; uptime; df -h / | tail -1; } >> $O/01_suite_run.txt 2>&1
{ date; uptime; df -h / | tail -1; } > $O/02_mutants_full.txt 2>&1
bash $L/tests/mutants.sh /private/tmp/qa4nb/mut ${1:-6} >> $O/02_mutants_full.txt 2>&1; echo "mutants exit: $?" >> $O/02_mutants_full.txt
{ date; uptime; df -h / | tail -1; } >> $O/02_mutants_full.txt 2>&1
