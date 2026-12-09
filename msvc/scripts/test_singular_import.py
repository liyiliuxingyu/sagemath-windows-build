import sys
print('python', sys.version.split()[0])
import sage.all as sage
print('sage imported')
from sage.libs.singular.function import singular_function
print('singular_function imported')
R = sage.PolynomialRing(sage.QQ, 'x,y')
x,y = R.gens()
f = x**2 + y**2
std = singular_function('std')
I = sage.Ideal([f, x*y])
print('std result:', std(I))
print('OK1')
