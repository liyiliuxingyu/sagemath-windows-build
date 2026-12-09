import faulthandler
faulthandler.enable()
from sage.all import SymmetricGroup
from sage.libs.gap.libgap import libgap
G = SymmetricGroup(3)
GG = libgap.Group(G.gens())
S = GG.StabChainImmutable()
print("S created", flush=True)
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
print("ff ok", flush=True)
cosets = ff(S)
print("cosets ok", flush=True)
L = len(cosets)
print("len cosets", L, flush=True)
coset = cosets[0]
print("coset0", coset, flush=True)
n = len(coset)
print("len coset0", n, flush=True)
elt = coset[0]
print("elt0", elt, flush=True)
lp = libgap.ListPerm(elt)
print("ListPerm ok", lp, flush=True)
one = G.one()
print("one", one, flush=True)
new = one._generate_new_GAP(lp)
print("new", new, flush=True)
print("DONE", flush=True)
