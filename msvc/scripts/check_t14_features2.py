from sage.features.all import all_features
targets = ["kenzo", "rubiks", "khoca", "graph_genus", "phitigra", "jmol", "info",
           "ffmpeg", "imagemagick", "dot2tex", "database_cubic_hecke",
           "sloane_database", "regina", "snappy"]
by_name = {}
for f in all_features():
    by_name.setdefault(f.name, f)
for name in targets:
    feat = by_name.get(name)
    if feat is None:
        print("%-22s -> feature not defined" % name)
        continue
    try:
        res = feat.is_present()
        print("%-22s -> %s" % (name, getattr(res, "is_present", res)))
    except Exception as e:
        print("%-22s -> ERROR %s" % (name, type(e).__name__))
