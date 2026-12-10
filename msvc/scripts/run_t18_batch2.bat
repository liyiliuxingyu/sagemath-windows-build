@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat"
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10
sage -t --serial src/sage/rings/rational.pyx src/sage/rings/integer_ring.pyx src/sage/rings/rational_field.py src/sage/rings/finite_rings/integer_mod.pyx src/sage/rings/finite_rings/integer_mod_ring.py src/sage/matrix/matrix_space.py src/sage/matrix/matrix0.pyx src/sage/structure/element.pyx src/sage/structure/parent.pyx > D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t18_batch2.log 2>&1
echo T18B2_EXIT=%ERRORLEVEL% >> D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\t18_batch2.log
