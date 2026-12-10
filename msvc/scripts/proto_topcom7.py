
import os, subprocess
envroot = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev'
binp = os.path.join(envroot, 'Library', 'bin')
env = dict(os.environ); env['PATH'] = binp + ';' + env.get('PATH', '')
dat = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\topcom_ex\topcom-1.1.2\examples\cube_2.dat'
inp = open(dat, 'rb').read()
exe = os.path.join(binp, 'points2placingtriang.exe')
p = subprocess.run([exe, '-d'], input=inp, capture_output=True, timeout=60, env=env)
print('rc:', p.returncode)
print('stdout:', p.stdout[:300])
print(p.stderr.decode(errors='replace')[:6000])
