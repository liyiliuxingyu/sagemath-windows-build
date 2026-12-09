import sys
print("step1: import", flush=True)
from sage.libs.homfly import homfly_polynomial_string, homfly_polynomial_dict
print("step2: imported", flush=True)
trefoil = '1 6 0 1  1 -1  2 1  0 -1  1 1  2 -1 0 1 1 1 2 1'
print("step3: calling string", flush=True)
out = homfly_polynomial_string(trefoil)
print("step4: string result:", out, flush=True)
print("step5: calling dict", flush=True)
d = homfly_polynomial_dict(trefoil)
print("step6: dict result:", d, flush=True)
