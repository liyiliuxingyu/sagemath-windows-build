
import os, subprocess
envroot = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev'
env = dict(os.environ); env['PATH'] = os.path.join(envroot,'Library','bin') + ';' + env.get('PATH','')
exe = os.path.join(envroot,'Library','bin','points2placingtriang.exe')
dat = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\topcom_ex\topcom-1.1.2\examples\cube_2.dat'
print('=== file mode cube_2.dat ===')
p = subprocess.run([exe, '-i', dat], capture_output=True, timeout=120, env=env)
print('rc', p.returncode)
print('out:', p.stdout[:500])
print('err:', p.stderr[:500])
print()
print('=== file mode minimal input ===')
tmp = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\topcom_in_test.dat'
open(tmp, 'wb').write(b'[[0,0,1],[1,0,1],[0,1,1],[1,1,1]]')
p = subprocess.run([exe, '-i', tmp], capture_output=True, timeout=120, env=env)
print('rc', p.returncode)
print('out:', p.stdout[:500])
print('err:', p.stderr[:300])
print()
print('=== stdin same input again ===')
p = subprocess.run([exe], input=open(tmp,'rb').read(), capture_output=True, timeout=120, env=env)
print('rc', p.returncode, 'out:', p.stdout[:300], 'err:', p.stderr[:300])
