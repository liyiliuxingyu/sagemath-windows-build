
import sqlite3
p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\share\cremona\cremona.db"
con = sqlite3.connect(p); cur = con.cursor()
print("distinct conductors:", cur.execute("select count(distinct conductor) from t_class").fetchone()[0])
for N in [11, 100, 1000, 12001, 10000, 100000]:
    rows = cur.execute("select count(*) from t_class where conductor=?", (N,)).fetchone()[0]
    sample = cur.execute("select class,conductor from t_class where conductor=? limit 3", (N,)).fetchall()
    print(N, "classes:", rows, "sample:", sample)
print("min/max:", cur.execute("select min(conductor),max(conductor) from t_class").fetchone())
print("conductors <= 999:", cur.execute("select count(*) from t_class where conductor<=999").fetchone()[0])
