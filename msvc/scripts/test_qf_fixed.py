
from sage.all import QQ, QQbar, AA, RR, NumberField, QuadraticField, CyclotomicField
x = QQ['x'].gen()
def tryit(label, fn):
    try:
        print(label, "->", str(fn())[:140], flush=True)
    except Exception as ex:
        print(label, "FAILED:", type(ex).__name__, str(ex)[:140], flush=True)

tryit("QuadraticField(5)", lambda: QuadraticField(5))
tryit("QuadraticField(5).gen RR", lambda: RR(QuadraticField(5).gen()))
tryit("QuadraticField(-1)", lambda: QuadraticField(-1))
tryit("QuadraticField(2).gen", lambda: QuadraticField(2).gen())
tryit("NumberField x^3-2 emb 1.2", lambda: NumberField(x**3 - 2, 'b', embedding=1.2))
tryit("NumberField x^3-2 emb None", lambda: NumberField(x**3 - 2, 'b'))
tryit("NumberField emb 1.2 gen RR", lambda: RR(NumberField(x**3 - 2, 'b', embedding=1.2).gen()))
tryit("roots AA", lambda: (x**2 - 5).roots(AA))
tryit("roots QQbar", lambda: (x**2 - 5).roots(QQbar))
tryit("roots AA mult=false", lambda: (x**2 - 5).roots(AA, multiplicities=False))
tryit("complex_roots algreal", lambda: __import__('sage.rings.polynomial.complex_roots', fromlist=['complex_roots']).complex_roots(x**2 - 5, retval='algebraic_real'))
tryit("LazyAlgebraic print", lambda: __import__('sage.rings.real_lazy', fromlist=['LazyAlgebraic','RLF']).LazyAlgebraic(__import__('sage.rings.real_lazy', fromlist=['RLF']).RLF, x**2 - 2, 1.5))
tryit("QuadraticField(5) is cached", lambda: QuadraticField(5) is QuadraticField(5))
tryit("CyclotomicField(5)", lambda: CyclotomicField(5))
print("DONE")
