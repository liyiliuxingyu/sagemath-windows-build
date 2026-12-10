
## sage/matrix/args.pyx | fail | failures 1
    Failed example:
        ma = MatrixArgs(array([[1,2],[3,4]])); ma.finalized()
    Expected:
        <MatrixArgs for Full MatrixSpace of 2 by 2 dense matrices
         over Integer Ring; typ=SEQ_SEQ; entries=array([[1, 2], [3, 4]])>
    Got:
        <MatrixArgs for Full MatrixSpace of 2 by 2 dense matrices over Integer Ring; typ=SEQ_SEQ; entries=array([[1, 2],
               [3, 4]], dtype=int32)>

## sage/matrix/constructor.pyx | fail | failures 1
    Failed example:
        Matrix(ZZ, sys.maxsize, sys.maxsize)
    Expected:
        Traceback (most recent call last):
        ...
        RuntimeError...
    Got:
        <BLANKLINE>
        Traceback (most recent call last):
          File "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\doctest\forker.py", line 822, in _run
            self.compile_and_execute(example, compiler, test.globs)
          File "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\doctest\forker.py", line 1247, in compile_and_execute
            exec(compiled, globs)
          File "<doctest sage.matrix.constructor.matrix[123]>", line 1, in <module>

## sage/rings/algebraic_closure_finite_field.py | fail | failures 5
    Failed example:
        assert len(X) == len(set(hash(x) for x in X))
    Exception raised:
        Traceback (most recent call last):
          File "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\doctest\forker.py", line 822, in _run
            self.compile_and_execute(example, compiler, test.globs)
          File "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\doctest\forker.py", line 1247, in compile_and_execute
            exec(compiled, globs)
          File "<doctest sage.rings.algebraic_closure_finite_field.AlgebraicClosureFiniteFieldElement.int[22]>", line 1, in <module>
            assert len(X) == len(set(hash(x) for x in X))
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
        AssertionError
    Failed example:
        z12**3
    Expected:
        z12^3
    Got:
        Generic element of a structure

