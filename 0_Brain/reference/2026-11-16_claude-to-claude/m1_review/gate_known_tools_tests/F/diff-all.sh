#!/bin/bash
K="/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/tmp/kt/4b5453"
for s in 1186234881 2718281828; do bash "$K/diff-run.sh" "$K/diff-head" head $s; done
for p in pl1 pl2 pl3; do bash "$K/diff-run.sh" "$K/$p" $p 1186234881; done
echo ALLDONE
