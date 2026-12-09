
import os, subprocess
envroot = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev'
binp = os.path.join(envroot, 'Library', 'bin')
env = dict(os.environ); env['PATH'] = binp + ';' + env.get('PATH', '')
exe = os.path.join(binp, 'points2placingtriang.exe')

for args in ([], ['--help'], ['-h'], ['-v']):
    try:
        p = subprocess.run([exe] + args, input=b'[[0,1],[1,1]]X\nX\n', capture_output=True, timeout=30, env=env)
        print('ARGS', args, 'rc', p.returncode)
        print('  stdout:', p.stdout[:300])
        print('  stderr:', p.stderr[:800])
    except Exception as e:
        print('ARGS', args, 'EXC', type(e).__name__, str(e)[:200])
