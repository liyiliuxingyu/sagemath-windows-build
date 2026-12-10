
import subprocess, sys
code = "from sage.rings.rational_field import QQ\nR=QQ['x,y']; x,y=R.gens()\nprint(R.ideal([x**2+y**2-1,x*y-1]).radical())\n"
for i in range(5):
    p = subprocess.run([sys.executable,'-u','-c',code], capture_output=True, text=True, cwd=r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10')
    out=(p.stdout or '').strip().splitlines(); err=(p.stderr or '').strip().splitlines()
    print(i, 'rc=', p.returncode, '|', (out[-1] if out else (err[-1] if err else ''))[:100])
