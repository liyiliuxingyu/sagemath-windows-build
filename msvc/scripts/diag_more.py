import subprocess, sys, json
cases = [["rad_d","from sage.rings.rational_field import QQ\nR=QQ['x,y']; x,y=R.gens()\nprint(R.ideal([x**2+y**2-1,x*y-1]).radical())"],["rad_c","from sage.rings.rational_field import QQ\nR=QQ['x,y']; x,y=R.gens()\nprint(R.ideal([x**2-1,y**2-1]).radical())"],["fact_gf","from sage.rings.finite_rings.finite_field_constructor import GF\nfrom sage.libs.singular.function import singular_function\nR=GF(32003)['x,y']; x,y=R.gens()\nprint(singular_function('factorize')(x**2-1))"],["fact_gf_var","from sage.rings.finite_rings.finite_field_constructor import GF\nfrom sage.libs.singular.function import singular_function\nR=GF(32003)['x,y']; x,y=R.gens()\nprint(singular_function('factorize')(x*y))"]]
for name, code in cases:
    p = subprocess.run([sys.executable,'-u','-c',code], capture_output=True, text=True, cwd=r'D:\\sn\\sage-10.10')
    out=[l for l in (p.stdout or '').strip().splitlines() if not l.startswith(('MAPPROBE','JJMAP','IIMAP'))]
    err=(p.stderr or '').strip().splitlines()
    print('==', name, 'rc=', p.returncode)
    print(' out:', (out[-1] if out else '')[:180])
    print(' err:', (' | '.join(err[-3:]))[:300])
