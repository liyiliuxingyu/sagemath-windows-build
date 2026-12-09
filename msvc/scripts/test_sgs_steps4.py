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
c0 = cosets[0]
e0 = c0[0]
print("e0", e0, flush=True)
print("calling ListPerm", flush=True)
lp = libgap.ListPerm(e0)
print("lp ok:", lp, flush=True)
one = G.one()
print("one:", one, flush=True)
print("calling _generate_new_GAP", flush=True)
new = one._generate_new_GAP(lp)
print("new:", new, flush=True)
print("DONE", flush=True)
