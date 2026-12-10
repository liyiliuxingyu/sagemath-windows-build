
import subprocess, sys
code = "from sage.rings.finite_rings.finite_field_constructor import GF\nfrom sage.libs.singular.function import singular_function\nR=GF(32003)['u,v']; u,v=R.gens()\nprint(singular_function('factorize')((u**2-1)*(v**2-1)))\n"
for i in range(3):
    p = subprocess.run([sys.executable,'-u','-c',code], capture_output=True, text=True, cwd=r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10')
    print('run', i, 'rc=', p.returncode)
    print(' out:', (p.stdout or '').strip().splitlines()[-1:])
    err = (p.stderr or '').strip().splitlines()
    print(' err:', ' | '.join(err[-6:])[:600])
