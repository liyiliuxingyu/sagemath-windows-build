import threading, traceback, sys
print("start", flush=True)
threading.stack_size(128 * 1024 * 1024)
def run():
    try:
        import sage.libs.gap.libgap
        print("libgap ok", flush=True)
    except BaseException:
        traceback.print_exc()
t = threading.Thread(target=run)
t.start()
t.join()
print("done", flush=True)
