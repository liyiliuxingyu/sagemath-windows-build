
from sage.databases.cremona import CremonaDatabase
db = CremonaDatabase()
print("type:", type(db).__name__)
print("allcurves(12001):", sorted(db.allcurves(12001).keys()))
print("degphi(12001):", db.degphi(12001))
print("allgens(1001):", db.allgens(1001))
print("allbsd(19)['a3']:", db.allbsd(19).get('a3'))
