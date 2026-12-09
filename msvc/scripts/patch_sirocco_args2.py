p = r"D:\sn\winports\build\sirocco\sirocco.cpp"
t = open(p, encoding="latin-1").read()
n = t.count("(cdegree, MPIcoefcomp)")
t = t.replace("(cdegree, MPIcoefcomp)", "(cdegree, MPIcoefcomp.data())")
open(p, "w", encoding="latin-1", newline=chr(10)).write(t)
print("fixed:", n)
import shutil
shutil.copy2(p, r"D:\sn\winports\pkgs\sirocco\src\libsirocco-2.1.1\lib\sirocco.cpp")
