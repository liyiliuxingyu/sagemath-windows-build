
from sage.interfaces.four_ti_2 import four_ti_2
try:
    print("ppi(3):", four_ti_2.ppi(3))
except Exception as e:
    print("ppi failed:", type(e).__name__, str(e)[:200])
