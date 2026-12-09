import os

src = r"D:\sn\winports\pkgs\maxima\src\maxima-5.49.0"
s = os.path.join(src, "src")
prefix = "D:/sn/winports/maxima-install"

# 1) autoconf-variables.lisp with our substitutions
content = """; -*- Lisp -*-
(in-package :maxima)

(defparameter *autoconf-prefix* "%(prefix)s")
(defparameter *autoconf-exec_prefix* "%(prefix)s")
(defparameter *autoconf-package* "maxima")
(defparameter *autoconf-version* "5.49.0")
(defparameter *autoconf-libdir* "%(prefix)s/lib")
(defparameter *autoconf-libexecdir* "%(prefix)s/libexec")
(defparameter *autoconf-datadir* "%(prefix)s/share")
(defparameter *autoconf-infodir* "%(prefix)s/share/info")
(defparameter *autoconf-host* "x86_64-pc-windows-msvc")
(defparameter *autoconf-win32* "true")
(defparameter *autoconf-windows* "true")
(defparameter *autoconf-ld-flags* "")

(defparameter *autoconf-lisp-only-build* nil)

(defparameter *maxima-source-root* "%(srcdir)s")
(defparameter *maxima-default-layout-autotools* "true")
""" % {"prefix": prefix, "srcdir": src.replace("\\", "/")}
open(os.path.join(s, "autoconf-variables.lisp"), "w", encoding="ascii", newline=chr(10)).write(content)
print("autoconf-variables.lisp written")

# 2) bypass the #+msvc branch in maxima.system (use the generic ECL build path)
p = os.path.join(s, "maxima.system")
t = open(p, encoding="latin-1").read()
if "#+msvc" in t and "#+msvc-disabled" not in t:
    t = t.replace("#+msvc", "#+msvc-disabled")
    open(p, "w", encoding="latin-1", newline=chr(10)).write(t)
    print("maxima.system msvc branch disabled")
os.makedirs(os.path.join(s, "binary-ecl"), exist_ok=True)
print("binary-ecl dir ready")
