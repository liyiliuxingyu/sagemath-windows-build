import difflib
a = open(r'D:\\sn\\singular-port\\mpi_upstream.py', encoding='utf-8').read().splitlines()
b = open(r'D:\\sn\\sage-10.10\\src\\sage\\rings\\polynomial\\multi_polynomial_ideal.py', encoding='utf-8').read().splitlines()
print('upstream lines', len(a), 'current lines', len(b))
diff = list(difflib.unified_diff(a, b, 'upstream', 'current', lineterm='', n=2))
print('diff lines', len(diff))
print('\n'.join(diff[:250]))