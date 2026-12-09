import sys, doctest
print("import sage.all", flush=True)
import sage.all
import sage.libs.gap.element as el
print("module imported", flush=True)
finder = doctest.DocTestFinder()
tests = finder.find(el)
print("doctests:", len(tests), flush=True)
ns = dict(vars(sage.all))
ns.update({k: v for k, v in vars(el).items() if not k.startswith("__")})
count = 0
for t in tests:
    print("TEST", t.name, "examples", len(t.examples), flush=True)
    for ex in t.examples:
        count += 1
        line = ex.source.strip().split("\n")[0][:120]
        print("EX", count, repr(line), flush=True)
        try:
            code = compile(ex.source, "<ex-%d>" % count, "single")
            exec(code, ns)
        except BaseException as e:
            print("EX", count, "raised", type(e).__name__, str(e)[:100], flush=True)
print("ALL DONE", count, flush=True)
