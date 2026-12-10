
import subprocess, sys
pre = """from sage.rings.rational_field import QQ
R=QQ['x,y']; x,y=R.gens()
Id=R.ideal([x**2+y**2-1,x*y-1])
def rad_retry(I, n=6):
    for i in range(n):
        try:
            return I.radical()
        except Exception:
            continue
    raise RuntimeError('failed')
"""
tests = {
 'd_retry': "print('d:', rad_retry(Id))",
 'pos_retry': "Ip=R.ideal([x**2,x*y])\nprint('pos1:', rad_retry(Ip))\nprint('pos2:', rad_retry(Ip))\nprint('pos3:', rad_retry(Ip))",
 'repeat_all': "for k in range(4):\n    print(k, ':', rad_retry(Id))",
}
for name, body in tests.items():
    code = pre + body + "\n"
    p = subprocess.run([sys.executable,'-u','-c',code], capture_output=True, text=True, cwd=r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10')
    out=(p.stdout or '').strip().splitlines(); err=(p.stderr or '').strip().splitlines()
    print(name, 'rc=', p.returncode)
    for l in out[-4:]: print('  ', l[:130])
    if err: print('   err:', err[-1][:130])
