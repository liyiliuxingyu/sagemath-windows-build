import pkgutil
import sage.features
mods = list(pkgutil.iter_modules(sage.features.__path__, sage.features.__name__ + "."))
print("modules found:", len(mods), mods[:5])
from sage.features.all import all_features
feats = list(all_features())
print("features:", len(feats))
