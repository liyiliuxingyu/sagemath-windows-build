import subprocess, sys, json
cases = [["rad_dim1a","from sage.rings.rational_field import QQ\nR=QQ['x,y']; x,y=R.gens()\nprint(R.ideal([x**2,x*y]).radical())"],["rad_dim1b","from sage.rings.rational_field import QQ\nR=QQ['x,y']; x,y=R.gens()\nprint(R.ideal([x*y]).radical())"],["rad_dim1c","from sage.rings.rational_field import QQ\nR=QQ['x,y,z']; x,y,z=R.gens()\nprint(R.ideal([x**2, x*y, z]).radical())"],["rad_dim0","from sage.rings.rational_field import QQ\nR=QQ['x,y']; x,y=R.gens()\nprint(R.ideal([x**2+y**2-1,x*y-1]).radical())"]]
for name, code in cases:
    p = subprocess.run([sys.executable,'-u','-c',code], capture_output=True, text=True, cwd=r'D:\\sn\\sage-10.10')
    out=(p.stdout or '').strip().splitlines(); err=(p.stderr or '').strip().splitlines()
    print(name, 'rc=', p.returncode, '|', (out[-1] if out else (err[-1] if err else ''))[:160])
