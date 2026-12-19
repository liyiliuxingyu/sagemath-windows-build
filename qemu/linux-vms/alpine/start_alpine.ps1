$q="D:\Users\liyi\Documents\deepseek-harness\sagemath\qemu\dist\SageMath-11.0rc0-QEMU\win64-qemu\qemu-system-x86_64.exe"
$wd="D:\Users\liyi\Documents\deepseek-harness\sagemath\qemu\linux-vms\alpine"
$args=@("-cpu","max","-accel","tcg,thread=multi","-smp","4","-m","2048","-drive","file=$wd\alpine.qcow2,if=virtio,format=qcow2","-netdev","user,id=n0,hostfwd=tcp:127.0.0.1:2224-:22","-device","virtio-net-pci,netdev=n0","-display","none","-serial","file:$wd\serial.log","-monitor","none","-smbios","type=1,serial=ds=nocloud-net;s=http://10.0.2.2:8009/","-name","alpine-sage")
$p=Start-Process -FilePath $q -ArgumentList $args -PassThru -WindowStyle Hidden
$p.Id | Out-File "$wd\qemu.pid" -Encoding ascii
Write-Output ("QEMU PID " + $p.Id)