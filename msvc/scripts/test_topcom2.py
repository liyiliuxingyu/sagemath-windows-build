
import sage.features.topcom as T
print([x for x in dir(T) if not x.startswith('_')])
from sage.features.topcom import TOPCOM
print("feature:", TOPCOM().is_present())
