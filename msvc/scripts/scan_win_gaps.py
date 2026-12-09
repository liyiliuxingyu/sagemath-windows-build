
import json, traceback

result = {"missing_features": [], "present_features": [], "imports": {}}

try:
    import sage.all  # noqa
    from sage.features.all import all_features
    feats = list(all_features())
    for f in feats:
        try:
            r = f.is_present()
            ok = bool(r)
        except Exception as e:
            ok = False
            r = e
        if ok:
            result["present_features"].append(f.name)
        else:
            result["missing_features"].append({"name": f.name, "type": type(f).__name__, "detail": str(r)[:120]})
except Exception as e:
    result["features_error"] = traceback.format_exc()[-800:]

mods = [
 "sage.libs.gap.element","sage.interfaces.gap","sage.libs.gap.libgap",
 "sage.libs.ecl","sage.interfaces.maxima","sage.interfaces.maxima_lib","sage.interfaces.maxima_abstract",
 "sage.libs.eclib.all","sage.libs.eclib.mwrank","sage.libs.eclib.constructor",
 "sage.graphs.cliquer","sage.graphs.bliss","sage.graphs.igraph",
 "sage.libs.linbox","sage.libs.m4ri","sage.libs.m4rie","sage.libs.meataxe",
 "sage.matrix.matrix_modn_dense","sage.matrix.matrix_modn_dense_float","sage.matrix.matrix_modn_dense_double",
 "sage.matrix.matrix_gf2e_dense","sage.matrix.matrix_gfpn_dense",
 "sage.rings.finite_rings.element_givaro","sage.rings.finite_rings.finite_field_givaro",
 "sage.geometry.polyhedron.backend_cdd","sage.geometry.polyhedron.backend_normaliz","sage.geometry.polyhedron.backend_ppl",
 "sage.rings.polynomial.pbori","sage.sat.solvers.cryptominisat","sage.sat.solvers.glucose","sage.sat.solvers.lingeling",
 "sage.libs.gfan","sage.libs.latte.intfc_24d","sage.libs.normaliz",
 "sage.interfaces.magma","sage.interfaces.maple","sage.interfaces.mathematica","sage.interfaces.mupad",
 "sage.interfaces.macaulay2","sage.interfaces.fricas","sage.interfaces.giac",
 "sage.interfaces.jsmol","sage.plot.plot3d.all","sage.plot.plot3d.threejs",
 "sage.databases.cremona","sage.databases.odlyzko","sage.databases.conway",
 "sage.libs.arb.all","sage.libs.acb","sage.libs.pari.all","sage.libs.flint.all","sage.libs.ntl.all",
 "sage.libs.mpmath.all","sage.lfunctions.dokchitser","sage.modular.abvar",
 "sage.rings.number_field","sage.schemes.elliptic_curves.ell_rational_field",
 "sage.libs.singular.function","sage.libs.singular.ring","sage.libs.singular.polynomial",
]
for m in mods:
    try:
        __import__(m)
        result["imports"][m] = "ok"
    except Exception as e:
        result["imports"][m] = type(e).__name__ + ": " + str(e)[:100]

with open(r"D:\sn\singular-port\win_gaps.json", "w", encoding="utf-8") as f:
    json.dump(result, f, ensure_ascii=False, indent=1)
print("present:", len(result["present_features"]), "missing:", len(result["missing_features"]))
for x in result["missing_features"]:
    print("MISSING FEATURE:", x["name"], "|", x["type"], "|", x["detail"])
print("--- imports ---")
for k, v in result["imports"].items():
    if v != "ok":
        print("IMPORT FAIL:", k, "|", v)
    else:
        print("IMPORT OK  :", k)
