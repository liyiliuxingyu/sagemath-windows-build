
import sys
print("sys.path[:5] =", sys.path[:5])
import sage
print("sage.__file__ =", sage.__file__)
import sage.misc
print("sage.misc.__path__ =", list(sage.misc.__path__))
print("misc module file:", getattr(sage.misc, '__file__', None))
