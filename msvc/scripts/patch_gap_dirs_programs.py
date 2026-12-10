p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap\runtime\opt\gap-4.16.1\lib\files.gd"
t = open(p, encoding="utf-8").read()
old = '''BIND_GLOBAL( "DirectoriesSystemPrograms", function()
    if GAPInfo.DirectoriesPrograms = false  then
        GAPInfo.DirectoriesPrograms :=
            List( GAPInfo.DirectoriesSystemPrograms, Directory );
        if IsHPCGAP then
            GAPInfo.DirectoriesPrograms :=
                AtomicList( GAPInfo.DirectoriesPrograms );
        fi;
    fi;
    return GAPInfo.DirectoriesPrograms;
end );'''
new = '''BIND_GLOBAL( "DirectoriesSystemPrograms", function()
    local path, dirs, i, j;
    if ARCH_IS_WINDOWS() then
        # [local native-Windows port] Windows PATH entries are separated by
        # ';' and contain drive letters with ':', so recompute the directories
        # here (the kernel-side list is split at ':' unconditionally).
        path := GAPInfo.SystemEnvironment.PATH;
        dirs := [];
        if IsBound( path ) then
            j := 1;
            for i in [1..Length(path)] do
                if path[i] = ';' then
                    if i > j then
                        Add( dirs, Directory( path{[j..i-1]} ) );
                    fi;
                    j := i+1;
                fi;
            od;
            if j <= Length(path) then
                Add( dirs, Directory( path{[j..Length(path)]} ) );
            fi;
        fi;
        return Filtered( dirs, d -> d <> fail );
    fi;
    if GAPInfo.DirectoriesPrograms = false  then
        GAPInfo.DirectoriesPrograms :=
            List( GAPInfo.DirectoriesSystemPrograms, Directory );
        if IsHPCGAP then
            GAPInfo.DirectoriesPrograms :=
                AtomicList( GAPInfo.DirectoriesPrograms );
        fi;
    fi;
    return GAPInfo.DirectoriesPrograms;
end );'''
if old in t:
    t = t.replace(old, new)
    open(p, "w", encoding="utf-8", newline="\n").write(t)
    print("files.gd DirectoriesSystemPrograms patched")
else:
    print("pattern not found")
