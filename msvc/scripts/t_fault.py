import faulthandler
faulthandler.enable()
print('start', flush=True)
import sage.all
print('sage ok', flush=True)
import sage.libs.singular.singular
print('singular ok', flush=True)
