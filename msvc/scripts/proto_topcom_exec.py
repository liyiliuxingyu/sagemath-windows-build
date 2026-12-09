
import os, sys, time
from pexpect.popen_spawn import PopenSpawn
envroot = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev'
exe = os.path.join(envroot,'Library','bin','points2placingtriang.EXE')
env = dict(os.environ); env['PATH'] = os.path.join(envroot,'Library','bin') + ';' + env.get('PATH','')

def run(inp, skip_sync=True):
    p = PopenSpawn([exe], timeout=600)
    try:
        i = p.expect(r'Evaluating Commandline Options \.\.\.')
        j = p.expect(r'\.\.\. done\.')
        if not skip_sync:
            line = p.readline()
            print('  sync line:', repr(line))
        p.send(inp)
        p.send('X\nX\n')
        lines = []
        while True:
            try:
                line = p.readline()
            except Exception as e:
                print('  readline exc', type(e).__name__, str(e)[:120]); break
            if not line:
                break
            lines.append(line)
        print('  lines:', [l.strip() for l in lines])
    finally:
        try: p.proc.kill()
        except Exception: pass

print('skip_sync=True  probe:')
run('[[0,1],[1,1]]')
print('skip_sync=True  cube:')
run('[[0,0,1],[1,0,1],[0,1,1],[1,1,1]]')
print('skip_sync=False probe:')
run('[[0,1],[1,1]]', skip_sync=False)
