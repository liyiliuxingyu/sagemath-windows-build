from sage.features.all import all_features
print([(f.name, f.is_present().is_present) for f in all_features() if f.name in ("snappy","lrslib","lrcalc_python","cvxopt")])
