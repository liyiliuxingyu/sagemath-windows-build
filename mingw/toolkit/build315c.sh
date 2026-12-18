#!/bin/bash
set -o pipefail
export PATH=/ucrt64/bin:/usr/bin:/bin
export MSYSTEM=UCRT64 MSYSTEM_CHOST=x86_64-w64-mingw32 MSYSTEM_PREFIX=/ucrt64
export CC=gcc CXX=g++
cd /d/Users/liyi/Documents/deepseek-harness/sagemath/mingw/cpython315_src/py315_work
rm -rf build-315 && mkdir -p build-315 && cd build-315
export PKG_CONFIG_PATH=/d/Users/liyi/Documents/deepseek-harness/sagemath/mingw/openssl3_pc:/ucrt64/lib/pkgconfig:/ucrt64/share/pkgconfig
export CPPFLAGS="-I/d/Users/liyi/Documents/deepseek-harness/sagemath/mingw/openssl3/include" LDFLAGS="-L/d/Users/liyi/Documents/deepseek-harness/sagemath/mingw/openssl3/lib"
../configure --prefix=/d/Users/liyi/Documents/deepseek-harness/sagemath/mingw/py315m --enable-shared --with-system-expat --with-system-libmpdec --without-ensurepip --enable-loadable-sqlite-extensions --with-tzpath=/ucrt64/share/zoneinfo --disable-test-modules > /tmp/conf315b.log 2>&1; echo CONF_RC=$?; grep -E "build system|host system|PY_COERCE|coercion|Platform|EXT_SUFFIX|MINGW" /tmp/conf315b.log | head -12; tail -4 /tmp/conf315b.log
cp ../PC/errmap.h Objects/errmap.h; cp ../PC/errmap.h errmap.h; make -j8 > /tmp/make315c.log 2>&1; echo MAKE_RC=$?; tail -12 /tmp/make315c.log
