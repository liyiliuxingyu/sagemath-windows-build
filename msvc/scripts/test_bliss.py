
from sage.all import graphs, Graph, DiGraph
def tryit(label, fn):
    try: print(label, "->", str(fn())[:170], flush=True)
    except Exception as ex: print(label, "FAILED:", type(ex).__name__, str(ex)[:170], flush=True)
from sage.graphs import bliss
tryit("bliss module funcs", lambda: [n for n in dir(bliss) if not n.startswith("_")][:12])
tryit("P aut group", lambda: graphs.PetersenGraph().automorphism_group().order())
tryit("P canonical", lambda: graphs.PetersenGraph().canonical_label().edges(labels=False)[:2])
tryit("is_isomorphic", lambda: graphs.PetersenGraph().is_isomorphic(graphs.PetersenGraph()))
tryit("DiGraph aut", lambda: DiGraph([(1,2),(2,3),(3,1)]).automorphism_group().order())
tryit("chromatic", lambda: graphs.PetersenGraph().chromatic_number())
tryit("clique", lambda: graphs.PetersenGraph().clique_number())
print("DONE")
