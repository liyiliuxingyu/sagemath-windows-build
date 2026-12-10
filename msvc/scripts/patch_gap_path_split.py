p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap\runtime\opt\gap-4.16.1\lib\system.g"
t = open(p, encoding="utf-8").read()
old = '''    if IsBound(GAPInfo.SystemEnvironment.PATH) then
      j:= 1;
      for i in [1..LENGTH(GAPInfo.SystemEnvironment.PATH)] do
        if GAPInfo.SystemEnvironment.PATH[i] = ':' then
          if i > j then
            ADD_LIST(GAPInfo.DirectoriesSystemPrograms,
                  MakeImmutable(GAPInfo.SystemEnvironment.PATH{[j..i-1]}));
          fi;
          j := i+1;
        fi;
      od;
      if j <= LENGTH( GAPInfo.SystemEnvironment.PATH ) then
        ADD_LIST( GAPInfo.DirectoriesSystemPrograms,
            MakeImmutable(GAPInfo.SystemEnvironment.PATH{ [ j ..
                LENGTH(GAPInfo.SystemEnvironment.PATH ) ] } ));
      fi;
    fi;'''
new = '''    if IsBound(GAPInfo.SystemEnvironment.PATH) then
      # [local native-Windows port] Windows PATH entries are separated by ';'
      # (and contain drive letters with ':'), so do not split at ':' there.
      j:= 1;
      for i in [1..LENGTH(GAPInfo.SystemEnvironment.PATH)] do
        if (ARCH_IS_WINDOWS() and
            GAPInfo.SystemEnvironment.PATH[i] = ';')
           or (not ARCH_IS_WINDOWS() and
               GAPInfo.SystemEnvironment.PATH[i] = ':') then
          if i > j then
            ADD_LIST(GAPInfo.DirectoriesSystemPrograms,
                  MakeImmutable(GAPInfo.SystemEnvironment.PATH{[j..i-1]}));
          fi;
          j := i+1;
        fi;
      od;
      if j <= LENGTH( GAPInfo.SystemEnvironment.PATH ) then
        ADD_LIST( GAPInfo.DirectoriesSystemPrograms,
            MakeImmutable(GAPInfo.SystemEnvironment.PATH{ [ j ..
                LENGTH(GAPInfo.SystemEnvironment.PATH ) ] } ));
      fi;
    fi;'''
if old in t:
    t = t.replace(old, new)
    open(p, "w", encoding="utf-8", newline="\n").write(t)
    print("system.g PATH splitting patched")
else:
    print("pattern not found")
