import paramiko, sys, shlex
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
port=int(sys.argv[1]); user=sys.argv[2]
arg=sys.argv[3] if len(sys.argv)>3 else 'uname -a'
script=open(arg,encoding='utf-8').read() if (arg.endswith('.sh') or arg.endswith('.txt')) else arg
k=paramiko.RSAKey.from_private_key_file(r'D:\Users\liyi\Documents\deepseek-harness\sagemath\qemu\vm\id_sage')
c=paramiko.SSHClient(); c.set_missing_host_key_policy(paramiko.AutoAddPolicy())
c.connect('127.0.0.1',port=port,username=user,pkey=k,timeout=20)
stdin,stdout,stderr=c.exec_command('/bin/sh -c '+shlex.quote(script),timeout=None)
out=stdout.read().decode('utf-8','replace'); err=stderr.read().decode('utf-8','replace')
rc=stdout.channel.recv_exit_status()
print(out[-9000:])
if err.strip(): print('STDERR:',err[-1500:])
print('RC',rc)
c.close()