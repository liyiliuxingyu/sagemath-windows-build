"""Experimental native-Windows build: curated subset of the Sage namespace.

The full upstream sage.all imports every optional component (PARI, GAP,
Maxima, Singular, NTL, LinBox, ...), most of which do not exist for native
Windows.  This replacement exposes the components that do work in the
experimental native-Windows build, so that code importing sage.all (the
symbolic parser, plotting, ...) remains usable for the supported subset.
"""


def _export(module_name, names):
    try:
        module = __import__(module_name, fromlist=list(names))
    except Exception:
        return
    for name in names:
        if hasattr(module, name):
            globals()[name] = getattr(module, name)


_export("sage.rings.integer", ["Integer"])
_export("sage.rings.rational", ["Rational"])
_export("sage.rings.real_mpfr", ["RR", "RealField", "RealNumber"])
_export("sage.rings.complex_mpfr", ["ComplexField", "ComplexNumber"])
_export("sage.rings.integer_ring", ["ZZ"])
_export("sage.rings.rational_field", ["QQ"])
_export("sage.rings.finite_rings.finite_field_constructor", ["GF", "FiniteField"])
_export("sage.symbolic.ring", ["SR", "SymbolicRing"])
_export("sage.symbolic.constants", ["pi", "e", "I", "golden_ratio", "NaN", "infinity", "oo"])
_export("sage.symbolic.expression", ["Expression"])
_export("sage.calculus.var", ["var"])
_export("sage.calculus.predefined", ["x", "y", "z"])
_export("sage.matrix.constructor", ["matrix", "Matrix", "identity_matrix", "zero_matrix"])
_export("sage.modules.free_module", ["VectorSpace"])
_export("sage.rings.polynomial.polynomial_ring_constructor", ["PolynomialRing"])
_export("sage.arith.misc", ["factor", "binomial", "factorial", "gcd", "primes", "prime_range"])
_export("sage.misc.functional", ["sqrt", "exp", "log", "sin", "cos", "tan"])
_export("sage.calculus.functional", ["diff"])
_export("sage.functions.trig", ["sin", "cos", "tan", "arcsin", "arccos", "arctan"])
_export("sage.functions.log", ["exp", "log"])
_export("sage.functions.other", ["sqrt", "floor", "ceil", "abs"])
_export("sage.functions.hyperbolic", ["sinh", "cosh", "tanh"])
_export("sage.misc.functional", ["n"])
_export("sage.combinat.partition", ["Partitions"])
_export("sage.graphs.graph", ["Graph", "DiGraph"])
_export("sage.plot.plot", ["plot"])
_export("sage.misc.prandom", ["random"])

# [local native-Windows patch] more working symbolic functions
_export("sage.functions.other", ["gamma", "factorial", "ceil", "floor", "abs", "sqrt"])
_export("sage.functions.bessel", ["bessel_J", "bessel_Y", "bessel_I", "bessel_K"])
_export("sage.functions.transcendental", ["zeta", "erf", "erfc"])
_export("sage.functions.min_max", ["max_symbolic", "min_symbolic"])
_export("sage.functions.hyperbolic", ["sinh", "cosh", "tanh", "arcsinh", "arccosh", "arctanh"])
_export("sage.functions.trig", ["arcsin", "arccos", "arctan"])

# [local native-Windows patch] more constructors from built components
_export("sage.rings.power_series_ring", ["PowerSeriesRing"])
_export("sage.rings.laurent_series_ring", ["LaurentSeriesRing"])
_export("sage.rings.polynomial.laurent_polynomial_ring", ["LaurentPolynomialRing"])
_export("sage.rings.polynomial.multi_polynomial_ring", ["BooleanPolynomialRing"])
_export("sage.rings.finite_rings.finite_field_base", ["FiniteField"])

# [local native-Windows patch] additional working components
_export("sage.rings.number_field.number_field", ["NumberField", "QuadraticField", "CyclotomicField"])
_export("sage.schemes.elliptic_curves.constructor", ["EllipticCurve"])
_export("sage.rings.finite_rings.integer_mod_ring", ["IntegerModRing", "Zmod"])
_export("sage.rings.ideal", ["Ideal"])
_export("sage.matrix.matrix_space", ["MatrixSpace"])
_export("sage.modules.free_module_element", ["vector"])
_export("sage.rings.integer", ["Integer"])
_export("sage.rings.continued_fraction", ["continued_fraction"])

# Ensure the polynomial package has its submodules imported (needed by the
# matrix constructor on the experimental native-Windows build).
try:
    import sage.rings.polynomial.laurent_polynomial_ring  # noqa: F401
except Exception:
    pass
