p = r'D:\\sn\\sage-10.10\\src\\sage\\cli\\__init__.py'.replace(chr(92)*2, chr(92))
t = open(p, encoding='utf-8').read()

# 1) fix return value of _run_docbuild
old = '    try:' + chr(10) + '        return docmain.main()' + chr(10) + '    except SystemExit as exc:'
new = '    try:' + chr(10) + '        result = docmain.main()' + chr(10) + '        return 0 if result is None else int(result)' + chr(10) + '    except SystemExit as exc:'
assert old in t, 'docmain return block not found'
t = t.replace(old, new, 1)

# 2) drop debug code blocks
import re
t = re.sub(r'    if os\.environ\.get\("SAGE_CLI_DEBUG"\):' + chr(10) + r'        with open\(r"D:.*?chr\(10\)\)' + chr(10), '', t)
# also remove the standalone parse debug block
t = t.replace('    if os.environ.get("SAGE_CLI_DEBUG"):' + chr(10) + '        with open(r"D:\\\\sn\\\\singular-port\\\\cli_calls.log".replace(chr(92)*2, chr(92)), "a", encoding="utf-8") as _f:' + chr(10) + '            _f.write("parse_args %r (pid %d)" % (input_args, os.getpid()) + chr(10))' + chr(10), '')
assert 'SAGE_CLI_DEBUG' not in t, 'debug code still present'
open(p, 'w', encoding='utf-8', newline=chr(10)).write(t)
print('fixed _run_docbuild return and removed debug code')
