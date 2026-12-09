import subprocess, sys, json
cases = [["dim0_dimension","from sage.rings.rational_field import QQ\nR=QQ['x,y']; x,y=R.gens()\nI=R.ideal([x**2+y**2-1,x*y-1])\nprint('dim:', I.dimension())"],["dim0_primdec","from sage.rings.rational_field import QQ\nfrom sage.libs.singular.function import lib, singular_function\nlib('primdec.lib')\nR=QQ['x,y']; x,y=R.gens()\nI=R.ideal([x**2+y**2-1,x*y-1])\nprint('dim:', I.dimension())\nprint(singular_function('primdecGTZ')(I))"],["dim0_minimal","from sage.rings.rational_field import QQ\nfrom sage.libs.singular.function import lib, singular_function\nlib('primdec.lib')\nR=QQ['x,y']; x,y=R.gens()\nprint(singular_function('primdecGTZ')(R.ideal([x**2+y**2-1,x*y-1])))"]]
for name, code in cases:
    p = subprocess.run([sys.executable,'-u','-c',code], capture_output=True, text=True, cwd=r'D:\\sn\\sage-10.10')
    out=(p.stdout or '').strip().splitlines(); err=(p.stderr or '').strip().splitlines()
    print(name, 'rc=', p.returncode, '|', (out[-1] if out else (err[-1] if err else ''))[:200])
