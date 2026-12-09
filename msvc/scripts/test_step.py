import sys
print('step0', flush=True)
import sage.all as sage
print('step1 sage ok', flush=True)
import sage.libs.singular.singular as s
print('step2 singular module ok', flush=True)
from sage.libs.singular.function import singular_function
print('step3 function ok', flush=True)
