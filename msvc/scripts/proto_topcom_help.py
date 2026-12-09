
import os, subprocess
envroot = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev'
env = dict(os.environ); env['PATH'] = os.path.join(envroot,'Library','bin') + ';' + env.get('PATH','')
exe = os.path.join(envroot,'Library','bin','points2placingtriang.exe')
p = subprocess.run([exe, '--help'], capture_output=True, timeout=60, env=env)
print(p.stdout.decode(errors='replace'))
