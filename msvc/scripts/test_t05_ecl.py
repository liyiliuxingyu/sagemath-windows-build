from sage.libs.ecl import EclObject, ecl_eval
print("import OK")
x = EclObject(2) + EclObject(3)
print("EclObject 2+3 =", x)
print("ecl_eval:", ecl_eval("(+ 1 2)"))
print("ECL OK")
