#!/usr/bin/env python3
"""Re-apply the native-Windows import-speed fix to the meson-python editable loader.

The loader installed by the editable hook re-read and re-parsed the (large)
meson install plan on every Sage module import (~170 ms per import, making
import sage.all take ~250 s).  This script caches the parsed tree.

Run after any editable-hook reinstall/reconfigure:
    python patch_editable_loader.py
"""
import os
import sys

LOADER = os.path.join(
    sys.prefix, "Lib", "site-packages", "_sagemath_editable_loader.py")

OLD = """        _sentinel = os.path.join(self._build_path, 'meson-info', 'sage-skip-rebuild')
        if self._build_path in os.environ.get(MARKER, '').split(os.pathsep) or os.path.exists(_sentinel):
            # [local patch] skip the rebuild but keep serving the cached install plan
            install_plan_path = os.path.join(self._build_path, 'meson-info', 'intro-install_plan.json')
            with open(install_plan_path, 'r', encoding='utf8') as f:
                install_plan = json.load(f)
            tree = collect(install_plan)
            return find_spec(fullname, tree)
        tree = self._rebuild()
        return find_spec(fullname, tree)"""

NEW = """        _sentinel = os.path.join(self._build_path, 'meson-info', 'sage-skip-rebuild')
        if self._build_path in os.environ.get(MARKER, '').split(os.pathsep) or os.path.exists(_sentinel):
            # [local patch] skip the rebuild but keep serving the install plan.
            # Parse the (large) install plan only once: re-reading it on every
            # import made each Sage module import cost ~170 ms (sage.all > 4 min).
            return find_spec(fullname, self._skip_rebuild_tree())
        tree = self._rebuild()
        return find_spec(fullname, tree)

    @functools.lru_cache(maxsize=1)
    def _skip_rebuild_tree(self) -> Node:
        install_plan_path = os.path.join(self._build_path, 'meson-info', 'intro-install_plan.json')
        with open(install_plan_path, 'r', encoding='utf8') as f:
            install_plan = json.load(f)
        return collect(install_plan)"""


def main():
    if not os.path.exists(LOADER):
        print("loader not found:", LOADER)
        return 1
    text = open(LOADER, encoding="utf-8").read()
    if "_skip_rebuild_tree" in text:
        print("already patched:", LOADER)
        return 0
    if OLD not in text:
        print("pattern not found in", LOADER)
        return 1
    open(LOADER, "w", encoding="utf-8", newline="\n").write(text.replace(OLD, NEW, 1))
    print("patched:", LOADER)
    return 0


if __name__ == "__main__":
    sys.exit(main())
