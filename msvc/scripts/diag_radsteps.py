import subprocess, sys, json
cases = [["lib_dim_pd_inter","from sage.rings.rational_field import QQ\nfrom sage.libs.singular.function import lib, singular_function\nlib('primdec.lib')\nR=QQ['x,y']; x,y=R.gens()\nI=R.ideal([x**2+y**2-1,x*y-1])\nprint('dim:', I.dimension(), flush=True)\npd = singular_function('primdecGTZ')(I)\nprint('pd:', pd, flush=True)\nr = R.ideal(1)\nfor c in pd:\n    prime = c[1]\n    print('prime:', prime, flush=True)\n    r = r.intersection(R.ideal(prime))\n    print('r:', r, flush=True)\nprint('rad:', r, flush=True)"],["lib_dim_pd_nointer","from sage.rings.rational_field import QQ\nfrom sage.libs.singular.function import lib, singular_function\nlib('primdec.lib')\nR=QQ['x,y']; x,y=R.gens()\nI=R.ideal([x**2+y**2-1,x*y-1])\nprint('dim:', I.dimension(), flush=True)\nprint('pd:', singular_function('primdecGTZ')(I), flush=True)"]]
for name, code in cases:
    p = subprocess.run([sys.executable,'-u','-c',code], capture_output=True, text=True, cwd=r'D:\\sn\\sage-10.10')
    print('==', name, 'rc=', p.returncode)
    print(p.stdout)
