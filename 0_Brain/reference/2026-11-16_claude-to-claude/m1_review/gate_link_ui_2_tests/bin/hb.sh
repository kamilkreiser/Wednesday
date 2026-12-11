# heartbeat: appends a line to STATUS every 15 min while the named log's run is going; stops when times file has END
S='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_QA_LINK_UI_2.md'
while true; do sleep 900; [ -f /private/tmp/ql2-179f738/hb.stop ] && exit 0
/usr/bin/python3 -B /private/tmp/ql2-179f738/bin/hbline.py; done
