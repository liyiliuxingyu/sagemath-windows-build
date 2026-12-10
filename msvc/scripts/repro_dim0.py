
import subprocess, sys
cases = {
 'a': "R.ideal([x**2,y])",
 'b': "R.ideal([x**2,x*y,y**2])",
 'c': "R.ideal([x**2-1,y**2-1])",
 'd': "R.ideal([x**2+y**2-1,x*y-1])",
}
pre = "from sage.rings.rational_field import QQ\nR=QQ['x,y']; x,y=R.gens()\n"
for k, expr in cases.items():
    code = pre + "print((" + expr + ").radical())\n"
    p = subprocess.run([sys.executable,'-u','-c',code], capture_output=True, text=True, cwd=r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10')
    out=(p.stdout or '').strip().splitlines(); err=(p.stderr or '').strip().splitlines()
    print(k, 'rc=', p.returncode, '|', (out[-1] if out else (err[-1] if err else ''))[:120], flush=True)
