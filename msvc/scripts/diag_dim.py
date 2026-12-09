from sage.rings.rational_field import QQ
R=QQ['x,y']; x,y=R.gens()
I=R.ideal([x**2-1,y**2-1])
print('dim:', I.dimension())
print('gb:', I.groebner_basis())
I2=R.ideal([x**2,x*y])
print('dim2:', I2.dimension(), 'gb2:', I2.groebner_basis())
