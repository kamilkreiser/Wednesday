# env N NAME T1 T2 : one red row by hand in Q/h with its own target
export COAGENT_RED_OP=$NAME
TREE=h TGT=thr$N STEPS="bins one" T1=$T1 T2=$T2 bash /private/tmp/qop/bin/job.sh
