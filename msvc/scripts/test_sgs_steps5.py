import faulthandler
faulthandler.enable()
from sage.all import SymmetricGroup
from sage.libs.gap.libgap import libgap
G = SymmetricGroup(3)
GG = libgap.Group(G.gens())
S = GG.StabChainImmutable()
ff = libgap.function_factory("""function ( S0 )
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
cosets = ff(S)
one = G.one()
print("cosets len", len(cosets), flush=True)
for i in range(len(cosets)):
    coset = cosets[i]
    print("coset", i, "len", len(coset), flush=True)
    for j in range(len(coset)):
        elt = coset[j]
        print("  elt", i, j, "=", elt, flush=True)
        lp = libgap.ListPerm(elt)
        print("  ListPerm =", lp, flush=True)
        new = one._generate_new_GAP(lp)
        print("  new =", new, flush=True)
print("convert done", flush=True)
sgs = G.strong_generating_system(implementation="gap")
print("SGS:", sgs, flush=True)
print("DONE", flush=True)
