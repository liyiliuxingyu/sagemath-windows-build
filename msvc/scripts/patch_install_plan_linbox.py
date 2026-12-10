"""Add the manually built FFLAS/LinBox modules to the meson editable install plan.

The manual modules are built by build_linbox_native.bat with clang-cl (the
meson project compiler cl cannot compile the LinBox headers).  The meson-python
editable loader reads build/cp312/meson-info/intro-install_plan.json, so the
modules have to be registered there; re-run this script after any meson
reconfigure that regenerates the install plan.
"""
import json
import os
import sys

BUILD = r"D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\sage-10.10\build\cp312"
PLAN = os.path.join(BUILD, "meson-info", "intro-install_plan.json")
MODULES = [
    "matrix_modn_dense_float",
    "matrix_modn_dense_double",
    "matrix_rational_sparse",
]


def main():
    with open(PLAN, encoding="utf-8") as f:
        plan = json.load(f)
    changed = False
    for name in MODULES:
        src = os.path.join(BUILD, "src", "sage", "matrix", name + ".cp312-win_amd64.pyd")
        if not os.path.exists(src):
            print("missing module (build first):", src)
            continue
        if src in plan.get("targets", {}):
            continue
        plan.setdefault("targets", {})[src] = {
            "destination": "{py_platlib}\\sage/matrix\\" + name + ".cp312-win_amd64.pyd",
            "tag": "runtime",
            "subproject": None,
            "install_rpath": None,
            "build_rpaths": [],
        }
        changed = True
        print("registered", name)
    if changed:
        with open(PLAN, "w", encoding="utf-8") as f:
            json.dump(plan, f, indent=2)
        print("install plan patched")
    else:
        print("install plan unchanged")


if __name__ == "__main__":
    sys.exit(main())