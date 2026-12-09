
from sage.all import graphs, Graph
def tryit(label, fn):
    try: print(label, "->", str(fn())[:160], flush=True)
    except Exception as ex: print(label, "FAILED:", type(ex).__name__, str(ex)[:160], flush=True)
from sage.graphs import cliquer
tryit("max_clique", lambda: cliquer.max_clique(graphs.PetersenGraph()))
tryit("clique_number", lambda: cliquer.clique_number(graphs.PetersenGraph()))
tryit("all_max_clique", lambda: cliquer.all_max_clique(graphs.PetersenGraph()))
tryit("P.clique_number", lambda: graphs.PetersenGraph().clique_number())
tryit("P.chromatic_number", lambda: graphs.PetersenGraph().chromatic_number())
tryit("P.clique_maximum", lambda: graphs.PetersenGraph().clique_maximum())
tryit("P.vertex_cover", lambda: graphs.PetersenGraph().vertex_cover())
tryit("P.independent_set", lambda: graphs.PetersenGraph().independent_set())
print("DONE")
