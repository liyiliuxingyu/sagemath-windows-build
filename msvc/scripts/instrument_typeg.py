p = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap\runtime\opt\gap-4.16.1\lib\type.g"
t = open(p, encoding="utf-8", errors="replace").read()
bs = chr(92)
def pr(s):
    return 'Print("' + s + bs + 'n");'
if "#NR-start" not in t:
    t = t.replace('BIND_GLOBAL( "NewRepresentation", function ( name, super, arg... )' + chr(10) + '    local   rep, filt;',
                  'BIND_GLOBAL( "NewRepresentation", function ( name, super, arg... )' + chr(10) + '    ' + pr("#NR-start") + chr(10) + '    local   rep, filt;')
    t = t.replace('    rep := NEW_FILTER( name );', '    ' + pr("#NR-before-newfilter") + chr(10) + '    rep := NEW_FILTER( name );' + chr(10) + '    ' + pr("#NR-after-newfilter"))
    # show arg content
    t = t.replace('    ' + pr("#NR-before-newfilter"), '    ' + pr("#NR-arg-length") + chr(10) + '    Print("#NR-arg-len=", LEN_LIST(arg), "' + bs + 'n");' + chr(10) + '    ' + pr("#NR-before-newfilter"))
    # install true method occurrences: add markers around every occurrence (both files' functions)
    t = t.replace('    InstallTrueMethodNewFilter( super, rep );',
                  '    ' + pr("#NR-before-install") + chr(10) + '    InstallTrueMethodNewFilter( super, rep );' + chr(10) + '    ' + pr("#NR-after-install"))
    t = t.replace('    InstallTrueMethodNewFilter( arg[2], cat );',
                  '    ' + pr("#NR-before-install-cat") + chr(10) + '    InstallTrueMethodNewFilter( arg[2], cat );' + chr(10) + '    ' + pr("#NR-after-install-cat"))
    open(p, "w", encoding="utf-8", newline=chr(10)).write(t)
    print("type.g NewRepresentation instrumented")
else:
    print("already instrumented")
