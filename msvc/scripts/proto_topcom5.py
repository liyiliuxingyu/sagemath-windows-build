
import os, subprocess
envroot = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev'
binp = os.path.join(envroot, 'Library', 'bin')
env = dict(os.environ); env['PATH'] = binp + ';' + env.get('PATH', '')
dat = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\topcom_ex\topcom-1.1.2\examples\cube_2.dat'
inp = open(dat, 'rb').read()
print('input:', inp[:200])
for name in ['points2placingtriang', 'points2alltriangs']:
    exe = os.path.join(binp, name + '.exe')
    try:
        p = subprocess.run([exe], input=inp, capture_output=True, timeout=60, env=env)
        print(name, 'rc:', p.returncode)
        print('  out:', p.stdout[:500])
        print('  err:', p.stderr[:1500])
    except Exception as e:
        print(name, 'EXC', type(e).__name__, str(e)[:200])
