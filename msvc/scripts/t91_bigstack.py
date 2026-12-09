import threading, sys
print("start", flush=True)
threading.stack_size(128 * 1024 * 1024)
result = {}
def run():
    try:
        import sage.libs.gap.libgap
        result["ok"] = True
        print("libgap ok", flush=True)
    except BaseException as e:
        result["exc"] = repr(e)
        print("EXC", e, flush=True)
t = threading.Thread(target=run)
t.start()
t.join()
print("done", result, flush=True)
