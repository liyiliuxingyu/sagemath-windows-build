
import importlib
mods = ['numpy', 'scipy', 'sympy', 'matplotlib', 'networkx', 'pytest', 'sphinx',
        'jupyter', 'jupyterlab', 'ipykernel', 'cvxopt', 'pycosat', 'pysat',
        'fpylll', 'pplpy', 'PyNormaliz', 'igraph', 'sage', 'cypari2', 'cypari',
        'flint', 'singular', 'gap', 'maxima', 'giac', 'fricas', 'kenzo', 'rubik',
        'pysingular', 'cdd', 'lrs', 'normaliz', 'cotton', 'cysignals', 'memory_allocator',
        'sage_numerical_backends_coin']
for m in mods:
    try:
        importlib.import_module(m)
        print("OK   " + m)
    except Exception as e:
        print("MISS %-28s %s" % (m, type(e).__name__))
