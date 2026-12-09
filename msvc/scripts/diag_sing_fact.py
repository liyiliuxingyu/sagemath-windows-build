import subprocess, sys, json
cases = [["f_x2m1","from sage.rings.rational_field import QQ\nfrom sage.libs.singular.function import singular_function\nR=QQ['x,y']; x,y=R.gens()\nprint(singular_function('factorize')(x**2-1))"],["f_prod","from sage.rings.rational_field import QQ\nfrom sage.libs.singular.function import singular_function\nR=QQ['x,y']; x,y=R.gens()\nprint(singular_function('factorize')((x**2-1)*(y**2-1)))"],["f_xy","from sage.rings.rational_field import QQ\nfrom sage.libs.singular.function import singular_function\nR=QQ['x,y']; x,y=R.gens()\nprint(singular_function('factorize')(x*y))"],["f_gf","from sage.rings.finite_rings.finite_field_constructor import GF\nfrom sage.libs.singular.function import singular_function\nR=GF(32003)['x,y']; x,y=R.gens()\nprint(singular_function('factorize')((x**2-1)*(y**2-1)))"]]
for name, code in cases:
    p = subprocess.run([sys.executable,'-u','-c',code], capture_output=True, text=True, cwd=r'D:\\sn\\sage-10.10')
    out=[l for l in (p.stdout or '').strip().splitlines() if not l.startswith(('MAPPROBE','JJMAP','IIMAP'))]
    err=(p.stderr or '').strip().splitlines()
    print(name, 'rc=', p.returncode, '|', (out[-1] if out else (err[-1] if err else ''))[:180])
