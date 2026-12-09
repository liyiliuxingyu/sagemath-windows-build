import ctypes, sys, os, traceback
UCRT = ctypes.CDLL("ucrtbase")
HANDLER = ctypes.CFUNCTYPE(None, ctypes.c_wchar_p, ctypes.c_wchar_p,
                           ctypes.c_wchar_p, ctypes.c_uint, ctypes.c_void_p)
log = open(r"D:\sn\singular-port\t91_invalidparam.log", "w", encoding="utf-8", buffering=1)
def handler(expression, function, file, line, pformatter):
    try:
        log.write("INVALID_PARAM: function=%r file=%r line=%r expr=%r\n" % (function, file, line, expression))
        log.flush()
    except BaseException:
        pass
    return None
h = HANDLER(handler)
UCRT._set_invalid_parameter_handler(h)
print("handler installed", flush=True)
sys.path.insert(0, r"D:\sn\singular-port")
try:
    import sage.libs.gap.libgap as g
    print("eval:", g.libgap.eval("1+1"), flush=True)
except BaseException:
    traceback.print_exc()
print("DONE", flush=True)
