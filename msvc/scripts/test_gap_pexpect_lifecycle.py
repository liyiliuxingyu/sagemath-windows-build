import sys
from sage.interfaces.gap import Gap
g = Gap()
print("g 1+1 =", g('1+1'), flush=True)
print("running:", g.is_running(), flush=True)
g.quit()
print("after quit running:", g.is_running(), flush=True)
g2 = Gap()
print("restart 2+2 =", g2('2+2'), flush=True)
print("g2 running:", g2.is_running(), flush=True)
g2.quit()
print("DONE", flush=True)
