p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\rings\finite_rings\integer_mod.pyx"
t = open(p, encoding="utf-8").read()
old = """        try:
            return sage.rings.integer.Integer(self.__pari__().znorder())
        except PariError:
            raise ArithmeticError(f"multiplicative order of {self} not defined since it is not a unit modulo {self._modulus.sageInteger}")"""
new = """        # [local native-Windows port] cypari2's znorder error propagation is
        # broken on Windows (SystemError "returned a result with an exception
        # set" instead of PariError), so check for non-units before calling PARI.
        if not self.is_unit():
            raise ArithmeticError(f"multiplicative order of {self} not defined since it is not a unit modulo {self._modulus.sageInteger}")
        try:
            return sage.rings.integer.Integer(self.__pari__().znorder())
        except PariError:
            raise ArithmeticError(f"multiplicative order of {self} not defined since it is not a unit modulo {self._modulus.sageInteger}")"""
if old in t:
    t = t.replace(old, new)
    open(p, "w", encoding="utf-8", newline="\n").write(t)
    print("integer_mod multiplicative_order pre-check patched")
else:
    print("pattern not found")
