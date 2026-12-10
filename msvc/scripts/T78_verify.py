import glob, importlib, os, json, time
t0 = time.time()
from sage.version import version  # noqa

featdir = r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\features'
mods = sorted(os.path.basename(p)[:-3] for p in glob.glob(featdir + r'\*.py'))
mods = [m for m in mods if m not in ('__init__', 'all', 'gap')]

want = set(['32_bit','benzene','brial','buckygen','cplex','csdp','flatter','fricas',
 'giac','gurobi','jupymake','kenzo','khoca',
 'macaulay2','magma','maple','mathematica','mathics','matlab','octave','plantri',
 'ptyprocess','rankwidth','regina','rpy2','rubiks','sage.libs.giac','sage.libs.linbox',
 'sage_numerical_backends_coin','scilab','sloane_database'])
found = {}
for m in mods:
    try:
        module = importlib.import_module('sage.features.' + m)
        af = getattr(module, 'all_features', None)
        if af is None:
            continue
        for f in af():
            if f.name in want:
                try:
                    r = f.is_present()
                    found[f.name] = (bool(r), (r.reason or '')[:220], m)
                except Exception as exc:
                    found[f.name] = ('ERR', type(exc).__name__ + ': ' + str(exc)[:160], m)
    except Exception as exc:
        pass
rows = []
for name in sorted(want):
    if name in found:
        present, reason, mod = found[name]
        rows.append({'name': name, 'present': present, 'reason': reason})
        print('%-32s %-8s %s' % (name, str(present), reason))
    else:
        print('%-32s NOT-FOUND' % name)
extras = {'gap_package_atlasrep': 'blocked (GAP/libgap not usable in native Python, T02/T03)',
          'gap_package_hap': 'blocked (GAP/libgap not usable in native Python, T02/T03)'}
for name, reason in extras.items():
    rows.append({'name': name, 'present': False, 'reason': reason})
    print('%-32s %-8s %s' % (name, 'False', reason))
print('secs', round(time.time()-t0,1))
with open(r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\T78_verify.json', 'w', encoding='utf-8') as fh:
    json.dump(rows, fh, indent=1)
