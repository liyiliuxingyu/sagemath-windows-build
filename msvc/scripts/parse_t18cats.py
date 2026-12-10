import re, collections, os

logs = [r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t18_batch1.log", r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t18_batch2.log", r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t18_integer.log"]
cats = collections.Counter()
examples = collections.Counter()
for log in logs:
    if not os.path.exists(log):
        continue
    lines = open(log, encoding="utf-8", errors="replace").read().split(chr(10))
    for i, line in enumerate(lines):
        m = re.match(r'File "(src[\\/]sage[^"]+)", line \d+, in ', line)
        if not m:
            continue
        srcfile = m.group(1)
        for j in range(i + 1, min(i + 60, len(lines))):
            mm = re.match(r'\s+([A-Za-z_][A-Za-z0-9_.]*(?:Error|Exception|Warning)): ', lines[j])
            if mm:
                name = mm.group(1).split(".")[-1]
                cats[name] += 1
                examples[(srcfile, name)] += 1
                break
print("exception categories (failure blocks):")
for k, v in cats.most_common(20):
    print("%-30s %d" % (k, v))
print()
print("per-file top categories:")
by_file = collections.defaultdict(collections.Counter)
for (f, n), c in examples.items():
    by_file[f][n] += c
for f in sorted(by_file):
    top = ", ".join("%s:%d" % (k, v) for k, v in by_file[f].most_common(3))
    print("%-55s %s" % (f, top))
