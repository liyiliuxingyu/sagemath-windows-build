import os
import urllib.request

os.makedirs(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\lcalc", exist_ok=True)
os.makedirs(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\ecm", exist_ok=True)
targets = [
    ("https://gitlab.com/-/project/12934202/uploads/679cb360a06a713233876cd6fa0ba2fa/lcalc-2.1.0.tar.xz",
     r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\lcalc\lcalc-2.1.0.tar.xz"),
    ("https://gitlab.inria.fr/-/project/24244/uploads/0cfe6c56d11fc01c98a193fabdbd015c/ecm-7.0.7.tar.gz",
     r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\ecm\ecm-7.0.7.tar.gz"),
]
for url, out in targets:
    if os.path.exists(out) and os.path.getsize(out) > 1000:
        print("exists:", out, os.path.getsize(out))
        continue
    print("download", url)
    urllib.request.urlretrieve(url, out)
    print("saved", out, os.path.getsize(out))
