
import os, subprocess, sys
envroot = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev'
exe = os.path.join(envroot, 'Library', 'bin', 'points2placingtriang.exe')
env = dict(os.environ)
env['PATH'] = os.path.join(envroot, 'Library', 'bin') + ';' + env.get('PATH', '')
inp = b'[[0,0],[1,0],[0,1]]\nX\nX\n'
print('running', exe)
p = subprocess.run([exe], input=inp, capture_output=True, timeout=60, env=env)
print('returncode:', p.returncode)
print('stdout:', p.stdout[:2000])
print('stderr:', p.stderr[:1000])
