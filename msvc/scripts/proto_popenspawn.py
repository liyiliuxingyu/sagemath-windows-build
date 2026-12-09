
import os, sys, shlex, time
from pexpect.popen_spawn import PopenSpawn

env = {k: v for k, v in os.environ.items()}
env['TERM'] = 'dumb'
exe = os.path.join(r'D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev', 'Library', 'bin', 'Singular.exe')
print('exe:', exe, os.path.exists(exe))
cmd = shlex.quote(exe) + ' -t --ticks-per-sec 1000 --cntrlc=a'
print('cmd string:', cmd)
args = shlex.split(cmd, posix=False)
args = [a[1:-1] if len(a) > 2 and a[0] == a[-1] and a[0] in ("'", '"') else a for a in args]
print('args:', args)

p = PopenSpawn(args, timeout=30, maxread=4194304, env=env)
p.closed = False
p.child_fd = p.proc.stdin.fileno()
print('pid', p.pid)
idx = p.expect(b'> ')
print('initial prompt idx:', idx, 'before:', p.before)
p.sendline('2+3;')
p.expect(b'> ')
print('after 2+3 before:', p.before)
p.sendline('ring r=0,(x,y),lp; ideal I=x2-y, y2-x; std(I);')
p.expect(b'> ')
print('gb before:', p.before)
# test os.write path
os.write(p.child_fd, b'1+1;\n')
p.expect(b'> ')
print('os.write before:', p.before)
# quit
try:
    p.sendline('quit;')
except Exception as e:
    print('quit send err', e)
time.sleep(0.5)
print('isalive:', p.proc.poll())
print('OK')
