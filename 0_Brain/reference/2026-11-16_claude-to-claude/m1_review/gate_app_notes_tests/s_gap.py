# gap.py <HH:MM:SS of the first read>: exit 0 when at least 20 s have passed and the load is below 8; prints both
import sys,datetime,subprocess
n=datetime.datetime.now(); a=datetime.datetime.combine(n.date(),datetime.time.fromisoformat(sys.argv[1]))
l=float(subprocess.run(['sysctl','-n','vm.loadavg'],capture_output=True,text=True).stdout.split()[1]); d=(n-a).total_seconds()
print('load',l,'at',n.strftime('%H:%M:%S'),'gap',round(d)); sys.exit(0 if d>=20 and l<8 else 9)
