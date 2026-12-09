
import os, subprocess, glob, shutil
envroot = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev'
env = dict(os.environ); env['PATH'] = os.path.join(envroot,'Library','bin') + ';' + env.get('PATH','')
binp = r'D:\sn\winports\build\topcom\bin'
dat = r'D:\sn\winports\pkgs\topcom_ex\topcom-1.1.2\examples\cube_2.dat'
inp = open(dat,'rb').read()
tests = ['points2placingtriang', 'points2alltriangs', 'points2chiro', 'cube_2']
for name in ['points2placingtriang', 'points2alltriangs', 'points2chiro']:
    exe = os.path.join(binp, name + '.exe')
    p = subprocess.run([exe], input=inp, capture_output=True, timeout=120, env=env)
    print(name, 'rc', p.returncode, 'out', p.stdout[:200], 'err', p.stderr[:150])
# copy all exes to env Library\bin
count = 0
for exe in glob.glob(os.path.join(binp, '*.exe')):
    shutil.copy2(exe, os.path.join(envroot, 'Library', 'bin', os.path.basename(exe)))
    count += 1
print('copied', count, 'exes to env Library\\bin')
