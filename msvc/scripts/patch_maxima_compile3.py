p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pkgs\maxima\src\maxima-5.49.0\src\maxima.system"
t = open(p, encoding="latin-1").read()
start = t.find("#+ecl\n(defun do-compile-ecl")
end = t.find("#+ecl\n(defun build-maxima-lib")
print("start,end:", start, end)
if start >= 0 and end > start:
    new = """#+ecl
(defun do-compile-ecl (file &rest args)
  ;; [local native-Windows patch] compile to a plain bytecode fasl.
  ;; Strip :system-p and the duplicate :output-file passed by defsystem so
  ;; ECL does not try its native (C compiler) fasl mode.
  (let* ((out (getf args :output-file))
         (fas-output (make-pathname :type "fas" :defaults out))
         (opts (loop for (k v) on args by #'cddr
                     unless (member k '(:system-p :output-file))
                       append (list k v))))
    (format t "~&DCE file=~a fas=~a~%" file fas-output)
    (handler-case
        (let ((res (apply #'compile-file file :output-file fas-output opts)))
          (format t "~&DCE-OK ~a~%" res)
          res)
      (error (e)
        (format t "~&DCE-ERROR ~a~%" e)
        (ext:quit 1)))))
"""
    t = t[:start] + new + t[end:]
    open(p, "w", encoding="latin-1", newline=chr(10)).write(t)
    print("do-compile-ecl rewritten cleanly")
else:
    print("markers not found")
