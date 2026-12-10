p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\features\all.py"
t = open(p, encoding="utf-8").read()
old = '''    import pkgutil
    import importlib
    import sage.features
    # Following https://packaging.python.org/guides/creating-and-discovering-plugins/#using-namespace-packages
    for finder, name, ispkg in pkgutil.iter_modules(sage.features.__path__, sage.features.__name__ + "."):
        module = importlib.import_module(name)
        try:
            af = module.all_features
        except AttributeError:
            pass
        else:
            if af != all_features:
                yield from af()'''
new = '''    import pkgutil
    import importlib
    import sage.features
    # Following https://packaging.python.org/guides/creating-and-discovering-plugins/#using-namespace-packages
    names = [name for finder, name, ispkg in
             pkgutil.iter_modules(sage.features.__path__,
                                  sage.features.__name__ + ".")]
    if not names:
        # [local native-Windows port] Under a meson-python editable install
        # sage.features.__path__ is a virtual path that pkgutil cannot scan,
        # so enumerate the package directory from the source tree instead.
        import os
        try:
            from sage.env import SAGE_SRC
        except Exception:
            SAGE_SRC = None
        feature_dir = None
        if SAGE_SRC:
            candidate = os.path.join(SAGE_SRC, "sage", "features")
            if os.path.isdir(candidate):
                feature_dir = candidate
        if feature_dir is not None:
            for entry in sorted(os.listdir(feature_dir)):
                if entry.startswith("_"):
                    continue
                if entry.endswith(".py"):
                    names.append(sage.features.__name__ + "." + entry[:-3])
                elif (os.path.isdir(os.path.join(feature_dir, entry))
                      and os.path.isfile(os.path.join(feature_dir, entry,
                                                      "__init__.py"))):
                    names.append(sage.features.__name__ + "." + entry)
    seen = set()
    for name in names:
        if name in seen:
            continue
        seen.add(name)
        try:
            module = importlib.import_module(name)
        except Exception:
            continue
        try:
            af = module.all_features
        except AttributeError:
            pass
        else:
            if af != all_features:
                yield from af()'''
if old in t:
    t = t.replace(old, new)
    open(p, "w", encoding="utf-8", newline="\n").write(t)
    print("features/all.py patched")
else:
    print("pattern not found")
