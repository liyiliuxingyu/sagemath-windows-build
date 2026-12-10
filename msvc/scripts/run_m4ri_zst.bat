@echo off
call "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\singular-port\env_sage_dev.bat" >nul
cd /d D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\m4ri-old
python -m pip install -i https://mirrors.aliyun.com/pypi/simple/ zstandard > pip_zstd.log 2>&1
echo PIP=%ERRORLEVEL% >> pip_zstd.log
python -c "import zstandard, tarfile, io, os; d=zstandard.ZstdDecompressor(); raw=open(r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\m4ri-old\ext\pkg-m4ri-20200125-h4afdad8_1.tar.zst','rb').read(); data=d.decompress(raw); tf=tarfile.open(fileobj=io.BytesIO(data)); tf.extractall(r'D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\m4ri-old\pkg'); print('extracted', len(tf.getnames()))" > zst_extract.log 2>&1
echo EX=%ERRORLEVEL% >> zst_extract.log
