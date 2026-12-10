import subprocess, sys, json
tests = json.loads("[[\"rif_basic\",\"from sage.all import RIF\\nprint(RIF(5).sqrt())\\nprint(RIF(2) < RIF(3))\\nprint(RIF(1.5) + RIF(2.5))\"],[\"rif_from_rr\",\"from sage.all import RIF, RR\\nprint(RIF(RR(2.23606797749979)))\\nprint(RIF(RR(2)) < RIF(RR(3)))\"],[\"num_real_roots\",\"from sage.all import QQ\\nR=QQ['x']; f=R([-QQ(5),0,1])\\nprint(f.number_of_real_roots())\"],[\"roots_aa\",\"from sage.all import QQ, AA\\nR=QQ['x']; f=R([-QQ(5),0,1])\\nprint(f.roots(AA))\"],[\"roots_complex\",\"from sage.all import QQ, QQbar\\nR=QQ['x']; f=R([-QQ(5),0,1])\\nprint(f.roots(QQbar))\"],[\"rif_sqrt_cmp\",\"from sage.all import RIF\\nimport math\\na=RIF(5).sqrt()\\nb=RIF(2.23606797749979)\\nprint(a, b, a > b, a == b)\"],[\"real_interval_import\",\"from sage.all import RealIntervalField, RIF\\nprint(RealIntervalField(53)(2))\"]]")
for name, code in tests:
    p = subprocess.run([sys.executable, '-u', '-X', 'faulthandler', '-c', code], capture_output=True, text=True, cwd=r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10', timeout=300)
    out=(p.stdout or '').strip().splitlines(); err=(p.stderr or '').strip().splitlines()
    print('===', name, 'rc=', p.returncode)
    for l in out[-3:]: print('  out:', l[:150])
    for l in err[-8:]: print('  err:', l[:150])
