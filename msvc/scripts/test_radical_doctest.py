from sage.rings.rational_field import QQ
R=QQ['x,y,z']; x,y,z=R.gens()
print('r1:', (x**2, y**3, (x*z)**4 + y**3 + 10*x**2) and R.ideal([x**2, y**3, (x*z)**4 + y**3 + 10*x**2]).radical(), flush=True)
p=z**2+1; q=z**3+2
print('r2:', R.ideal([p*q**2, y - z**2]).radical(), flush=True)
from sage.rings.finite_rings.finite_field_constructor import GF
RF=GF(37)['x,y,z']; a,b,c=RF.gens()
print('r3:', RF.ideal([(c**2+1)*(c**3+2)**2, b - c**2]).radical(), flush=True)
print('r4 dim1:', QQ['x,y'].gens() and QQ['x,y'].ideal([QQ['x,y'].gens()[0]**2, QQ['x,y'].gens()[0]*QQ['x,y'].gens()[1]]).radical(), flush=True)
