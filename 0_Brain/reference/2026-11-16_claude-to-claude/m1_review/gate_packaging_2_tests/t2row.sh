#!/bin/bash
# runs under env -i; prints preconditions then the row
echo "PK_B=$PK_B"; echo "COAGENT_TOOLS=$COAGENT_TOOLS"
if [ -d "$COAGENT_TOOLS" ] && [ -z "$(ls -A "$COAGENT_TOOLS")" ]; then echo "tools folder: EXISTS, EMPTY"; else echo "tools folder: NOT (exists and empty) -> row not run"; exit 99; fi
[ -d "$PK_B" ] && echo "PK_B exists" || { echo "PK_B missing -> not run"; exit 99; }
echo "COAGENT_RED vars: $(env | grep -c ^COAGENT_RED)"; echo "env: $(env | cut -d= -f1 | sort | tr '\n' ' ')"
bash "$@"; echo "ROW EXIT $?"
