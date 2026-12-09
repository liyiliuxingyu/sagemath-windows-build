
import sqlite3
p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\share\cremona\cremona.db"
con = sqlite3.connect(p)
cur = con.cursor()
print("tables:", cur.execute("select name from sqlite_master where type='table'").fetchall()[:10])
for t in ["curves", "allcurves", "bsd", "degphi", "Cremona"]:
    try:
        print(t, "count:", cur.execute(f"select count(*) from {t}").fetchone()[0])
    except Exception as e:
        print(t, "ERR", str(e)[:80])
try:
    print("max conductor:", cur.execute("select max(conductor) from curves").fetchone())
    print("min/max N:", cur.execute("select min(N), max(N) from curves").fetchone())
except Exception as e: print("max ERR", e)
try:
    print("1000 rows:", cur.execute("select count(*) from curves where conductor=1000").fetchone())
except Exception as e: print(e)
