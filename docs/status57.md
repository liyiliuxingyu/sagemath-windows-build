## 57. Task-board execution: T14 optional components, T15 data/large libs (2026-12-06)

### T14 peripheral optional components - DONE
Newly available (feature -> True):
- ffmpeg: the conda-forge ffmpeg DLL build did not run on this machine
  (0xC0000135; its libmp3lame.dll imports mpg123.dll while the conda mpg123
  package ships libmpg123-0.dll, and after aliasing it further transitive
  deps remained broken).  Instead the self-contained static ffmpeg 9.0.2 from
  the imageio-ffmpeg wheel was installed as
  D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\ffmpeg\Library\bin\ffmpeg.exe (the broken conda exe is
  kept as ffmpeg-conda.exe); "ffmpeg -version" prints 9.0.2 and the Sage
  FFmpeg feature is True.
- imagemagick: conda-forge win-64 package unpacked into
  D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\imagemagick; Library\bin (magick.exe) added to PATH.
- jmol: conda-forge package unpacked into D:\Users\liyi\Documents\deepseek-harness\sagemath\sn\winports\jmol; JMOL_DIR
  set to ...\Library\share\jmol (contains JmolData.jar), so
  JmolDataJar feature is True.
- graph_genus (pip), phitigra (pip), dot2tex (pip): installed, features True.
activate.d (zz_offline_tools.bat) now also sets the ffmpeg/imagemagick PATH
entries and JMOL_DIR.

Not available (recorded):
- kenzo: Common Lisp library, requires ECL (blocked by T05).
- rubiks: source is on the Sage mirror (upstream/rubiks/rubiks-20070912);
  not built in this round (would need an MSVC port of the C sources).
- khoca: no source or package found.
- info: no usable info.exe (MiKTeX does not provide it; conda only has
  m2-texinfo).

### T15 data/large libraries - DONE
- database_cubic_hecke: pip install database_cubic_hecke 2022.4.4 succeeded;
  the Sage feature is True (works together with the ported libhomfly).
- sloane_database: the data is not available from the Sage mirror upstream
  directory and there is no pip package; recorded as not feasible.
- regina: no win-64 package / no pip wheel; recorded as not feasible.
- snappy: Sage's snappy is a compiled Cython extension; PyPI has no Windows
  wheel; recorded as not feasible without a source port.
Evidence: check_t14_features2.log (final feature table), pip_t14b.log,
pip_ffmpeg.log, STATUS 57.

### T20
- The PDF driver kept running in the background during these tests (it was
  not paused; only downloads/pip/feature checks were done).

### Task board
- Completed: T06, T07, T10, T11, T12a-d, T13, T14, T15, T16, T17, T20, T21,
  T22, T23, T24, T25, T26, T27, T29, T30, T31 (24 of 34).
- Remaining: T01/T02/T03 (GAP), T04/T05 (Maxima/ECL), T08, T09, T18, T28,
  T32.
