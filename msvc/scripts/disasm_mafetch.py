import subprocess
objdump = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\\Library\\bin\\llvm-objdump.exe'
dll = r'D:\\sn\\singular-port\\install\\lib\\libSingular.dll'
start = 6442949668
p = subprocess.run([objdump, '-d', '--start-address=' + hex(start), '--stop-address=' + hex(start+0x400), dll], capture_output=True, text=True, errors='replace')
print(p.stdout)