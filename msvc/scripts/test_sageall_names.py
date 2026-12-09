import sage.all as a
for n in ["SymmetricGroup", "PermutationGroup", "PermutationGroupElement", "libgap", "GL", "dihedral_group"]:
    print(n, hasattr(a, n), flush=True)
print("FAILED modules count:", len(getattr(a, "_failed_modules", [])))
for item in getattr(a, "_failed_modules", [])[:20]:
    print("FAILED:", item, flush=True)
