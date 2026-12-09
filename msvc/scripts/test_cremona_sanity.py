
from sage.databases.cremona import CremonaDatabase
db = CremonaDatabase()
print("type:", type(db).__name__)
for n in [11, 14, 15, 17, 19, 37, 100, 101, 1000, 10000, 100000, 200000]:
    try:
        print(n, db.number_of_curves(n))
    except Exception as e:
        print(n, "ERR", e)
print("allcurves 100:", len(db.allcurves(100)))
