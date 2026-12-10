import re, collections
log = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t18_batch1.log"
txt = open(log, encoding="utf-8", errors="replace").read()
lines = txt.split(chr(10))
# collect failure blocks: File "src\sage\...", line N, in module
file_fail = collections.Counter()
cur_file = None
for i, line in enumerate(lines):
    m = re.match(r'File "(src[\\/]sage[^"]+)", line (\d+), in (.+)', line)
    if m:
        cur_file = m.group(1).replace("\\", "/")
        file_fail[cur_file] += 1
print("failure blocks per file:")
for f, c in file_fail.most_common():
    print("%-55s %d" % (f, c))
# categorize exceptions
cats = collections.Counter()
for i, line in enumerate(lines):
    if "Exception raised:" in line:
        for j in range(i + 1, min(i + 30, len(lines))):
            m = re.match(r'\s+([A-Za-z_][A-Za-z0-9_.]*): (.*)', lines[j])
            if m and m.group(1).split(".")[-1] in ("RuntimeError", "NameError", "ImportError", "NotImplementedError", "TypeError", "AttributeError", "ValueError", "AssertionError", "OSError"):
                cats[m.group(1).split(".")[-1]] += 1
                break
print("exception categories:")
for k, v in cats.most_common():
    print(k, v)
