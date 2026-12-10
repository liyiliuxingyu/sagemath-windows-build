import subprocess, sys, json
tests = json.loads("[[\"real_roots_rational\",\"from sage.all import QQ\\nfrom sage.rings.polynomial.real_roots import real_roots\\nR=QQ['x']; f=R([-QQ(5),0,1])\\nprint(real_roots(f, retval='rational'))\"],[\"real_roots_interval\",\"from sage.all import QQ\\nfrom sage.rings.polynomial.real_roots import real_roots\\nR=QQ['x']; f=R([-QQ(5),0,1])\\nprint(real_roots(f, retval='interval'))\"],[\"real_roots_algebraic\",\"from sage.all import QQ\\nfrom sage.rings.polynomial.real_roots import real_roots\\nR=QQ['x']; f=R([-QQ(5),0,1])\\nprint(real_roots(f, retval='algebraic_real'))\"],[\"complex_roots_algreal\",\"from sage.all import QQ\\nfrom sage.rings.polynomial.complex_roots import complex_roots\\nR=QQ['x']; f=R([-QQ(5),0,1])\\nprint(complex_roots(f, retval='algebraic_real'))\"],[\"aa_poly_root_intv\",\"from sage.all import AA, QQ, RIF\\nR=QQ['x']; f=R([-QQ(5),0,1])\\nprint(AA.polynomial_root(f, RIF(2,3)))\\nprint(AA.polynomial_root(f, RIF(-3,-2)))\"]]")
for name, code in tests:
    p = subprocess.run([sys.executable, '-u', '-X', 'faulthandler', '-c', code], capture_output=True, text=True, cwd=r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10', timeout=300)
    out=(p.stdout or '').strip().splitlines(); err=(p.stderr or '').strip().splitlines()
    print('===', name, 'rc=', p.returncode)
    for l in out[-3:]: print('  out:', l[:160])
    for l in err[-8:]: print('  err:', l[:160])
