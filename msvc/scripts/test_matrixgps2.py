import sys, faulthandler
faulthandler.enable()
steps = [
 "sage.groups.matrix_gps.finitely_generated_gap",
 "sage.groups.matrix_gps.group_element_gap",
 "sage.groups.matrix_gps.linear",
]
for m in steps:
    print("IMPORT", m, flush=True)
    try:
        __import__(m, fromlist=['*'])
        print("OK", m, flush=True)
    except BaseException as e:
        print("FAIL", m, type(e).__name__, str(e)[:300], flush=True)
print("DONE", flush=True)