## sage/rings/complex_arb.pyx | fail | failures 6
    Failed example:
        pol.roots(multiplicities=False)
    Expected:
        Traceback (most recent call last):
        ...
        ValueError: unable to isolate the roots (try using proof=False or
        increasing the precision)
    Got:
        [[0.001000000000 +/- 5.32e-14] + [+/- 2.68e-14]*I,
         [0.00100000000002 +/- 9.02e-15] + [+/- 5.81e-15]*I,
         [18.20524201487994 +/- 1.22e-15] + [+/- 9.82e-37]*I,
         [-14.72907378354557 +/- 4.63e-15] + [10.70100790294238 +/- 2.16e-15]*I,
         [-14.72907378354557 +/- 4.63e-15] + [-10.70100790294238 +/- 2.16e-15]*I,
         [5.625452776105595 +/- 2.29e-16] + [17.31459450084417 +/- 4.09e-15]*I,
    Failed example:
        sorted(pol.roots(multiplicities=False, proof=False), key=str)
    Expected:
        doctest:...
        UserWarning: roots may have been lost...
        [[-14.72907378354557 +/- ...e-15] + [-10.70100790294238 +/- ...e-15]*I,
         [-14.72907378354557 +/- ...e-15] + [10.70100790294238 +/- ...e-15]*I,
         [0.00100000... +/- ...e-...] + [+/- ...e-...]*I,
         [0.001000000... +/- ...e-...] + [+/- ...e-...]*I,
         [18.20524201487994 +/- ...e-15] + [+/- ...e-37]*I,
         [5.625452776105595 +/- ...e-16] + [-17.31459450084417 +/- ...e-15]*I,
         [5.625452776105595 +/- ...e-16] + [17.31459450084417 +/- ...e-15]*I]
    Got:
        [[-14.72907378354557 +/- 4.63e-15] + [-10.70100790294238 +/- 2.16e-15]*I,

## sage/rings/finite_rings/finite_field_constructor.py | fail | failures 1
    Failed example:
        GF(next_prime(2^63)^6)
    Exception raised:
        Traceback (most recent call last):
          File "sage/misc/cachefunc.pyx", line 1989, in sage.misc.cachefunc.CachedMethodCaller.__call__
        KeyError: (('z',), ())
    
        During handling of the above exception, another exception occurred:
    
        Traceback (most recent call last):
          File "sage/misc/cachefunc.pyx", line 1989, in sage.misc.cachefunc.CachedMethodCaller.__call__
        KeyError: ((0,), ())
    
        During handling of the above exception, another exception occurred:

## sage/rings/finite_rings/finite_field_ntl_gf2e.py | fail | failures 1
    Failed example:
        k.modulus()
    Expected:
        x^17 + x^16 + x^15 + x^10 + x^8 + x^6 + x^4 + x^3 + x^2 + x + 1
    Got:
        x^17 + x^15 + x^14 + x^12 + x^9 + x^8 + x^6 + x^5 + x^4 + x^3 + 1

## sage/rings/finite_rings/integer_mod.pyx | fail | failures 2
    Failed example:
        for t in range(200):                                                  # needs sage.libs.pari sage.rings.padics
            n = randint(1,2^63)
            K = Integers(n)
            b = K.random_element()
            e = randint(-2^62, 2^63)
            try:
                a = b.nth_root(e)
                if a^e != b:
                    print(n, b, e, a)
                    raise NotImplementedError
            except ValueError:
                pass
    Exception raised:
    Failed example:
        GF(p)(int(p + 1))                                                     # needs sage.libs.pari sage.rings.finite_rings
    Exception raised:
        Traceback (most recent call last):
          File "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\doctest\forker.py", line 822, in _run
            self.compile_and_execute(example, compiler, test.globs)
          File "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\doctest\forker.py", line 1247, in compile_and_execute
            exec(compiled, globs)
          File "<doctest sage.rings.finite_rings.integer_mod.IntegerMod_gmp.noexcept[1]>", line 1, in <module>
            GF(p)(int(p + Integer(1)))                                                     # needs sage.libs.pari sage.rings.finite_rings
            ^^^^^
          File "sage/structure/factory.pyx", line 372, in sage.structure.factory.UniqueFactory.__call__
          File "sage/structure/factory.pyx", line 415, in sage.structure.factory.UniqueFactory.get_object
          File "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\misc\decorators.py", line 656, in wrapper

## sage/rings/finite_rings/residue_field.pyx | fail | failures 7
    Failed example:
        Rf = F1.residue_field(reduct_id)
    Exception raised:
        Traceback (most recent call last):
          File "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\doctest\forker.py", line 822, in _run
            self.compile_and_execute(example, compiler, test.globs)
          File "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\doctest\forker.py", line 1247, in compile_and_execute
            exec(compiled, globs)
          File "<doctest sage.rings.finite_rings.residue_field[51]>", line 1, in <module>
            Rf = F1.residue_field(reduct_id)
                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^
          File "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\rings\number_field\number_field.py", line 6972, in residue_field
            return ResidueField(prime, names=names, check=False)
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    Failed example:
        type(Rf)
    Expected:
        <class 'sage.rings.finite_rings.residue_field.ResidueFiniteField_prime_modn_with_category'>
    Got:
        <class 'sage.rings.finite_rings.residue_field_pari_ffelt.ResidueFiniteField_pari_ffelt_with_category'>

## sage/rings/infinity.py | fail | failures 1
    Failed example:
        maxima(-oo)                                                           # needs sage.symbolic
    Exception raised:
        Traceback (most recent call last):
          File "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\doctest\forker.py", line 822, in _run
            self.compile_and_execute(example, compiler, test.globs)
          File "D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\doctest\forker.py", line 1247, in compile_and_execute
            exec(compiled, globs)
          File "<doctest sage.rings.infinity.AnInfinity.str[0]>", line 1, in <module>
            maxima(-oo)                                                           # needs sage.symbolic
            ^^^^^^^^^^^
          File "sage/misc/lazy_import.pyx", line 420, in sage.misc.lazy_import.LazyImport.__call__
          File "sage/structure/parent.pyx", line 899, in sage.structure.parent.Parent.__call__
          File "sage/structure/coerce_maps.pyx", line 92, in sage.structure.coerce_maps.DefaultConvertMap_unique._call_
