from sage.features.rubiks import Rubiks
r = Rubiks().is_present()
print('FEATURE rubiks', bool(r), r.reason)
