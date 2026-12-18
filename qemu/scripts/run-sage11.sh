#!/bin/bash
export WINEDEBUG=-all
export WINEPREFIX="$HOME/.wine"
cd "$HOME/SageMath-11.0rc0-win64" || exit 1
exec /usr/lib/wine/wine64 cmd /c sage.bat "$@"
