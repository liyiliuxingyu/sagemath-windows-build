from sage.rings.rational_field import QQ
R=QQ['x,y']; x,y=R.gens()
print(R.ideal([x**2-1,y**2-1]).radical())
