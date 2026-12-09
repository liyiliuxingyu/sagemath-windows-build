import sage.all as sage
print('has vector:', hasattr(sage, 'vector'))
print('has PowerSeriesRing:', hasattr(sage, 'PowerSeriesRing'))
print('has MatrixSpace:', hasattr(sage, 'MatrixSpace'))
print('has Ideal:', hasattr(sage, 'Ideal'))
print('has Zmod:', hasattr(sage, 'Zmod'))
try:
    import sage.modules.free_module_element as f
    print('module vector:', hasattr(f, 'vector'))
except Exception as e:
    print('import err', e)
try:
    from sage.rings.power_series_ring import PowerSeriesRing
    print('PowerSeriesRing direct OK')
except Exception as e:
    print('ps err', e)
