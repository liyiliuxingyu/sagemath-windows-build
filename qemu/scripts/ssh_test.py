import paramiko,sys
k=paramiko.RSAKey.from_private_key_file(r'D:\Users\liyi\Documents\deepseek-harness\sagemath\qemu\vm\id_sage')
c=paramiko.SSHClient(); c.set_missing_host_key_policy(paramiko.AutoAddPolicy())
c.connect('127.0.0.1',port=2222,username='ubuntu',pkey=k,timeout=15)
i,o,e=c.exec_command('uname -a; nproc; free -m; df -h / | tail -1'); print(o.read().decode()); print(e.read().decode())
c.close()