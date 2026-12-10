import os, glob, json
docdir = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\build\cp312\src\doc"
html = os.path.join(docdir, "html")
docs = []
for root, dirs, files in os.walk(html):
    if "index.html" in files:
        rel = os.path.relpath(root, html).replace("\\", "/")
        if rel == ".":
            continue
        docs.append(rel)
docs = sorted(docs)
json.dump(docs, open(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\docs_manuals.json", "w"), indent=1)
print("manuals:", len(docs))
print("\n".join(docs[:10]))
