p = r'D:\\sn\\sage-10.10\\src\\sage\\cli\\__init__.py'.replace(chr(92)*2, chr(92))
t = open(p, encoding='utf-8').read()
if 'SAGE_CLI_DEBUG' not in t:
    old1 = 'def _dispatch_compat_command(args):'
    new1 = 'def _dispatch_compat_command(args):' + chr(10) + '    if os.environ.get("SAGE_CLI_DEBUG"):' + chr(10) + '        with open(r"D:\\\\sn\\\\singular-port\\\\cli_calls.log".replace(chr(92)*2, chr(92)), "a", encoding="utf-8") as _f:' + chr(10) + '            _f.write("dispatch %r argv=%r" % (args, sys.argv) + chr(10))'
    t = t.replace(old1, new1, 1)
    old2 = 'def _run_docbuild(argv):'
    new2 = 'def _run_docbuild(argv):' + chr(10) + '    if os.environ.get("SAGE_CLI_DEBUG"):' + chr(10) + '        with open(r"D:\\\\sn\\\\singular-port\\\\cli_calls.log".replace(chr(92)*2, chr(92)), "a", encoding="utf-8") as _f:' + chr(10) + '            _f.write("docbuild start argv=%r" % (argv,) + chr(10))'
    t = t.replace(old2, new2, 1)
    open(p, 'w', encoding='utf-8', newline=chr(10)).write(t)
    print('debug logging added')
else:
    print('already present')
