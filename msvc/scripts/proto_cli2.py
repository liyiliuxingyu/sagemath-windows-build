
import os, sys, time
from pexpect.popen_spawn import PopenSpawn

envroot = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev'
env = dict(os.environ)
env['PATH'] = os.path.join(envroot, 'Library', 'bin') + ';' + env.get('PATH', '')
env['TERM'] = 'dumb'
exe = os.path.join(envroot, 'Library', 'bin', 'Singular.exe')
print('exe exists:', os.path.exists(exe))
args = [exe, '-t', '--ticks-per-sec', '1000', '--cntrlc=a']
p = PopenSpawn(args, timeout=30, maxread=4194304, env=env)
p.closed = False
p.child_fd = p.proc.stdin.fileno()
idx = p.expect(b'> ', timeout=25)
print('initial prompt idx:', idx)
print('before:', p.before[:500])
p.sendline('2+3;')
p.expect(b'> ', timeout=20)
print('2+3 =>', p.before)
p.sendline('LIB "all.lib";')
p.expect(b'> ', timeout=120)
print('all.lib =>', p.before[:300])
p.sendline('quit;')
time.sleep(0.5)
print('poll:', p.proc.poll())
print('OK')
