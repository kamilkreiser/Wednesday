f=$1
/usr/bin/grep '^STEP\|Compiling coagent-app\|test result\|^test \|^QA' $f
/usr/bin/grep -A3 'panicked at' $f | cut -c1-400
pgrep -fl '/private/tmp/qapn-6c2db7[9]' | /usr/bin/grep -v 's/show.sh' | cut -c1-220
sysctl -n vm.loadavg; date
