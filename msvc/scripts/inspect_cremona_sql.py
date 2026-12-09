
import sqlite3
p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\native\miniforge3\envs\sage-dev\share\cremona\cremona.db"
con = sqlite3.connect(p); cur = con.cursor()
for N in [11, 100, 1000, 1234, 10000, 100000, 200000, 499998]:
    c1 = cur.execute("select count(*) from t_class where conductor=?", (N,)).fetchone()[0]
    c2 = cur.execute("select count(*) from t_curve where conductor=?", (N,)).fetchone()[0]
    print(N, "classes:", c1, "curves:", c2)
# distribution sample
print("distinct conductors count:", cur.execute("select count(distinct conductor) from t_class").fetchone()[0])
