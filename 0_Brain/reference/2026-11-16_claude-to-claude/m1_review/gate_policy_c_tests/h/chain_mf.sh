#!/bin/bash
W="/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/tmp/qpc/81eead"
bash "$W/h/mf_run.sh" PL1 A1
bash "$W/h/mf_run.sh" MS3 MS3
bash "$W/h/mf_run.sh" MS8 MS8
bash "$W/h/mf_run.sh" MS0 MS0
bash "$W/h/mf_run.sh" MB2 MB2
bash "$W/h/mf_run.sh" head redbr red_fetch_brackets_refused
bash "$W/h/mf_run.sh" head redglued red_fetch_array_glued
bash "$W/h/mf_run.sh" BASE17 base17
echo CHAIN DONE mf $(date '+%F %T')
