import os
os.makedirs(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\ds_test", exist_ok=True)
open(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\ds_test\a.lisp", "w", encoding="ascii").write('(defpackage :atest (:use :cl))\n(in-package :atest)\n(defun f (x) (* x 2))\n')
open(r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\ds_test\a.system", "w", encoding="ascii").write('(mk:defsystem "atest" :source-extension "lisp" :binary-pathname "bin" :components ((:file "a")))\n')
