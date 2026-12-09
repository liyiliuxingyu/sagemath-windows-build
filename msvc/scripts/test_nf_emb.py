
from sage.all import QQ, RR, NumberField
x = QQ['x'].gen()
def tryit(label, fn):
    try:
        print(label, "->", str(fn())[:160], flush=True)
    except Exception as ex:
        print(label, "FAILED:", type(ex).__name__, str(ex)[:140], flush=True)
tryit("emb RR(1.2) build", lambda: NumberField(x**3 - 2, 'b', embedding=RR(1.2)))
tryit("emb RR(1.2) print", lambda: print(NumberField(x**3 - 2, 'b', embedding=RR(1.2))))
K = NumberField(x**3 - 2, 'b', embedding=RR(1.2))
tryit("gen->RR", lambda: RR(K.gen()))
tryit("gen^3", lambda: RR(K.gen()**3))
tryit("emb -1.2 complex", lambda: NumberField(x**3 - 2, 'c', embedding=RR(-1.2)))
print("DONE")
