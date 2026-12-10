p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap\runtime\opt\gap-4.16.1\lib\system.g"
lines = open(p, encoding="utf-8").read().split("\n")
start = None
for i, ln in enumerate(lines):
    if ln == "    if IsBound(GAPInfo.SystemEnvironment.PATH) then" and lines[i+16].strip() == "fi;":
        start = i
        break
if start is None:
    print("block start not found")
else:
    block = lines[start:start+17]
    assert block[0].strip().startswith("if IsBound"), block[0]
    assert block[16].strip() == "fi;", block[16]
    if any("ARCH_IS_WINDOWS" in b for b in block):
        print("already patched")
    else:
        newblock = [
"    if IsBound(GAPInfo.SystemEnvironment.PATH) then",
"      # [local native-Windows port] Windows PATH entries are separated by ';'",
"      # (and contain drive letters with ':'), so do not split at ':' there.",
"      j:= 1;",
"      for i in [1..LENGTH(GAPInfo.SystemEnvironment.PATH)] do",
"        if (ARCH_IS_WINDOWS() and",
"            GAPInfo.SystemEnvironment.PATH[i] = ';')",
"           or (not ARCH_IS_WINDOWS() and",
"               GAPInfo.SystemEnvironment.PATH[i] = ':') then",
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
        lines[start:start+17] = newblock
        open(p, "w", encoding="utf-8", newline="\n").write("\n".join(lines))
        print("system.g patched at line", start + 1)
