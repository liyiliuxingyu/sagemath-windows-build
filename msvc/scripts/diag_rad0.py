import subprocess, sys, json
cases = [["rad0_a","from sage.rings.rational_field import QQ\nR=QQ['x,y']; x,y=R.gens()\nprint(R.ideal([x**2,y]).radical())"],["rad0_b","from sage.rings.rational_field import QQ\nR=QQ['x,y']; x,y=R.gens()\nprint(R.ideal([x**2,x*y,y**2]).radical())"],["rad0_c","from sage.rings.rational_field import QQ\nR=QQ['x,y']; x,y=R.gens()\nprint(R.ideal([x**2-1,y**2-1]).radical())"],["rad0_d","from sage.rings.rational_field import QQ\nR=QQ['x,y']; x,y=R.gens()\nprint(R.ideal([x**2+y**2-1,x*y-1]).radical())"],["rad0_gf","from sage.rings.finite_rings.finite_field_constructor import GF\nR=GF(32003)['x,y']; x,y=R.gens()\nprint(R.ideal([x**2,y]).radical())"]]
for name, code in cases:
    p = subprocess.run([sys.executable,'-u','-c',code], capture_output=True, text=True, cwd=r'D:\\sn\\sage-10.10')
    out=(p.stdout or '').strip().splitlines(); err=(p.stderr or '').strip().splitlines()
    print(name, 'rc=', p.returncode, '|', (out[-1] if out else (err[-1] if err else ''))[:160])
