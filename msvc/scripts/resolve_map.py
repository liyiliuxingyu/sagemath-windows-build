import re, subprocess, os

# get section virtual addresses from dumpbin headers
bat = r'''@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
dumpbin /nologo /headers "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\gap.exe" > "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\headers.txt" 2>&1
'''
open(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\get_headers.bat", "w", encoding="ascii", newline=chr(13)+chr(10)).write(bat)
os.system(r"cmd /c D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\get_headers.bat")

sections = []
in_sec = False
for line in open(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\headers.txt", encoding="utf-8", errors="replace"):
    m = re.match(r"\s*([0-9A-F]+)\s+name\s*=\s*(\S+)", line)
    # text format: "SECTION HEADER #1" then "name = .text"...
    pass
cur = {}
for line in open(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\headers.txt", encoding="utf-8", errors="replace"):
    m = re.match(r"\s*SECTION HEADER #(\d+)", line)
    if m:
        cur = {"no": int(m.group(1))}
        sections.append(cur)
        continue
    m = re.match(r"\s*([0-9A-F]+) virtual address", line)
    if m and cur is not None:
        cur["va"] = int(m.group(1), 16)
print("sections:", [(s.get("no"), hex(s.get("va", 0))) for s in sections])

# parse map symbols
syms = []
pat = re.compile(r"^\s*([0-9A-F]{4}):([0-9A-F]{8})\s+(\S+)")
for line in open(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap-msvc\gap.map", encoding="utf-8", errors="replace"):
    m = pat.match(line)
    if not m:
        continue
    sec = int(m.group(1), 16)
    off = int(m.group(2), 16)
    sym = m.group(3)
    # section numbering in map is 1-based in order; sections list from dumpbin
    idx = sec - 1
    if idx < 0 or idx >= len(sections):
        continue
    rva = sections[idx].get("va", 0) + off
    syms.append((rva, sym))
syms.sort()
target = 0xC9B21
import bisect
addrs = [s[0] for s in syms]
i = bisect.bisect_right(addrs, target) - 1
print("target rva:", hex(target))
for k in range(max(0, i-2), min(len(syms), i+4)):
    print(hex(syms[k][0]), syms[k][1])
