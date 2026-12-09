import os
import sys
import tempfile

sys.path.insert(0, r"D:\sn\singular-port")
import build_docs_batch as b

root = tempfile.mkdtemp(prefix="mjtest_")
sub = os.path.join(root, "en", "sub", "manual")
os.makedirs(sub)
page = os.path.join(sub, "index.html")
cdn = "https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-chtml.js"
with open(page, "w", encoding="utf-8") as f:
    f.write('<html><script defer="defer" src="%s"></script></html>' % cdn)
n = b.localize_mathjax(root, 0)
print("rewritten pages:", n)
text = open(page, encoding="utf-8").read()
print("page:", text[:160])
rel = os.path.relpath(os.path.join(root, "_static", "mathjax"), sub).replace(os.sep, "/")
expect = rel + "/tex-chtml.js"
print("expected rel:", expect)
print("replaced ok:", expect in text, "cdn gone:", cdn not in text)
print("assets copied:", os.path.exists(os.path.join(root, "_static", "mathjax", "tex-chtml.js")))
print("UNIT OK" if (n == 1 and expect in text and cdn not in text) else "UNIT FAILED")
import shutil
shutil.rmtree(root, ignore_errors=True)
