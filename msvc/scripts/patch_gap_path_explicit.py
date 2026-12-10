p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap\runtime\opt\gap-4.16.1\lib\files.gd"
t = open(p, encoding="utf-8").read()
old = """        path := fail;
        for i in RecNames( GAPInfo.SystemEnvironment ) do
            if LowercaseString( i ) = "path" then
                path := GAPInfo.SystemEnvironment.( i );
                break;
            fi;
        od;
        dirs := [];"""
new = """        path := fail;
        if IsBound( GAPInfo.SystemEnvironment.PATH ) then
            path := GAPInfo.SystemEnvironment.PATH;
        elif IsBound( GAPInfo.SystemEnvironment.path ) then
            path := GAPInfo.SystemEnvironment.path;
        fi;
        dirs := [];"""
if old in t:
    t = t.replace(old, new)
    open(p, "w", encoding="utf-8", newline="\n").write(t)
    print("files.gd explicit PATH lookup patched")
else:
    print("files.gd pattern not found")
