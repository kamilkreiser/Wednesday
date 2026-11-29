#!/bin/bash
W=/private/tmp/claude-501/qpb2
bash $W/h/build.sh base release zz_qpb
bash $W/h/build.sh c7 release zz_qpb t29_free_text
bash $W/h/build.sh head release zz_qpb t29_free_text
