
import os, sys, time
from pexpect.popen_spawn import PopenSpawn

envroot = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev'
env = dict(os.environ)
env['PATH'] = os.path.join(envroot, 'Library', 'bin') + ';' + env.get('PATH', '')
exe = os.path.join(envroot, 'Library', 'bin', 'points2placingtriang.exe')
print('exe:', os.path.exists(exe))
p = PopenSpawn([exe], timeout=600)
print('spawned pid', p.pid)
try:
    i = p.expect(r'Evaluating Commandline Options \.\.\.', timeout=30)
    print('opt pattern idx', i, 'before:', p.before[:300])
    i = p.expect(r'\.\.\. done\.', timeout=30)
    print('done idx', i, 'before:', p.before[:300])
    line = p.readline()
    print('line after done:', repr(line))
    p.send('[[0,0],[1,0],[0,1]]')
    p.send('X\nX\n')
    out = []
    while True:
        try:
            line = p.readline()
        except Exception as e:
            print('readline exc:', type(e).__name__, str(e)[:200])
            break
        if not line:
            break
        out.append(line)
    print('output lines:', [l.decode(errors='replace').strip() for l in out][:10])
finally:
    try:
        p.proc.kill()
    except Exception:
        pass
print('DONE')
