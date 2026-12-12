# run.sh <label> <script> <log>
. /private/tmp/qrn2-7c16ef9/v.sh
bash $Q/slot.sh "$1" || exit 9
echo "START $1 $(date +%H:%M:%S)" >> "$ST"; s=$(date +%s)
bash $2 > $3 2>&1; rc=$?
echo "END $1 $(date +%H:%M:%S) ($(( $(date +%s)-s )) s) rc $rc; leftovers: $(pgrep -fl '/private/tmp/qrn2-7c16ef[9]' | /usr/bin/grep -v 'run.sh\|seq1\|seq2\|loop.sh\|zsh -c\|slot.sh' | tr '\n' ';')" >> "$ST"
