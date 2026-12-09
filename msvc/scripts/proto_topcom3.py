
import os, subprocess
envroot = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev'
exe = os.path.join(envroot, 'Library', 'bin', 'points2placingtriang.exe')
env = dict(os.environ)
env['PATH'] = os.path.join(envroot, 'Library', 'bin') + ';' + env.get('PATH', '')
for inp in [b'[[0,1],[1,1]]X\nX\n', b'[[0,1],[1,1]]\nX\nX\n', b'[[0,0],[1,0],[0,1]]X\nX\n', b'[[0,0],[1,0],[0,1]]\nX\nX\n']:
    try:
        p = subprocess.run([exe], input=inp, capture_output=True, timeout=30, env=env)
        print('input:', inp)
        print('  rc:', p.returncode, 'out:', p.stdout[:200], 'err:', p.stderr[:200])
    except Exception as e:
        print('input:', inp, 'EXC', type(e).__name__, str(e)[:150])
