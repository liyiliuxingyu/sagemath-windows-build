
import importlib
for m in ['sage.misc.sage_ostools', 'sage.misc.cython',
          'sage.matrix.matrix_modn_dense_float',
          'sage.matrix.matrix_modn_dense_double',
          'sage.matrix.matrix_rational_sparse',
          'sage.matrix.matrix_cyclo_dense',
          'sage.rings.padics.padic_relaxed_element',
          'sage.rings.polynomial.polynomial_zz_pex',
          'sage.geometry.palp_normal_form',
          'sage.groups.perm_gps.permgroup_element',
          'sage.libs.linbox',
          'sage.libs.gap.element',
          'sage.interfaces.sagespawn']:
    try:
        mod = importlib.import_module(m)
        print("OK  ", m, "->", getattr(mod, '__file__', '?'))
    except Exception as e:
        print("FAIL", "%-42s %s: %s" % (m, type(e).__name__, str(e)[:120]))
