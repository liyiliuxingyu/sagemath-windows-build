import sys, faulthandler
faulthandler.enable()
print("step: sage.libs.gap.element", flush=True)
try:
    import sage.libs.gap.element as e
    print("element import OK:", e.__name__, flush=True)
except BaseException as ex:
    print("element FAILED:", type(ex).__name__, ex, flush=True)
print("step: sage.libs.gap.util", flush=True)
try:
    import sage.libs.gap.util as u
    print("util import OK", flush=True)
except BaseException as ex:
    print("util FAILED:", type(ex).__name__, ex, flush=True)
print("step: sage.libs.gap.libgap", flush=True)
try:
    import sage.libs.gap.libgap as lg
    print("libgap module import OK", flush=True)
except BaseException as ex:
    print("libgap module FAILED:", type(ex).__name__, ex, flush=True)
print("DONE", flush=True)
