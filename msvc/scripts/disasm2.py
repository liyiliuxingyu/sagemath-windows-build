import subprocess
objdump = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\\Library\\bin\\llvm-objdump.exe'
dll = r'D:\\sn\\singular-port\\install\\lib\\libSingular.dll'
p = subprocess.run([objdump, '-d', '--start-address=0x18003e240', '--stop-address=0x18003e2e0', dll], capture_output=True, text=True, errors='replace')
print(p.stdout)