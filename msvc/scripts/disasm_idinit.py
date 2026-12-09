import subprocess, re
objdump = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\\Library\\bin\\llvm-objdump.exe'
dll = r'D:\\sn\\singular-port\\install\\lib\\libSingular.dll'
map = open(r'D:\\sn\\singular-port\\libSingular.map', encoding='utf-8', errors='replace').read()
addr = None
for line in map.splitlines():
    if 'idInit@' in line:
        m = re.search(r'\s([0-9a-fA-F]{16})\s', line)
        if m: addr = int(m.group(1), 16); break
print('idInit addr', hex(addr) if addr else None)
if addr:
    p = subprocess.run([objdump, '-d', '--start-address=' + hex(addr), '--stop-address=' + hex(addr+0x120), dll], capture_output=True, text=True, errors='replace')
    print(p.stdout)