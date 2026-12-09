import shutil
for exe in ("java", "info", "magick", "convert", "ffmpeg", "dot", "khoca", "rubiks", "phitigra"):
    print("%-10s -> %s" % (exe, shutil.which(exe)))
from sage.features.all import all_features
names = [f.name for f in all_features()]
print("num features:", len(names))
targets = ["kenzo", "rubiks", "khoca", "graph_genus", "phitigra", "jmol", "info", "ffmpeg", "imagemagick", "dot2tex", "database_cubic_hecke", "sloane_database", "regina", "snappy"]
for t in targets:
    print(t in names, t)
