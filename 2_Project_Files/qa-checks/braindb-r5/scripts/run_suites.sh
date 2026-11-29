#!/bin/bash
# run_suites.sh <scratch> <raw dir>: the seat's suite WHOLE from my byte copy, on both Pythons. Then the mutants whole, in batches.
SP="$1"; RAW="$2"; T="$SP/lane/WEDNESDAY/2_Project_Files/brain-db"
mkdir -p "$SP/suite314" "$SP/suite39"
{ date '+%Y-%m-%d %H:%M:%S %Z'; uptime; df -h / | tail -1; python3 --version; } > "$RAW/suite_py314.log" 2>&1
bash "$T/tests/run.sh" "$SP/suite314" >> "$RAW/suite_py314.log" 2>&1; echo "suite rc=$?" >> "$RAW/suite_py314.log"
{ date '+%Y-%m-%d %H:%M:%S %Z'; uptime; df -h / | tail -1; } >> "$RAW/suite_py314.log" 2>&1
{ date '+%Y-%m-%d %H:%M:%S %Z'; uptime; df -h / | tail -1; /usr/bin/python3 --version; } > "$RAW/suite_py39.log" 2>&1
BRAINDB_PYTHON=/usr/bin/python3 bash "$T/tests/run.sh" "$SP/suite39" >> "$RAW/suite_py39.log" 2>&1; echo "suite rc=$?" >> "$RAW/suite_py39.log"
{ date '+%Y-%m-%d %H:%M:%S %Z'; uptime; df -h / | tail -1; } >> "$RAW/suite_py39.log" 2>&1
