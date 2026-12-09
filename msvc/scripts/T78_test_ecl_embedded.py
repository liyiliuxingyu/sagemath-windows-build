from sage.libs.ecl import ecl_eval
for expr in ['(require :asdf)', '(print :asdf-in-embedded)', '(print (find-package :asdf))']:
    try:
        print(expr, '->', ecl_eval(expr))
    except Exception as e:
        print(expr, '-> ERR', type(e).__name__, str(e)[:200])
