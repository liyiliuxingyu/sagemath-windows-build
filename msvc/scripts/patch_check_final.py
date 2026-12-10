p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\check_final.py"
t = open(p, encoding="utf-8").read()
marker = "results = []"
idx = t.find(marker)
if idx == -1:
    print("marker not found")
else:
    head = t[:idx]
    new_tail = '''import os, subprocess, sys, json, time
TIMEOUT = int(os.environ.get("CHECK_TIMEOUT", "180"))
results = []
t_all = time.time()
for name, code in cases:
    t0 = time.time()
    try:
        p = subprocess.run([sys.executable, '-u', '-c', code], capture_output=True, text=True,
                           cwd=r'D:\\\\Users\\\\liyi\\\\Documents\\\\deepseek-harness\\\\sagemath\\\\sn\\\\sage-10.10', timeout=TIMEOUT)
        out = (p.stdout or '').strip().splitlines()
        err = (p.stderr or '').strip().splitlines()
        ok = p.returncode == 0 and len(out) > 0
        rec = {'name': name, 'ok': ok, 'rc': p.returncode,
               'out': out[-1][:160] if out else '',
               'err': err[-1][:160] if err else ''}
    except subprocess.TimeoutExpired:
        rec = {'name': name, 'ok': False, 'rc': 'TIMEOUT', 'out': '', 'err': 'timeout after %ss' % TIMEOUT}
    rec['secs'] = round(time.time() - t0, 1)
    results.append(rec)
    print("%-24s %-6s %6.1fs rc=%s %s" % (name, 'OK' if rec['ok'] else 'FAIL', rec['secs'],
          rec['rc'], (rec['out'] or rec['err'])[:110]), flush=True)

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'check_final_results.json'), 'w', encoding='utf-8') as fh:
    json.dump(results, fh, indent=1)
fails = [r for r in results if not r['ok']]
print("SUMMARY total=%d passed=%d failed=%d time=%.1fs" % (len(results), len(results) - len(fails), len(fails), time.time() - t_all))
print("FAILED:", [r['name'] for r in fails], flush=True)
sys.exit(1 if fails else 0)
'''
    open(p, "w", encoding="utf-8", newline="\n").write(head + new_tail)
    print("check_final.py rewritten with timeouts and incremental output")
