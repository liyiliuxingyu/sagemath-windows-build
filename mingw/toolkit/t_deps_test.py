import os
os.add_dll_directory(r'D:\Users\liyi\Documents\deepseek-harness\sagemath\mingw\prefix\bin')
import importlib
mods=['numpy','scipy','matplotlib','PIL','contourpy','kiwisolver','markupsafe','fontTools','psutil','tornado','zmq','debugpy','argon2._ffi_binding','cffi','fpylll','ppl','cvxopt','gmpy2','cypari2','cysignals','memory_allocator','primecountpy','_cffi_backend']
for m in mods:
    try:
        mod=importlib.import_module(m)
        print('OK',m,getattr(mod,'__version__',''))
    except Exception as e:
        print('FAIL',m,repr(e))
