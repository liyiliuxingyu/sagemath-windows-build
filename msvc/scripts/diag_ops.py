import subprocess, sys, json
cases = [["intersect","from sage.rings.rational_field import QQ\nR=QQ['x,y']; x,y=R.gens()\nprint(R.ideal([x**2]).intersection(R.ideal([y])))"],["quotient","from sage.rings.rational_field import QQ\nR=QQ['x,y']; x,y=R.gens()\nprint(R.ideal([x**2, x*y]).quotient(R.ideal([x])))"],["saturation","from sage.rings.rational_field import QQ\nR=QQ['x,y']; x,y=R.gens()\nprint(R.ideal([x**2, x*y]).saturation(R.ideal([x])))"],["elim","from sage.rings.rational_field import QQ\nfrom sage.libs.singular.function import lib, singular_function\nlib('elim.lib')\nR=QQ['x,y']; x,y=R.gens()\nprint(singular_function('elim')(R.ideal([x*y, x**2-y]), 1))"],["syzygy","from sage.rings.rational_field import QQ\nR=QQ['x,y']; x,y=R.gens()\nprint(R.ideal([x**2, x*y]).syzygy_module())"],["sat_func","from sage.rings.rational_field import QQ\nfrom sage.libs.singular.function import lib, singular_function\nlib('primdec.lib')\nR=QQ['x,y']; x,y=R.gens()\nprint(singular_function('sat')(R.ideal([x**2, x*y]), R.ideal([x**2])) if 'sat' in dir() else 'na')"],["radicalSL_api","from sage.rings.rational_field import QQ\nfrom sage.libs.singular.function import lib, singular_function\nlib('primdec.lib')\nR=QQ['x,y']; x,y=R.gens()\nprint(singular_function('radical')(R.ideal([x**2+y**2-1, x*y-1])))"]]
results = []
for name, code in cases:
    p = subprocess.run([sys.executable, '-u', '-c', code], capture_output=True, text=True, cwd=r'D:\\sn\\sage-10.10')
    out = (p.stdout or '').strip().splitlines()
    err = (p.stderr or '').strip().splitlines()
    results.append({'name': name, 'rc': p.returncode, 'out': out[-1][:200] if out else '', 'err': err[-1][:200] if err else ''})
print(json.dumps(results, indent=1))
