import pycdlib
iso=pycdlib.PyCdlib()
iso.new(interchange_level=3, joliet=3, vol_ident='CIDATA')
iso.add_file(r'D:\Users\liyi\Documents\deepseek-harness\sagemath\mingw\qemu_work\user-data', iso_path='/USERDATA.;1', joliet_path='/user-data')
iso.add_file(r'D:\Users\liyi\Documents\deepseek-harness\sagemath\mingw\qemu_work\meta-data', iso_path='/METADATA.;1', joliet_path='/meta-data')
iso.write(r'D:\Users\liyi\Documents\deepseek-harness\sagemath\mingw\qemu_work\cidata.iso')
iso.close()
print('ISO OK')