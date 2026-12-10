
import os, sys, shlex, time
from pexpect.popen_spawn import PopenSpawn

envroot = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev'
env = dict(os.environ)
env['PATH'] = os.path.join(envroot, 'Library', 'bin') + ';' + env.get('PATH', '')
env['TERM'] = 'dumb'
env['SINGULARPATH'] = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\install\share\singular\LIB'
exe = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\install\bin\Singular.exe'
args = [exe, '-t', '--ticks-per-sec', '1000', '--cntrlc=a']
p = PopenSpawn(args, timeout=30, maxread=4194304, env=env)
p.closed = False
p.child_fd = p.proc.stdin.fileno()
try:
    idx = p.expect(b'> ', timeout=20)
    print('initial prompt idx:', idx, 'before:', p.before[:300])
except Exception as e:
    print('startup failed:', type(e).__name__)
    print('output:', p.before[:1000] if p.before else None)
    sys.exit(1)
p.sendline('2+3;')
p.expect(b'> ', timeout=20)
print('2+3 =>', p.before)
p.sendline('ring r=0,(x,y),lp; ideal I=x2-y, y2-x; std(I);')
p.expect(b'> ', timeout=60)
print('gb =>', p.before)
os.write(p.child_fd, b'1+1;\n')
p.expect(b'> ', timeout=20)
print('os.write =>', p.before)
p.sendline('quit;')
time.sleep(0.5)
print('poll:', p.proc.poll())
print('OK')
