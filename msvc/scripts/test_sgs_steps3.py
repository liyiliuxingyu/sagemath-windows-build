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
print("cosets ok, type:", type(cosets), flush=True)
print("indexing cosets[0]", flush=True)
c0 = cosets[0]
print("c0 indexed, type:", type(c0), flush=True)
print("len c0:", len(c0), flush=True)
print("indexing c0[0]", flush=True)
e0 = c0[0]
print("e0 indexed, type:", type(e0), flush=True)
print("repr e0:", repr(e0), flush=True)
print("str e0:", str(e0), flush=True)
print("DONE", flush=True)
