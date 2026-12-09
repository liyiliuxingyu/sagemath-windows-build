import sys
print("platform:", sys.platform)
from sage.interfaces.sagespawn import SageSpawn, SagePtyProcess
print("imported SageSpawn:", SageSpawn)
sp = SageSpawn('python -c "print(42)"', name="test-child")
print("repr:", sp)
sp.expect("42")
print("expect matched, before=", sp.before)
sp.close()
print("SAGESPAWN OK")
