p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\maxima\src\maxima-5.49.0\src\maxima.system"
t = open(p, encoding="latin-1").read()
if "DEBUG-DO-COMPILE" not in t:
    t = t.replace("(defun do-compile-ecl (file &rest args)", "(defun do-compile-ecl (file &rest args)" + chr(10) + "  (format t "~&DEBUG-DO-COMPILE file=~a args=~a~%" file args)", 1)
    t = t.replace("(let* ((output (getf args :output-file))", "(let* ((output (getf args :output-file))", 1)
    open(p, "w", encoding="latin-1", newline=chr(10)).write(t)
    print("debug print added")
else:
    print("already")
