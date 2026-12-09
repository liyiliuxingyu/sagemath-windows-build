import faulthandler
faulthandler.enable()
print("import", flush=True)
from sage.all import SymmetricGroup
from sage.libs.gap.libgap import libgap
G = SymmetricGroup(3)
gens = G.gens()
print("gens", gens, flush=True)
GG = libgap.Group(gens)
print("GG", GG, flush=True)
S = GG.StabChainImmutable()
print("S created", flush=True)
print("S.orbit", S.orbit, flush=True)
gap_cosets = libgap.function_factory("""function ( S0 )
    local   CosetsStabChain;
    CosetsStabChain := function(S)
        local   cosets, new_coset, pnt, rep;
        if Length(S.generators) = 0  then
            cosets := [ [S.identity] ];
        else
            cosets := CosetsStabChain( S.stabilizer );
            new_coset := [];
            for pnt  in S.orbit  do
                rep := S.identity;
                while S.orbit[1] ^ rep <> pnt  do
                     rep := LeftQuotient( S.transversal[pnt/rep], rep );
                od;
                Add( new_coset, rep );
            od;
            Add( cosets, new_coset );
       fi;
       return cosets;
    end;
    return CosetsStabChain(S0);
end;""")
print("function_factory ok", flush=True)
cosets = gap_cosets(S)
print("cosets computed", flush=True)
print("len(cosets)", len(cosets), flush=True)
for i, coset in enumerate(cosets):
    print("coset", i, "len", len(coset), flush=True)
    for elt in coset:
        print("  elt", elt, flush=True)
print("DONE", flush=True)
