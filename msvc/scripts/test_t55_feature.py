from sage.features.all import all_features
names = ["lrslib", "snappy", "regina", "kenzo", "khoca", "jupymake", "rubiks"]
print([(f.name, f.is_present().is_present) for f in all_features() if f.name in names], flush=True)
print("DONE", flush=True)
