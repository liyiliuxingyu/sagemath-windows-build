import subprocess, sys, json
cases = [["rad_dim0","from sage.rings.rational_field import QQ\nR=QQ['x,y']; x,y=R.gens()\nprint(R.ideal([x**2+y**2-1,x*y-1]).radical())"],["rad_dim1_guard","from sage.rings.rational_field import QQ\nR=QQ['x,y']; x,y=R.gens()\ntry:\n    print(R.ideal([x**2,x*y]).radical())\nexcept NotImplementedError as e:\n    print('NotImplementedError:', str(e)[:80])"],["rad_gf_dim1_guard","from sage.rings.finite_rings.finite_field_constructor import GF\nR=GF(32003)['x,y']; x,y=R.gens()\ntry:\n    print(R.ideal([x**2,x*y]).radical())\nexcept NotImplementedError as e:\n    print('NotImplementedError:', str(e)[:80])"]]
for name, code in cases:
    p = subprocess.run([sys.executable,'-u','-c',code], capture_output=True, text=True, cwd=r'D:\\sn\\sage-10.10')
    out=(p.stdout or '').strip().splitlines(); err=(p.stderr or '').strip().splitlines()
    print(name, 'rc=', p.returncode, '|', (out[-1] if out else (err[-1] if err else ''))[:160])
