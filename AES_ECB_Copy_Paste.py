import pwn

r = pwn.remote('challenge01.root-me.org', 51060)
r.sendlineafter(b't\n\n', b'2')
r.sendlineafter(b'\n', b'admin","isAdmin":              tru')
part1 = r.recvline()[54:150]
r.sendlineafter(b't\n\n', b'2')
r.sendlineafter(b'\n', b'')
part2 = r.recvline()[118:150]
r.sendlineafter(b't\n\n', b'1')
r.sendlineafter(b'\n', part1 + part2)
print('Flag:', r.recvline()[42:-1].decode())
