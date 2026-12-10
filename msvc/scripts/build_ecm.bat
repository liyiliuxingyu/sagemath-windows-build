@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\build\ecm
del /q ecm.exe compile.log 2>nul
if not exist objlib mkdir objlib
if not exist objecm mkdir objecm
del /q objlib\*.obj objecm\*.obj 2>nul
set INCS=-I. -I "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pthreads\Library\include" -I "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\posixshim" -I "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\build\4ti2\compat" -I "D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\include"
cl /nologo /c /O2 /MD /DNDEBUG /D_CRT_SECURE_NO_WARNINGS /D_CRT_NONSTDC_NO_DEPRECATE /DHAVE_CONFIG_H /FImsvc_compat_ecm.h %INCS% /Foobjlib\ ecm.c ecm2.c pm1.c pp1.c getprime_r.c listz.c lucas.c stage2.c mpmod.c mul_lo.c polyeval.c median.c schoen_strass.c ks-multiply.c rho.c bestd.c auxlib.c random.c factor.c sp.c spv.c spm.c mpzspm.c mpzspv.c ntt_gfp.c ecm_ntt.c pm1fs2.c sets_long.c auxarith.c batch.c parametrizations.c cudawrapper.c addlaws.c torsions.c > compile.log 2>&1
cl /nologo /c /O2 /MD /DNDEBUG /D_CRT_SECURE_NO_WARNINGS /D_CRT_NONSTDC_NO_DEPRECATE /DHAVE_CONFIG_H /FImsvc_compat_ecm.h %INCS% /Foobjlib\ aprtcle\mpz_aprcl.c >> compile.log 2>&1
echo CL_LIB_EXIT=%ERRORLEVEL% >> compile.log
cl /nologo /c /O2 /MD /DNDEBUG /D_CRT_SECURE_NO_WARNINGS /D_CRT_NONSTDC_NO_DEPRECATE /DHAVE_CONFIG_H /DOUTSIDE_LIBECM /FImsvc_compat_ecm.h %INCS% /Foobjecm\ auxi.c candi.c eval.c main.c resume.c memusage.c >> compile.log 2>&1
echo CL_ECM_EXIT=%ERRORLEVEL% >> compile.log
link /nologo /OUT:ecm.exe objlib\*.obj objecm\*.obj /LIBPATH:"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\Library\lib" /LIBPATH:"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\pthreads\Library\lib" gmp.lib pthread.lib advapi32.lib >> compile.log 2>&1
echo LINK_EXIT=%ERRORLEVEL% >> compile.log
