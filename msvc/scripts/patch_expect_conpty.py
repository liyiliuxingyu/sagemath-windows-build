p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\interfaces\expect.py"
t = open(p, encoding="utf-8").read()
old = '''                if sys.platform == "win32":
                    # [local native-Windows patch] no pty available
                    self._expect = WindowsSpawn(cmd,
                            logfile=self.__logfile,
                            timeout=None,  # no timeout
                            env=pexpect_env,
                            name=self._repr_(),
                            echo=self._terminal_echo,
                            quit_string=self._quit_string())'''
new = '''                if sys.platform == "win32":
                    # [local native-Windows patch] no pty available
                    spawn_cls = WindowsSpawn
                    if getattr(self, "_use_conpty", False):
                        try:
                            from sage.interfaces.sagespawn import (
                                ConPTYSpawn, conpty_available)
                            if conpty_available():
                                spawn_cls = ConPTYSpawn
                        except Exception:
                            pass
                    self._expect = spawn_cls(cmd,
                            logfile=self.__logfile,
                            timeout=None,  # no timeout
                            env=pexpect_env,
                            name=self._repr_(),
                            echo=self._terminal_echo,
                            quit_string=self._quit_string())'''
if old in t:
    t = t.replace(old, new)
    open(p, "w", encoding="utf-8", newline="\n").write(t)
    print("expect.py win32 spawn patched")
else:
    print("pattern not found")
