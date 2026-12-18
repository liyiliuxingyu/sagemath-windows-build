$q="D:\Users\liyi\Documents\deepseek-harness\sagemath\qemu\dist\SageMath-10.10-QEMU\win64-qemu\qemu-system-x86_64.exe"
$wd="D:\Users\liyi\Documents\deepseek-harness\sagemath\qemu\vm"
$args=@("-cpu","max","-accel","tcg,thread=multi","-smp","4","-m","2048","-drive","file=$wd\sage.qcow2,if=virtio,format=qcow2","-drive","file=$wd\cidata.iso,media=cdrom,readonly=on","-netdev","user,id=n0,hostfwd=tcp:127.0.0.1:2222-:22","-device","virtio-net-pci,netdev=n0","-display","none","-serial","file:$wd\serial.log","-monitor","none","-L","D:\Users\liyi\Documents\deepseek-harness\sagemath\qemu\dist\SageMath-10.10-QEMU\win64-qemu\share","-name","sage-qemu")
$p=Start-Process -FilePath $q -ArgumentList $args -PassThru -WindowStyle Hidden
$p.Id | Out-File "$wd\qemu.pid" -Encoding ascii
Write-Output ("QEMU PID " + $p.Id)
