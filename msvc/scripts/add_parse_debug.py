p = r'D:\\sn\\sage-10.10\\src\\sage\\cli\\__init__.py'.replace(chr(92)*2, chr(92))
t = open(p, encoding='utf-8').read()
old = '    args = parser.parse_args(input_args)'
new = '    if os.environ.get("SAGE_CLI_DEBUG"):' + chr(10) + '        with open(r"D:\\\\sn\\\\singular-port\\\\cli_calls.log".replace(chr(92)*2, chr(92)), "a", encoding="utf-8") as _f:' + chr(10) + '            _f.write("parse_args %r (pid %d)" % (input_args, os.getpid()) + chr(10))' + chr(10) + old
assert old in t
t = t.replace(old, new, 1)
open(p, 'w', encoding='utf-8', newline=chr(10)).write(t)
print('parse debug added')
