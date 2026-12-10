p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap\runtime\opt\gap-4.16.1\lib\system.g"
lines = open(p, encoding="utf-8").read().split("\n")
start = None
for i, ln in enumerate(lines):
    if "local native-Windows port" in ln and i > 300:
        start = i
        break
if start is None:
    print("patched block not found")
else:
    # block begins one line before comment? find the 'if IsBound...' line
    s = start
    while s > 0 and lines[s-1].strip() != "":
        s -= 1
    # locate the if line and its matching 17-line span
    ifline = None
    for k in range(start - 5, start + 3):
        if lines[k].strip().startswith("if IsBound(GAPInfo.SystemEnvironment.PATH)"):
            ifline = k
            break
    if ifline is None:
        print("if line not found")
    else:
        assert lines[ifline + 22].strip() == "fi;", lines[ifline+22]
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
        lines[ifline:ifline+22] = oldblock
        open(p, "w", encoding="utf-8", newline="\n").write("\n".join(lines))
        print("system.g reverted at line", ifline + 1)
