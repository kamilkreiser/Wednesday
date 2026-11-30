# Runs a command with its working directory set, so the calling shell never changes directory.
import os, sys
os.chdir(sys.argv[1])
os.execvp(sys.argv[2], sys.argv[2:])
