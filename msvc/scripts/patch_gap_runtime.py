"""Port-local patch for the bundled native GAP runtime.

Insert a dummy UNIXSelect binding into lib/streams.gi before it is used by the
ReadAllLine PTY method, silencing the "Unbound global variable" syntax warning
that GAP prints when loading its library on the native-Windows (MSVC) build.
"""

import os
import shutil

GAP_RUNTIME = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\gap\runtime\opt\gap-4.16.1"
STREAMS = os.path.join(GAP_RUNTIME, "lib", "streams.gi")
MARKER = "PORT: dummy binding for UNIXSelect"
BLOCK = (
    "\n"
    "#############################################################################\n"
    "##  " + MARKER + "\n"
    "##  The native Windows (MSVC) GAP build does not define UNIXSelect;\n"
    "##  without this binding GAP prints an unbound-global syntax warning\n"
    "##  while loading the library, which leaks into Sage doctests.\n"
    "##  This method is only used by the UNIX PTY stream implementation.\n"
    "if not IsBound(UNIXSelect) then\n"
    "    BindGlobal(\"UNIXSelect\", function(arg) return fail; end);\n"
    "fi;\n"
    "\n"
)

def main():
    with open(STREAMS, encoding="utf-8") as f:
        text = f.read()
    if MARKER in text:
        print("already patched:", STREAMS)
        return 0
    anchor = "InstallMethod( ReadAllLine, \"iostream,boolean,function\","
    idx = text.find(anchor)
    if idx < 0:
        raise SystemExit("anchor not found in " + STREAMS)
    shutil.copyfile(STREAMS, STREAMS + ".preport.bak")
    text = text[:idx] + BLOCK + text[idx:]
    with open(STREAMS, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print("patched:", STREAMS)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())