from sage.all import singular
singular(389)
R1 = singular.ring(0, '(x,y)', 'dp')
for poly in ['x^2-1', 'x^2-y^2', '9*x^2-9', 'x^16-1']:
    try:
        f = singular(poly)
        F = f.factorize()
        print(poly, '->', str(F).replace(chr(10), ' | ')[:300], flush=True)
    except BaseException as e:
        print(poly, 'ERR', type(e).__name__, str(e)[:150], flush=True)
print('DONE', flush=True)
