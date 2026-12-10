
import subprocess, sys
pre = """from sage.rings.rational_field import QQ
R=QQ['x,y']; x,y=R.gens()
Ic=R.ideal([x**2-1,y**2-1])
Id=R.ideal([x**2+y**2-1,x*y-1])
"""
cases = {
 'd': "print('d:', Id.radical())",
 'dd': "print('d1:', Id.radical()); print('d2:', Id.radical())",
 'cd': "print('c:', Ic.radical()); print('d:', Id.radical())",
 'dc': "print('d:', Id.radical()); print('c:', Ic.radical())",
 'cc_d': "print('c1:', Ic.radical()); print('c2:', Ic.radical()); print('d:', Id.radical())",
 'fact_d': "from sage.libs.singular.function import singular_function\nprint('fact:', singular_function('factorize')((x**2-1)*(y**2-1))); print('d:', Id.radical())",
}
for name, body in cases.items():
    code = pre + body + "\n"
    p = subprocess.run([sys.executable,'-u','-c',code], capture_output=True, text=True, cwd=r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10')
    out=(p.stdout or '').strip().splitlines(); err=(p.stderr or '').strip().splitlines()
    tail = err[-1] if err else ''
    print(name, 'rc=', p.returncode, '| lastout:', (out[-1] if out else '')[:120], '| err:', tail[:120])
