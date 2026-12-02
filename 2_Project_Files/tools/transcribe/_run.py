import sys, mlx_whisper
wav, base = sys.argv[1], sys.argv[2]
r = mlx_whisper.transcribe(wav, path_or_hf_repo="mlx-community/whisper-large-v3-turbo", language="en")
def ts(t):
    ms = int(round(t * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
    return "%02d:%02d:%02d,%03d" % (h, m, s, ms)
with open(base + ".txt", "w") as f:
    for g in r["segments"]:
        f.write(g["text"].strip() + "\n")
with open(base + ".srt", "w") as f:
    for i, g in enumerate(r["segments"], 1):
        f.write("%d\n%s --> %s\n%s\n\n" % (i, ts(g["start"]), ts(g["end"]), g["text"].strip()))
