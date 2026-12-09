import sys, faulthandler
faulthandler.enable()
print("importing sage.all", flush=True)
import sage.all
print("sage.all OK", flush=True)
