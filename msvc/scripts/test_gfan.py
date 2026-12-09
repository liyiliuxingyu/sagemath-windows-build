
from sage.features.gfan import GfanExecutable, all_features
print("feature all:", [ (f.name, f.is_present()) for f in all_features() ])
print("gfan present:", GfanExecutable().is_present())
print("gfan_bases present:", GfanExecutable('bases').is_present())
print("abs path:", GfanExecutable().absolute_filename())
from sage.interfaces.gfan import gfan
out = gfan('Q[x,y]{x^2-y-1,y^2-xy-2/3}', cmd='bases')
print("bases output:")
print(out)
expected = "Q[x,y]"
assert out.startswith(expected), out
out2 = gfan('Q[x,y]{x^2-y-1,y^2-xy-2/3}', cmd='groebnerfan')
print("groebnerfan output first 300 chars:")
print(out2[:300])
print("OK")
