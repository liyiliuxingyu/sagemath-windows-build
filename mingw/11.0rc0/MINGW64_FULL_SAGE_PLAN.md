# SageMath 11.0.rc0 MinGW-w64 æå»ºè®¡åä¸é¨ç¦è®°å½

> è¯´æï¼æ¬æä»¶å¨æå»ºåæè¡¥å»ºï¼åå§ `docs/MINGW64_FULL_SAGE_PLAN.md` å¨æ¥ææ¶ä¸å­å¨ãä»¥ä¸ä¸ºå®éæ§è¡çåé¶æ®µè®¡åãé¨ç¦ä¸ç»æï¼è¯¦ç»æ¥å¿è§ `mingw/ROUND258_STATUS.md` ä¸ `mingw/dist/GATE_REPORT_R284.md`ã

## ç®æ ä¸çº¦æ

- åºäº GitHub ææ°ç SageMath 11.0.rc0 æºç ï¼å¨ Windows x64 ä¸ä»¥ MinGW-w64/UCRT64 æå»ºï¼
- ä¸æç» Cygwin/MSYS2 ç»ä»¶ï¼PE å¯¼å¥è¡¨å®¡è®¡ï¼ï¼
- äº¤ä»ï¼åä¸ª EXE å®è£å¨ãä¾¿æº 7zãCPython 3.12/3.13/3.14/3.15 ç whlï¼
- æé¶æ®µé¨ç¦æ¨è¿å¹¶æ±æ¥ã

## é¶æ®µä¸é¨ç¦

| é¶æ®µ | åå®¹ | é¨ç¦/ç»æ |
|---|---|---|
| P0 å·¥å·é¾ | MSYS2 UCRT64 gcc 16.2ãPython 3.14ãmeson/ninjaï¼å¤çæ¬ CPython 3.12/3.13/3.15 | â |
| P1 åºç¡åº | GMP/MPFR/MPC/PARI/FLINT/NTL/Singular/ECL/Maxima ç­ MinGW æå»ºï¼ECL/Maxima ä¿®å¤ | â Maxima è¿ç¨åå¯ç¨ |
| P2 sagelib | 561 ä¸ªæ©å±ç¼è¯ï¼PARI 64-bitãNTL/squarefreeãRIF/AA ä¿®å¤ | â 561/561 |
| P3 å¤çæ¬ | build_ext_ver.py éç¼ cp312/313/315ï¼cypari2 ç­ä¾èµ | â åä¸ª Python çæ¬ |
| P4 è¿è¡æ¶ | ç²¾ç® ECL/Maximaï¼bootstrapï¼libffi é¢å è½½ï¼çº¯åæ§å®¡è®¡ | â æ  Cygwin/MSYS2 å¯¼å¥ |
| P5 GAP | GAP 4.16.1 éæ | â  éç¨åç MSVC GAP ç§»æ¤ï¼MinGW åç GAP åæ ¸ä»å¤±è´¥ï¼ï¼Sage GAP åè½å¨é¨éªè¯éè¿ |
| P6 äº¤ä»ç© | ä¾¿æº 7zãå EXE å®è£å¨ãmega wheelãcp314 wheel | â å¨é¨éå»ºå¹¶å®æµ |

## äº¤ä»ç»æ

- ä¾¿æº 7zï¼`mingw/dist/SageMath-11.0.rc0-win64-portable.7z`ï¼836.7 MiBï¼å« GAPï¼ï¼
- å EXE å®è£å¨ï¼`mingw/dist/SageMath-11.0.rc0-win64-setup.exe`ï¼837.4 MiBï¼EXIT=0/INSTALLED_OKï¼ï¼
- mega wheelï¼cp312 889.3 MiBãcp313 834.9 MiBãcp315 889.4 MiBï¼åå« GAPï¼å¨æ° CPython ç¬ç«éªè¯ï¼ï¼
- cp314 wheelï¼74.5 MiBï¼éåä¾¿æºç/å®è£å¨åç¼ï¼GAP å¯ç¨ï¼ï¼
- æ ¡éªåï¼`mingw/dist/SHA256SUMS.txt`ã

## ä¸ä¸¥æ ¼âçº¯ MinGW-w64âçåå·®

- GAP è¿è¡æ¶ä¸º GAP å®æ¹åç Windows MSVC ç§»æ¤ï¼`libgap.dll`/`gap-msvc.exe`ï¼ï¼ä¸å¼å¥ Cygwin/MSYS2ï¼å¶ä½å¨é¨ç»ä»¶ä¸º MinGW-w64/UCRT64 æå»ºï¼
- MinGW åç GAP åæ ¸å®éªï¼GASMANï¼å flags å¨ `type.g:344` å¤±è´¥ï¼æå° flags å¯è¿ `type.g`ï¼ä½å¨ `vecmat.gd` å¤å¨å±åéä¸¢å¤±ï¼ãBoehm GCï¼`GC_set_handle_fork` å¨ MinGW æèµ·ï¼ä¿®è¡¥åä»å¨å±åéä¸¢å¤±ï¼åæªæåï¼
- å¦å¿é¡»âææäºè¿å¶åç± MinGW ç¼è¯âï¼GAP æ¯å¯ä¸æªæ»¡è¶³é¡¹ã

## å·²ç¥éå¶

- GAP åç²¾ç®ä¸º 13 ä¸ªçº¯ GAP åï¼anupq/cohomolo/guava ç Cygwin å¤é¨ exe å·²ç§»é¤ï¼
- å¯éå gfan/pplpy/fpylll ç­æªçº³å¥ï¼
- é¨å PowerShell èªå¨åå®¿ä¸»ç´æ¥å¯å¨ python æ¶ GAP å¯è½ fastfailï¼å»ºè®® cmd/`sage.bat`ã

