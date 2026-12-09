# [local native-Windows patch] bliss is built from vendored sources
# (bliss 0.77, needed for the Digraph interface used by bliss.pyx).
bliss_sources = files(
  'bliss_src/bliss/defs.cc',
  'bliss_src/bliss/abstractgraph.cc',
  'bliss_src/bliss/graph.cc',
  'bliss_src/bliss/digraph.cc',
  'bliss_src/bliss/orbit.cc',
  'bliss_src/bliss/partition.cc',
  'bliss_src/bliss/uintseqhash.cc',
  'bliss_src/bliss/utils.cc',
  'bliss_src/bliss/bliss_C.cc',
)
bliss = declare_dependency(
  include_directories: include_directories(
    '.',
    'bliss_src',
    'bliss_src/bliss',
  ),
)

if is_windows
  # [local native-Windows patch] mcqd is a header-only library; the header is
  # in a standalone prefix (D:/sn/winports/mcqd, no conda installation).
  mcqd = declare_dependency(
    compile_args: ['-I' + 'D:/sn/winports/mcqd/include'],
  )
else
  mcqd = disabler()
  mcqd = dependency('Mcqd', method: 'cmake', required: false, disabler: true)
  if not mcqd.found()
    if cc.has_header('mcqd.h', required: get_option('mcqd'))
      # mcqd is a header-only library
      mcqd = declare_dependency()
    endif
  endif
endif

# [local native-Windows patch] cliquer is built from the vendored sources in
# sage/graphs/cliquer (the patched driver cl.c is part of the Sage sources).
cliquer_sources = files(
  'cliquer/cliquer/cliquer.c',
  'cliquer/cliquer/graph.c',
  'cliquer/cliquer/reorder.c',
)
cliquer = declare_dependency(
  include_directories: include_directories(
    '.',
    'cliquer',
    'cliquer/wincompat',
  ),
)

planarity = dependency('libplanarity', required: false, disabler: true)
if not planarity.found()
  # fallback for older versions without pkg-config
  planarity = cc.find_library(
    'planarity',
    required: false,
    disabler: true,
  )
endif
planarity_compile_args = []
if planarity.found()
  if cc.has_header('planarity/graphLib.h', dependencies: planarity)
    planarity_compile_args += '-DSAGE_PLANARITY_HAVE_GRAPHLIB_H'
  elif cc.has_header('planarity/graph.h', dependencies: planarity)
    planarity_compile_args += '-DSAGE_PLANARITY_HAVE_GRAPH_H'
  else
    error(
      'planarity library found, but neither planarity/graphLib.h nor planarity/graph.h is available',
    )
  endif
endif

py.install_sources(
  '__init__.py',
  'all.py',
  'asteroidal_triples.pyx',
  'bipartite_graph.py',
  'bliss.pyx',
  'centrality.pyx',
  'chrompoly.pyx',
  'cliquer.pxd',
  'cliquer.pyx',
  'cographs.py',
  'comparability.pyx',
  'connectivity.pxd',
  'connectivity.pyx',
  'convexity_properties.pxd',
  'convexity_properties.pyx',
  'cycle_enumeration.py',
  'digraph.py',
  'digraph_generators.py',
  'distances_all_pairs.pxd',
  'distances_all_pairs.pyx',
  'domination.py',
  'dot2tex_utils.py',
  'edge_connectivity.pyx',
  'generic_graph.py',
  'generic_graph_pyx.pxd',
  'generic_graph_pyx.pyx',
  'genus.pyx',
  'graph.py',
  'graph_coloring.pyx',
  'graph_database.py',
  'graph_editor.py',
  'graph_generators.py',
  'graph_generators_pyx.pyx',
  'graph_input.py',
  'graph_latex.py',
  'graph_list.py',
  'graph_plot.py',
  'graph_plot_js.py',
  'hyperbolicity.pyx',
  'hypergraph_generators.py',
  'independent_sets.pxd',
  'independent_sets.pyx',
  'isgci.py',
  'isoperimetric_inequalities.pyx',
  'line_graph.pyx',
  'lovasz_theta.py',
  'matching.py',
  'matching_covered_graph.py',
  'matchpoly.pyx',
  'mcqd.pxd',
  'mcqd.pyx',
  'morphisms.py',
  'orientations.py',
  'partial_cube.py',
  'path_enumeration.pyx',
  'planarity.pyx',
  'pq_trees.py',
  'print_graphs.py',
  'schnyder.py',
  'spanning_tree.pyx',
  'strongly_regular_db.pyx',
  'traversals.pxd',
  'traversals.pyx',
  'tutte_polynomial.py',
  'views.pyx',
  'weakly_chordal.pyx',
  subdir: 'sage/graphs',
)


