p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\libs\coxeter3\decl.pxd"
t = open(p, encoding="utf-8").read()
t = t.replace('cdef cppclass c_Type "coxeter::Type":', 'cdef cppclass c_Type "type::Type":')
t = t.replace('cdef cppclass c_CoxGroup "coxeter::CoxGroup":', 'cdef cppclass c_CoxGroup "coxgroup::CoxGroup":')
open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
print("decl.pxd namespaces patched for coxeter3 1.1 headers")
