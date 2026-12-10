
import os, subprocess
envroot = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev'
env = dict(os.environ); env['PATH'] = os.path.join(envroot,'Library','bin') + ';' + env.get('PATH','')
dat = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\topcom_ex\topcom-1.1.2\examples\cube_2.dat'
inp = open(dat,'rb').read()
for cand in [r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\build\topcom\progs\points2placingtriang.exe',
             r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\build\topcom\bin\points2placingtriang.exe',
             os.path.join(envroot,'Library','bin','points2placingtriang.exe')]:
    if not os.path.exists(cand):
        print(cand, 'MISSING'); continue
    try:
        p = subprocess.run([cand], input=inp, capture_output=True, timeout=60, env=env)
        print(cand)
        print('  rc', p.returncode, 'out', p.stdout[:200], 'err', p.stderr[:300])
    except Exception as e:
        print(cand, 'EXC', type(e).__name__, str(e)[:120])
