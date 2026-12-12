. /private/tmp/qrn2-7c16ef9/v.sh
echo "SLOT for $1: $(date +%H:%M:%S)" >> "$ST"
while :; do
 df -g /private/tmp /Volumes/Laptop-DEV | sed 1d >> "$ST"
 a=$(df -g /private/tmp | awk 'NR==2{print $4}'); b=$(df -g /Volumes/Laptop-DEV | awk 'NR==2{print $4}')
 if [ $a -lt 8 ] || [ $b -lt 6 ]; then echo "FLOOR $a $b" >> "$ST"; exit 9; fi
 l1=$(sysctl -n vm.loadavg | awk '{print $2}'); sleep 20; l2=$(sysctl -n vm.loadavg | awk '{print $2}')
 echo "loads $l1 $l2 at $(date +%H:%M:%S)" >> "$ST"
 if awk "BEGIN{exit !($l1<8 && $l2<8)}"; then exit 0; fi
 echo "wait 5 min" >> "$ST"; sleep 300
done
