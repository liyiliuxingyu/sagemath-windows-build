
import os, subprocess
envroot = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev'
env = dict(os.environ); env['PATH'] = os.path.join(envroot,'Library','bin') + ';' + env.get('PATH','')
exe = os.path.join(envroot,'Library','bin','points2placingtriang.exe')
for inp in [b'[[0,1],[1,1]]X\nX\n', b'[[0,1],[1,1]]\nX\nX\n', b'[[0,1],[1,1]]X\nX', b'[[0,1],[1,1]]\n']:
    p = subprocess.run([exe], input=inp, capture_output=True, timeout=60, env=env)
    print('input:', inp, 'rc', p.returncode, 'out', p.stdout[:200], 'err', p.stderr[:200])
