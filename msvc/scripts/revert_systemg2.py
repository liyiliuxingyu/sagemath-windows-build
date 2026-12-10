p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap\runtime\opt\gap-4.16.1\lib\system.g"
lines = open(p, encoding="utf-8").read().split("\n")
ifline = None
for i, ln in enumerate(lines):
    if ln.strip().startswith("if IsBound(GAPInfo.SystemEnvironment.PATH)") and any("local native-Windows port" in lines[j] for j in range(i, min(i+4, len(lines)))):
        ifline = i
        break
if ifline is None:
    print("patched block not found; nothing to revert")
else:
    end = ifline + 22
    assert lines[end-1].strip() == "fi;", (ifline, lines[end-1])
    oldblock = [
"    if IsBound(GAPInfo.SystemEnvironment.PATH) then",
"      j:= 1;",
"      for i in [1..LENGTH(GAPInfo.SystemEnvironment.PATH)] do",
"        if GAPInfo.SystemEnvironment.PATH[i] = ':' then",
"          if i > j then",
"            ADD_LIST(GAPInfo.DirectoriesSystemPrograms,",
"                  MakeImmutable(GAPInfo.SystemEnvironment.PATH{[j..i-1]}));",
"          fi;",
"          j := i+1;",
"        fi;",
"      od;",
"      if j <= LENGTH( GAPInfo.SystemEnvironment.PATH ) then",
"        ADD_LIST( GAPInfo.DirectoriesSystemPrograms,",
"            MakeImmutable(GAPInfo.SystemEnvironment.PATH{ [ j ..",
"                LENGTH( GAPInfo.SystemEnvironment.PATH ) ] } ));",
"      fi;",
"    fi;",
    ]
    lines[ifline:end] = oldblock
    open(p, "w", encoding="utf-8", newline="\n").write("\n".join(lines))
    print("system.g reverted at line", ifline+1, "new total", len(lines))
