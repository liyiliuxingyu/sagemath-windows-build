p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\rings\polynomial\multi_polynomial_libsingular.pyx"
t = open(p, encoding="utf-8").read()
old_head = """        cdef ideal *I = NULL
        cdef MPolynomialRing_libsingular parent = self._parent
        cdef int i
"""
new_head = """        cdef ideal *I = NULL
        cdef MPolynomialRing_libsingular parent = self._parent
        cdef int i
        cdef int _nfac_tries = 0
"""
if old_head not in t:
    print("head pattern not found")
else:
    t = t.replace(old_head, new_head, 1)
    old_body = """        start_catch_error()
        try:
            try:
                sig_on()
                I = singclap_factorize(p_Copy(self._poly, _ring), &iv, 0, _ring)
                sig_off()
            finally:
                if check_error():
                    if len(self.variables()) == 1:
                        return Factorization([(self._parent(p), e) for p, e in self.univariate_polynomial().factor()])
                    raise NotImplementedError("Factorization of multivariate polynomials over prime fields with characteristic > 2^29 is not implemented.")

            ivv = iv.ivGetVec()
"""
new_body = """        start_catch_error()
        try:
            # [native-Windows port] factory multivariate factorization over a
            # characteristic-0 field can nondeterministically return the input
            # polynomial unchanged (seen for QQ in this port).  Retry a bounded
            # number of times when the result has no non-trivial factor.
            while True:
                try:
                    sig_on()
                    I = singclap_factorize(p_Copy(self._poly, _ring), &iv, 0, _ring)
                    sig_off()
                finally:
                    if check_error():
                        if len(self.variables()) == 1:
                            return Factorization([(self._parent(p), e) for p, e in self.univariate_polynomial().factor()])
                        raise NotImplementedError("Factorization of multivariate polynomials over prime fields with characteristic > 2^29 is not implemented.")
                if (I.ncols > 2 or parent.ngens() == 1
                        or parent._base.characteristic() != 0
                        or _nfac_tries >= 24):
                    break
                _nfac_tries += 1
                if iv != NULL:
                    del iv
                    iv = NULL
                id_Delete(&I, _ring)
                I = NULL

            ivv = iv.ivGetVec()
"""
    if old_body not in t:
        print("body pattern not found")
    else:
        t = t.replace(old_body, new_body, 1)
        open(p, "w", encoding="utf-8", newline="\n").write(t)
        print("factor retry patch applied")
