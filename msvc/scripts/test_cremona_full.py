
from sage.features.databases import DatabaseCremona
print("feature:", DatabaseCremona().is_present())
from sage.databases.cremona import CremonaDatabase, LargeCremonaDatabase
db = CremonaDatabase()
print("type:", type(db).__name__)
print("num curves conductor 10000:", db.number_of_curves(10000))
print("num curves conductor 20:", db.number_of_curves(20))
print("allcurves 10000 count:", len(db.allcurves(10000)))
