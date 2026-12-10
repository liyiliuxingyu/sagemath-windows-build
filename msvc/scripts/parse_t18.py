import re
log = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t18_batch1.log"
lines = open(log, encoding="utf-8", errors="replace").read().split(chr(10))
results = []
cur = None
pat_cmd = re.compile(r'src\\sage\\(.+?)\.(?:pyx|py)$')
pat_res = re.compile(r'^\[(\d+) tests?, (?:([0-9]+) failures?, )?([0-9.]+)s wall\]')
pat_failed = re.compile(r'# (\d+) doctests? failed')
for line in lines:
    m = pat_cmd.search(line.strip())
    if m and line.strip().startswith("python3 -m sage.doctest"):
        cur = m.group(1).replace("\\", "/")
        continue
    m = pat_res.match(line.strip())
    if m and cur:
        tests = int(m.group(1)); fails = int(m.group(2) or 0); wall = float(m.group(3))
        results.append((cur, tests, fails, wall))
        cur = None
        continue
    m = pat_failed.search(line)
    if m and cur is None:
        pass
# also count "doctests failed" lines
failed_lines = [l.strip() for l in lines if "doctests failed" in l]
print("parsed files:", len(results))
for r in results:
    print("%-45s tests=%-5d fails=%-4d wall=%.2fs" % r)
print("total tests:", sum(r[1] for r in results), "total failures:", sum(r[2] for r in results))
print("fail summary lines:", failed_lines[:5])
