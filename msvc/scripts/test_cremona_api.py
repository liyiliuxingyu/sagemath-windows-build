
from sage.databases.cremona import CremonaDatabase
db = CremonaDatabase()
for N in [11, 100, 1000, 10000, 100000, 200000]:
    try:
        cs = db.curves(N)
        print(N, "curves:", len(cs) if cs else 0, "| number_of_curves:", db.number_of_curves(N))
    except Exception as e:
        print(N, "ERR", type(e).__name__, str(e)[:80])
