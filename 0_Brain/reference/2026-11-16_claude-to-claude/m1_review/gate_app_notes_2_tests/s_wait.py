"""wait.py <file> <seconds>: returns when the file exists, or after the seconds."""
import os, sys, time
t = time.time()
while not os.path.exists(sys.argv[1]) and time.time() - t < float(sys.argv[2]): time.sleep(2)
print(time.strftime('%H:%M:%S'), 'there' if os.path.exists(sys.argv[1]) else 'not yet')
