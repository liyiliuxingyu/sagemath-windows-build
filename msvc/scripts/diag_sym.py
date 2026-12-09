import sage.all as sage
x = sage.var('x')
f = (x+1)**3
print(f.expand(), sage.diff(x**3, x), sage.sin(x).subs(x=1).n())
