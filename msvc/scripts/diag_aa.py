import subprocess, sys, json
tests = json.loads("[[\"aa_compare\",\"from sage.all import AA, QQ, RIF\\nR=QQ['x']; f=R([-QQ(5),0,1])\\na=AA.polynomial_root(f, RIF(2,3))\\nb=AA.polynomial_root(f, RIF(-3,-2))\\nprint('a:', a, 'b:', b)\\nprint('a<b:', a<b)\"],[\"rif_richcmp\",\"from sage.all import RIF\\nfrom sage.structure.richcmp import op_GT\\nx=RIF(2); y=RIF(3)\\nprint(x._richcmp_(y, op_GT))\"],[\"aa_roots_mult_false\",\"from sage.all import AA, QQ\\nR=QQ['x']; f=R([-QQ(5),0,1])\\nprint(f.roots(AA, False))\"],[\"aa_roots_mult_true\",\"from sage.all import AA, QQ\\nR=QQ['x']; f=R([-QQ(5),0,1])\\nprint(f.roots(AA, True))\"],[\"qqbar_roots\",\"from sage.all import QQbar, QQ\\nR=QQ['x']; f=R([-QQ(5),0,1])\\nprint(f.roots(QQbar, False))\"],[\"aa_comp_same\",\"from sage.all import AA, QQ, RIF\\nR=QQ['x']; f=R([-QQ(5),0,1])\\na=AA.polynomial_root(f, RIF(2,3))\\nprint(a==a, a<a, a<=a)\"]]")
for name, code in tests:
    p = subprocess.run([sys.executable, '-u', '-X', 'faulthandler', '-c', code], capture_output=True, text=True, cwd=r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10', timeout=300)
    out=(p.stdout or '').strip().splitlines(); err=(p.stderr or '').strip().splitlines()
    print('===', name, 'rc=', p.returncode)
    for l in out[-3:]: print('  out:', l[:150])
    for l in err[-10:]: print('  err:', l[:150])
