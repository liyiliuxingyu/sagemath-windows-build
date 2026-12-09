import subprocess, sys, json
cases = [["rad_dim0","from sage.rings.rational_field import QQ\nR=QQ['x,y']; x,y=R.gens()\nI=R.ideal([x**2+y**2-1, x*y-1])\nprint(I.radical())"],["rad_principal","from sage.rings.rational_field import QQ\nR=QQ['x,y']; x,y=R.gens()\nprint(R.ideal([x**2]).radical())"],["rad_hyp2","from sage.rings.rational_field import QQ\nR=QQ['x,y']; x,y=R.gens()\nprint(R.ideal([x**2, x*y]).radical())"],["rad_gf","from sage.rings.finite_rings.finite_field_constructor import GF\nR=GF(32003)['x,y']; x,y=R.gens()\nprint(R.ideal([x**2, x*y]).radical())"],["rad_zz","from sage.rings.integer_ring import ZZ\nR=ZZ['x,y']; x,y=R.gens()\nprint(R.ideal([x**2, x*y]).radical())"]]
results = []
for name, code in cases:
    p = subprocess.run([sys.executable, '-u', '-c', code], capture_output=True, text=True, cwd=r'D:\\sn\\sage-10.10')
    out = (p.stdout or '').strip().splitlines()
    err = (p.stderr or '').strip().splitlines()
    results.append({'name': name, 'rc': p.returncode, 'out': out[-1][:200] if out else '', 'err': err[-1][:200] if err else ''})
print(json.dumps(results, indent=1))
