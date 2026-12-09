
import time
t0=time.time()
try:
    import sage.all  # ensure base works
except Exception as e:
    print("sage.all import fail:", e)
try:
    from sage.rings.qqbar import _init_qqbar
    print("qqbar import ok")
    _init_qqbar()
    print("qqbar init ok, %.1fs" % (time.time()-t0))
except Exception as e:
    print("qqbar FAILED:", type(e).__name__, str(e)[:150])
try:
    from sage.rings.imaginary_unit import I
    print("I ok:", I)
except Exception as e:
    print("I fail:", e)
try:
    from sage.misc.persist import register_unpickle_override
    print("unpickle override ok")
except Exception as e:
    print("unpickle fail:", e)
