p = r'D:\\sn\\sage-10.10\\src\\sage\\geometry\\polyhedron\\palp_database.py'.replace(chr(92)*2, chr(92))
t = open(p, encoding='utf-8').read()
start = t.find("if sys.platform == 'win32':")
assert start > 0, 'win32 block not found'
end = t.find('else:', start)
assert end > start
tail = t.find('from sage.interfaces.process import terminate', end)
assert tail > end
tail_end = tail + len('from sage.interfaces.process import terminate')
replacement = 'from sage.interfaces.process import terminate'
# drop the local fallback block, keep the regular import
t = t[:start] + t[tail_end:]
open(p, 'w', encoding='utf-8', newline=chr(10)).write(t)
print('palp_database reverted to upstream import')
print('has sys import:', 'import sys' in t.split(chr(10))[0:40])
