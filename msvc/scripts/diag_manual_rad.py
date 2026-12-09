import subprocess, sys, json
cases = [["manual_rad_dim0","from sage.rings.rational_field import QQ\nfrom sage.libs.singular.function import lib, singular_function\nR=QQ['x,y']; x,y=R.gens()\nI=R.ideal([x**2+y**2-1,x*y-1])\nprint('dim:', I.dimension(), flush=True)\nlib('primdec.lib')\npd = singular_function('primdecGTZ')(I)\nprint('pd:', pd, flush=True)\nr = R.ideal(1)\nfor c in pd:\n    prime = c[1]\n    r = r.intersection(R.ideal(prime))\nprint('rad:', r, flush=True)"]]
for name, code in cases:
    p = subprocess.run([sys.executable,'-u','-c',code], capture_output=True, text=True, cwd=r'D:\\sn\\sage-10.10')
    print('rc=', p.returncode)
    print(p.stdout)
    print(p.stderr[-500:] if p.stderr else '')
