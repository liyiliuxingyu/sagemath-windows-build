p = r'D:\\sn\\sage-10.10\\src\\sage\\interfaces\\sagespawn.py'
t = open(p, encoding='utf-8').read()
if 'WindowsConPTYSpawn' not in t:
    block = open(r'D:\\sn\\singular-port\\conpty_block.py', encoding='utf-8').read()
    t = t + block
    open(p, 'w', encoding='utf-8', newline=chr(10)).write(t)
    print('appended', len(block))
else:
    print('already')
