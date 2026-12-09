"""Experimental native-Windows build: Sage namespace assembled with guarded imports.

Upstream sage.all imports every sage.<package>.all module.  On this
native-Windows port a number of optional components (GAP, Maxima/ECL, PPL,
linbox, ...) are not available, so the imports are performed one package at a
time and failures are ignored, keeping everything that does work.  Individual
names from the previous curated subset are exported as a fallback.
"""

import warnings

warnings.filterwarnings('ignore', category=DeprecationWarning)
warnings.filterwarnings('ignore', category=ImportWarning)
warnings.filterwarnings('ignore', category=ResourceWarning)

# core setup (same as upstream sage.all)
from cysignals.signals import (AlarmInterrupt, SignalError,
                               sig_on_reset as sig_on_count)

from time import sleep
from copy import copy, deepcopy
from functools import reduce  # in order to keep reduce in python3

true = True
false = False

try:
    from sage.env import (SAGE_ROOT, SAGE_SRC, SAGE_DOC_SRC, SAGE_LOCAL,
                          DOT_SAGE, SAGE_ENV)
except Exception:
    pass

try:
    from sage.arith.power import generic_power as power
except Exception:
    power = pow

import sage.misc.lazy_import  # noqa: F401

try:
    from sage.misc.sh import sh
except Exception:
    sh = None


# --- install stubs for optional modules that are absent from this build ---
import sys as _sys
import types as _types


def _install_missing_stub(name):
    """Create an empty stand-in module so that imports do not fail."""
    if name in _sys.modules:
        return
    module = _types.ModuleType(name)
    module.__all__ = []

    def _unavailable(*args, **kwargs):
        raise NotImplementedError(
            "%s is not available in this native-Windows build" % name)

    def _getattr(attr):
        if attr.startswith('__'):
            raise AttributeError(attr)
        return _unavailable

    module.__getattr__ = _getattr
    _sys.modules[name] = module


for _stub in [
    "sage.libs.ecl",
    "sage.interfaces.process",
    "sage.combinat.enumeration_mod_permgroup",
    "sage.libs.gap.element",
]:
    _install_missing_stub(_stub)

_failed_modules = []



def _export(module_name, names):
    """Export the given names from a module, ignoring failures."""
    try:
        module = __import__(module_name, fromlist=list(names))
    except Exception:
        return
    for name in names:
        if name not in globals() and hasattr(module, name):
            globals()[name] = getattr(module, name)


def _star_import(module_name):
    """Equivalent of star-importing a module, ignoring import failures."""
    try:
        module = __import__(module_name, fromlist=['*'])
    except Exception as exc:
        _failed_modules.append((module_name, type(exc).__name__, str(exc)[:200]))
        return
    names = getattr(module, '__all__', None)
    if names is None:
        names = [n for n in vars(module) if not n.startswith('_')]
    for name in names:
        if name.startswith('_'):
            continue
        try:
            globals()[name] = getattr(module, name)
        except Exception:
            pass


_for_import = [
    "sage.structure.all",
    "sage.cpython.all",
    "sage.misc.all",
    "sage.doctest.all",
    "sage.repl.all",
    "sage.typeset.all",
    "sage.libs.all",
    "sage.data_structures.all",
    "sage.rings.all",
    "sage.arith.all",
    "sage.matrix.all",
    "sage.symbolic.all",
    "sage.modules.all",
    "sage.monoids.all",
    "sage.algebras.all",
    "sage.modular.all",
    "sage.sat.all",
    "sage.schemes.all",
    "sage.graphs.all",
    "sage.groups.all",
    "sage.databases.all",
    "sage.categories.all",
    "sage.sets.all",
    "sage.probability.all",
    "sage.interfaces.all",
    "sage.functions.all",
    "sage.calculus.all",
    "sage.crypto.all",
    "sage.plot.all",
    "sage.plot.plot3d.all",
    "sage.coding.all",
    "sage.combinat.all",
    "sage.lfunctions.all",
    "sage.geometry.all",
    "sage.geometry.triangulation.all",
    "sage.geometry.riemannian_manifolds.all",
    "sage.dynamics.all",
    "sage.homology.all",
    "sage.topology.all",
    "sage.quadratic_forms.all",
    "sage.games.all",
    "sage.logic.all",
    "sage.numerical.all",
    "sage.stats.all",
    "sage.parallel.all",
    "sage.sandpiles.all",
    "sage.tensor.all",
    "sage.matroids.all",
    "sage.game_theory.all",
    "sage.knots.all",
    "sage.manifolds.all",
]

for _m in _for_import:
    _star_import(_m)

# additional names from upstream all.py
try:
    import sage.stats.all as stats  # noqa: F401
except Exception:
    pass
try:
    from sage.ext.fast_callable import fast_callable
except Exception:
    pass
try:
    from sage.ext.fast_eval import fast_float
except Exception:
    pass

# fallback: export names of the previous curated native-Windows subset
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
_export("sage.misc.functional", ["sqrt", "exp", "log", "sin", "cos", "tan", "n"])
_export("sage.calculus.functional", ["diff"])
_export("sage.functions.trig", ["sin", "cos", "tan", "arcsin", "arccos", "arctan"])
_export("sage.functions.log", ["exp", "log"])
_export("sage.functions.other", ["sqrt", "floor", "ceil", "abs", "gamma", "factorial"])
_export("sage.functions.hyperbolic", ["sinh", "cosh", "tanh", "arcsinh", "arccosh", "arctanh"])
_export("sage.functions.bessel", ["bessel_J", "bessel_Y", "bessel_I", "bessel_K"])
_export("sage.functions.transcendental", ["zeta", "erf", "erfc"])
_export("sage.functions.min_max", ["max_symbolic", "min_symbolic"])
_export("sage.combinat.partition", ["Partitions"])
_export("sage.graphs.graph", ["Graph", "DiGraph"])
_export("sage.plot.plot", ["plot"])
_export("sage.misc.prandom", ["random"])
_export("sage.rings.power_series_ring", ["PowerSeriesRing"])
_export("sage.rings.laurent_series_ring", ["LaurentSeriesRing"])
_export("sage.rings.polynomial.laurent_polynomial_ring", ["LaurentPolynomialRing"])
_export("sage.rings.polynomial.multi_polynomial_ring", ["BooleanPolynomialRing"])
_export("sage.rings.finite_rings.finite_field_base", ["FiniteField"])
_export("sage.rings.number_field.number_field", ["NumberField", "QuadraticField", "CyclotomicField"])
_export("sage.schemes.elliptic_curves.constructor", ["EllipticCurve"])
_export("sage.rings.finite_rings.integer_mod_ring", ["IntegerModRing", "Zmod"])
_export("sage.rings.ideal", ["Ideal"])
_export("sage.matrix.matrix_space", ["MatrixSpace"])
_export("sage.modules.free_module_element", ["vector"])
_export("sage.rings.continued_fraction", ["continued_fraction"])

# make sure the polynomial submodules are imported (needed by matrix constructor)
try:
    import sage.rings.polynomial.laurent_polynomial_ring  # noqa: F401
except Exception:
    pass
