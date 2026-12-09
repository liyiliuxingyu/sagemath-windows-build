from sage.libs.ecl import EclObject, ecl_eval
print("import OK")
r = ecl_eval("(+ 1 2)")
print("ecl_eval (+ 1 2):", r, type(r))
print("EclObject(10**40):", EclObject(10**40))
print("EclObject('hello'):", EclObject("hello"))
print("ECL OK")
