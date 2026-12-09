import subprocess, sys, json
cases = [["rad_xy","from sage.rings.rational_field import QQ\nfrom sage.libs.singular.function import lib, singular_function\nlib('primdec.lib')\nR=QQ['x,y']; x,y=R.gens()\nprint(singular_function('radical')(R.ideal([x*y])))"],["rad_x2","from sage.rings.rational_field import QQ\nfrom sage.libs.singular.function import lib, singular_function\nlib('primdec.lib')\nR=QQ['x,y']; x,y=R.gens()\nprint(singular_function('radical')(R.ideal([x**2])))"],["rad_x2y","from sage.rings.rational_field import QQ\nfrom sage.libs.singular.function import lib, singular_function\nlib('primdec.lib')\nR=QQ['x,y']; x,y=R.gens()\nprint(singular_function('radical')(R.ideal([x**2,x*y])))"],["rad_z","from sage.rings.rational_field import QQ\nfrom sage.libs.singular.function import lib, singular_function\nlib('primdec.lib')\nR=QQ['x,y,z']; a,b,c=R.gens()\nprint(singular_function('radical')(R.ideal([a**2,a*b,c])))"]]
for name, code in cases:
    p = subprocess.run([sys.executable,'-u','-c',code], capture_output=True, text=True, cwd=r'D:\\sn\\sage-10.10')
    out=[l for l in (p.stdout or '').strip().splitlines() if not l.startswith(('AIDL','PERMID'))]
    err=(p.stderr or '').strip().splitlines()
    print(name, 'rc=', p.returncode, '|', (out[-1] if out else (err[-1] if err else ''))[:160])
