
import sqlite3
p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\share\cremona\cremona.db"
con = sqlite3.connect(p); cur = con.cursor()
for t in ["t_class", "t_curve"]:
    print("=== ", t)
    print("cols:", [r[1] for r in cur.execute(f"PRAGMA table_info({t})")])
    print("count:", cur.execute(f"select count(*) from {t}").fetchone()[0])
for col in ["N", "conductor"]:
    try: print(t, col, cur.execute(f"select min({col}), max({col}) from t_class").fetchone())
    except Exception as e: print("t_class", col, "ERR", str(e)[:60])
try:
    print("t_class N 1000:", cur.execute("select count(*) from t_class where N=1000").fetchone())
    print("t_class sample:", cur.execute("select * from t_class limit 2").fetchall())
except Exception as e: print("sample ERR", str(e)[:100])
