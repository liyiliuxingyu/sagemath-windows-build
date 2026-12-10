import ctypes, os
cands = [r"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\bin\libSingular.dll",
         r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\build\cp312\src\sage\libs\singular\libSingular.dll"]
for p in cands:
    print(p, os.path.exists(p))
for p in cands:
    if not os.path.exists(p): continue
    try:
        dll = ctypes.CDLL(p)
    except Exception as e:
        print("load ERR", p, e); continue
    for name in ["set_gftable_dir", "feFopen", "feResource"]:
        try:
            f = getattr(dll, name); print("EXPORT", os.path.basename(p), name, f)
        except Exception as e:
            print("noexport", os.path.basename(p), name)
