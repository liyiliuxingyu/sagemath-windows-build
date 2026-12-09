from sage.features.all import all_features
names = ["gap_package_atlasrep","gap_package_design","gap_package_polenta","sage.symbolic"]
for f in all_features():
    if f.name in names:
        try:
            r = f.is_present()
            print(f.name, "->", r)
        except Exception as e:
            import traceback
            print(f.name, "EXC:", type(e).__name__, str(e)[:200])
            traceback.print_exc(limit=3)
print("DONE")
