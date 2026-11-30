#!/bin/bash
W="/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/tmp/qpc/81eead"; B=/private/tmp/qpc-81eead
bash "$W/h/chain_plants.sh" PL1
bash "$W/h/mut_run.sh" head M1 M2 M6 M9 M3 M4 M5 M7 M8
echo CHAIN DONE after $(date '+%F %T')
