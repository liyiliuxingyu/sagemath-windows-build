p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\src\sage\interfaces\gp.py"
t = open(p, encoding="utf-8").read()
old = """        Expect.__init__(self,
                        name='pari',
                        prompt='\\\\? ',
                        # --fast so the system gprc isn't read (we configure below)
                        command=command,
                        maxread=maxread,
                        server=server,
                        server_tmpdir=server_tmpdir,
                        script_subdirectory=script_subdirectory,
                        restart_on_ctrlc=False,
                        verbose_start=False,
                        logfile=logfile,
                        eval_using_file_cutoff=1024)"""
new = """        gp_env = {}
        if os.name == "nt":
            # [local native-Windows port] point PARI to the galois data files
            # (galdata); the conda-built gp.exe has a hard-coded build prefix.
            _galdata = os.environ.get("GP_DATA_DIR")
            if not _galdata:
                _cand = r"D:\\Users\\liyi\\Documents\\deepseek-harness\\sagemath\\sn\\winports\\pari-galdata\\data\\galdata"
                if os.path.isdir(_cand):
                    _galdata = _cand
            if _galdata:
                gp_env["GP_DATA_DIR"] = _galdata
        Expect.__init__(self,
                        name='pari',
                        prompt='\\\\? ',
                        # --fast so the system gprc isn't read (we configure below)
                        command=command,
                        maxread=maxread,
                        server=server,
                        server_tmpdir=server_tmpdir,
                        script_subdirectory=script_subdirectory,
                        restart_on_ctrlc=False,
                        verbose_start=False,
                        logfile=logfile,
                        env=gp_env,
                        eval_using_file_cutoff=1024)"""
if old in t:
    t = t.replace(old, new)
    open(p, "w", encoding="utf-8", newline="\n").write(t)
    print("gp.py GP_DATA_DIR env patched")
else:
    print("pattern not found")
