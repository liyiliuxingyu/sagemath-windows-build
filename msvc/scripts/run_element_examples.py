import sys, doctest, traceback
print("import sage.all", flush=True)
import sage.all
import sage.libs.gap.element as el
print("module imported", flush=True)
src_path = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\libs\gap\element.pyx"
text = open(src_path, encoding="utf-8", errors="replace").read()
parser = doctest.DocTestParser()
examples = parser.get_examples(text)
print("examples:", len(examples), flush=True)
ns = dict(vars(sage.all))
ns.update({k: v for k, v in vars(el).items() if not k.startswith("__")})
for i, ex in enumerate(examples):
    opts = ex.options
    if "SKIP" in opts.get(doctest.SKIP, "") if False else False:
        continue
    try:
        skip = bool(opts) and any("SKIP" in str(k) for k in [])
    except Exception:
        skip = False
    line = ex.source.strip().split("\n")[0][:100]
    print("EX", i, repr(line), flush=True)
    try:
        code = compile(ex.source, "<ex-%d>" % i, "single")
        exec(code, ns)
    except BaseException as e:
        print("EX", i, "raised", type(e).__name__, str(e)[:120], flush=True)
print("ALL EXAMPLES DONE", flush=True)
