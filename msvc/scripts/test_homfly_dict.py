from sage.libs.homfly import homfly_polynomial_dict
trefoil = '1 6 0 1  1 -1  2 1  0 -1  1 1  2 -1 0 1 1 1 2 1'
print("dict:", homfly_polynomial_dict(trefoil), flush=True)
print("DICT OK", flush=True)
