
from sage.features.databases import DatabaseJones, DatabaseKnotInfo, DatabaseMatroids
print("jones feature:", DatabaseJones().is_present())
print("knotinfo feature:", DatabaseKnotInfo().is_present())
print("matroids feature:", DatabaseMatroids().is_present())
# jones functional
try:
    from sage.databases.jones import JonesDatabase
    db = JonesDatabase()
    print("jones db:", db.number_of_fields(2) if hasattr(db, "number_of_fields") else "loaded")
except Exception as e:
    print("jones func ERR:", type(e).__name__, str(e)[:100])
# knotinfo functional
try:
    from sage.knots.knotinfo import KnotInfo
    K = KnotInfo('3_1')
    print("knotinfo 3_1:", K)
except Exception as e:
    print("knotinfo func ERR:", type(e).__name__, str(e)[:120])
# matroid functional
try:
    import matroid_database
    print("matroid import:", matroid_database.__name__)
except Exception as e:
    print("matroid func ERR:", e)
print("DONE")
