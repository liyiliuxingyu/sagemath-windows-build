import sage.all as sage
x=sage.var('x')
print('var:', x, type(x))
print('expand:', ((x+1)**3).expand())
print('diff:', sage.diff(x**3, x))
print('sin:', sage.sin(x).subs(x=1).n())
print('symbolic OK')
