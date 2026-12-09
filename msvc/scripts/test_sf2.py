import sage.all
print('sage ok', flush=True)
from sage.libs.singular.function import singular_function
print('import ok', flush=True)
f = singular_function('std')
print('std factory ok', f, flush=True)