extension_data = {
  'asteroidal_triples': files('asteroidal_triples.pyx'),
  'centrality': files('centrality.pyx'),
  'chrompoly': files('chrompoly.pyx'),
  'cliquer': files('cliquer.pyx'),
  'comparability': files('comparability.pyx'),
  'connectivity': files('connectivity.pyx'),
  'convexity_properties': files('convexity_properties.pyx'),
  'distances_all_pairs': files('distances_all_pairs.pyx'),
  'generic_graph_pyx': files('generic_graph_pyx.pyx'),
  'genus': files('genus.pyx'),
  'graph_generators_pyx': files('graph_generators_pyx.pyx'),
  'hyperbolicity': files('hyperbolicity.pyx'),
  'independent_sets': files('independent_sets.pyx'),
  'isoperimetric_inequalities': files('isoperimetric_inequalities.pyx'),
  'line_graph': files('line_graph.pyx'),
  'matchpoly': files('matchpoly.pyx'),
  'planarity': files('planarity.pyx'),
  'spanning_tree': files('spanning_tree.pyx'),
  'strongly_regular_db': files('strongly_regular_db.pyx'),
  'views': files('views.pyx'),
  'weakly_chordal': files('weakly_chordal.pyx'),
}

foreach name, pyx : extension_data
  deps = [py_dep, cysignals, flint, gmp]
  c_args = []
  sources = pyx
  if name == 'cliquer'
    deps += cliquer
    c_args += ['/DINLINE=__inline']
    sources += cliquer_sources
  elif name == 'planarity'
    deps += planarity
    c_args += planarity_compile_args
  endif
  py.extension_module(
    name,
    sources: sources,
    subdir: 'sage/graphs',
    install: true,
    c_args: c_args,
    include_directories: [
      inc_cpython,
      inc_data_structures,
      inc_flint,
      inc_rings,
    ],
    dependencies: deps,
  )
endforeach

extension_data_cpp = {
  'edge_connectivity': files('edge_connectivity.pyx'),
  'graph_coloring': files('graph_coloring.pyx'),
  'path_enumeration': files('path_enumeration.pyx'),
  'traversals': files('traversals.pyx'),
}

foreach name, pyx : extension_data_cpp
  py.extension_module(
    name,
    sources: pyx,
    subdir: 'sage/graphs',
    install: true,
    override_options: ['cython_language=cpp'],
    include_directories: [
      inc_cpython,
      inc_data_structures,
      inc_flint,
      inc_rings,
    ],
    dependencies: [py_dep, cysignals, flint, gmp],
  )
endforeach

py.extension_module(
  'bliss',
  sources: files('bliss.pyx') + bliss_sources,
  subdir: 'sage/graphs',
  install: true,
  override_options: ['cython_language=cpp'],
  include_directories: [inc_cpython, inc_data_structures, inc_flint, inc_rings],
  dependencies: [py_dep, cysignals, bliss],
)

py.extension_module(
  'mcqd',
  sources: files('mcqd.pyx'),
  subdir: 'sage/graphs',
  install: true,
  override_options: ['cython_language=cpp'],
  include_directories: [inc_cpython, inc_data_structures, inc_flint, inc_rings],
  dependencies: [py_dep, cysignals, mcqd],
)

# Record in the config file whether or not optional packages were
# found, so that we don't have to look for them at runtime.
conf_data.set10('BLISS_ENABLED', true)
conf_data.set10('MCQD_ENABLED', mcqd.found())

subdir('base')
subdir('generators')
subdir('graph_decompositions')
subdir('tests')
