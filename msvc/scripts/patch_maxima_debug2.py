p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\maxima\src\maxima-5.49.0\src\maxima.system"
t = open(p, encoding="latin-1").read()
old = """#+ecl
(defun do-compile-ecl (file &rest args)
  ;; [local native-Windows patch] compile to a plain fasl; :system-p would
  ;; invoke ECL's C compiler driver (which is not usable in this
  ;; MSYS2-free/native context).
  (let* ((output (getf args :output-file))
         (fas-output (compile-file-pathname output))
         (plain-args (loop for (k v) on args by #'cddr
                           unless (eq k :system-p) append (list k v))))
    (apply #'compile-file file :output-file fas-output plain-args)))
"""
new = """#+ecl
(defun do-compile-ecl (file &rest args)
  ;; [local native-Windows patch] compile to a plain fasl; :system-p would
  ;; invoke ECL's C compiler driver (which is not usable in this
  ;; MSYS2-free/native context).
  (format t "~&DCE-START file=~a output=~a~%" file (getf args :output-file))
  (let* ((output (getf args :output-file))
         (fas-output (compile-file-pathname output))
         (plain-args (loop for (k v) on args by #'cddr
                           unless (eq k :system-p) append (list k v))))
    (handler-case
        (let ((res (apply #'compile-file file :output-file fas-output plain-args)))
          (format t "~&DCE-OK result=~a~%" res)
          res)
      (error (e)
        (format t "~&DCE-ERROR ~a~%" e)
        (ext:quit 1)))))
"""
if "DCE-START" not in t:
    assert old in t, "do-compile block not found"
    t = t.replace(old, new, 1)
    open(p, "w", encoding="latin-1", newline=chr(10)).write(t)
    print("debug instrumentation added")
else:
    print("already")
