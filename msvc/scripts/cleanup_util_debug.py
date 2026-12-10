p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\libs\gap\util.pyx"
t = open(p, encoding="utf-8").read()

blocks = [
'''        try:
            import sys as _sys
            print("DBGEH: enter error_handler", file=_sys.stderr, flush=True)
        except BaseException:
            pass
''',
'''        try:
            import sys as _sys
            print("DBGEH: after GAP_EnterStack", file=_sys.stderr, flush=True)
        except BaseException:
            pass
''',
'''        try:
            import sys as _sys
            print("DBGEH: before close_error_output", file=_sys.stderr, flush=True)
        except BaseException:
            pass
''',
'''        try:
            import sys as _sys
            print("DBGEH: after close_error_output", file=_sys.stderr, flush=True)
        except BaseException:
            pass
''',
'''        try:
            import sys as _sys
            print("DBGEH: before extract", file=_sys.stderr, flush=True)
        except BaseException:
            pass
''',
'''        try:
            import sys as _sys
            print("DBGEH: after extract:", repr(msg), file=_sys.stderr, flush=True)
        except BaseException:
            pass
''',
'''        try:
            import sys as _sys
            print("DBGEH: finally reset ERROR_OUTPUT", file=_sys.stderr, flush=True)
        except BaseException:
            pass
''',
'''        try:
            import sys as _sys
            print("DBGEH: finally after reset", file=_sys.stderr, flush=True)
        except BaseException:
            pass
''',
'''            try:
                import sys as _sys
                print("DBGEV: before error_handler_check_exception", file=_sys.stderr, flush=True)
            except BaseException:
                pass
''',
'''            try:
                import sys as _sys
                print("DBGEV: after error_handler_check_exception", file=_sys.stderr, flush=True)
            except BaseException:
                pass
''',
'''        try:
            import sys as _sys
            print("DBGEV: before GAP_Leave", file=_sys.stderr, flush=True)
        except BaseException:
            pass
''',
'''        try:
            import sys as _sys
            print("DBGEV: after GAP_Leave", file=_sys.stderr, flush=True)
            print("DBGEV: before gap_sig_off", file=_sys.stderr, flush=True)
        except BaseException:
            pass
''',
'''        try:
            import sys as _sys
            print("DBGEV: after gap_sig_off", file=_sys.stderr, flush=True)
        except BaseException:
            pass
''',
]
removed = 0
for b in blocks:
    n = t.count(b)
    t = t.replace(b, "")
    removed += n
open(p, "w", encoding="utf-8", newline="\n").write(t)
print("removed debug blocks:", removed)
if "DBGE" in t:
    print("WARNING leftover DBGE markers")
