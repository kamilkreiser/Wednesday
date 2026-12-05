"""Run one step of the workflow as the runner runs it.

Cuts the `run: |` block of the named step out of the workflow by program (the lines after `run: |`
indented by at least 10 spaces, 10 spaces removed), writes it to a file and runs
`/bin/bash --noprofile --norc -e -o pipefail <file>` in the repository, with RUNNER_TEMP set to a
NEW folder that holds gitleaks/gitleaks as a link to the installed scanner.

Usage: python3 -I run_step.py <repo> <step name> <new RUNNER_TEMP folder> <log file>
"""
import os
import subprocess
import sys

repo, step, temp, log = sys.argv[1:5]
workflow = os.path.join(repo, ".github", "workflows", "ci.yml")
with open(workflow, "r", encoding="ascii") as handle:
    lines = handle.read().split("\n")
at = [i for i, line in enumerate(lines) if line == "      - name: " + step]
if len(at) != 1 or lines[at[0] + 1] != "        run: |":
    sys.exit("step not found once with a run block: %r" % step)
body = []
for line in lines[at[0] + 2:]:
    if line.startswith(" " * 10):
        body.append(line[10:])
    else:
        break
os.makedirs(temp, exist_ok=False)
os.makedirs(os.path.join(temp, "gitleaks"))
os.symlink("/opt/homebrew/bin/gitleaks", os.path.join(temp, "gitleaks", "gitleaks"))
script = temp + ".step.sh"
with open(script, "w", encoding="ascii") as handle:
    handle.write("\n".join(body) + "\n")


def porcelain():
    return subprocess.run(["git", "-C", repo, "--no-optional-locks", "status", "--porcelain"], capture_output=True, check=True).stdout


before = porcelain()
env = dict(os.environ, GIT_CONFIG_GLOBAL="/dev/null", RUNNER_TEMP=temp)
env.pop("CI", None)
done = subprocess.run(["/bin/bash", "--noprofile", "--norc", "-e", "-o", "pipefail", script], cwd=repo, env=env,
                      stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
after = porcelain()
with open(log, "wb") as handle:
    handle.write(done.stdout)
planted = ("gh" + "p_aB3dE5gH7jK9mN1pQ3sT5vW7yZ9bD1fH3jL5n").encode("ascii")
text = done.stdout.decode("utf-8", "replace")
print("step %r: workflow lines %d to %d (%d lines of script); rc %d" % (step, at[0] + 3, at[0] + 2 + len(body), len(body), done.returncode))
for line in text.splitlines():
    if line.startswith(("PLANTED-CONTROL", "NEUTRAL-SCAN", "UNIT-TEST FLOOR", "Ran ", "OK", "FAILED")) or "leaks found" in line or "no leaks" in line:
        print("   | " + line)
print("   the planted value joined from its two halves appears %d times in the output (control: the half 'leaks' appears %d times)" % (
    done.stdout.count(planted), done.stdout.count(b"leaks")))
print("   git status --porcelain before and after the step: %s (%d lines before, %d after)" % (
    "EQUAL" if before == after else "DIFFERENT", before.count(b"\n"), after.count(b"\n")))
sys.exit(done.returncode)
