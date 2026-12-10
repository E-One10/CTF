import base64
import pwn

r = pwn.remote('challenge01.root-me.org', 51009)
r.sendlineafter(b'> ', b'flag')
flag_length = len(base64.b64decode(r.recvline()[17:]))
candidates = [set(range(32, 127)) for _ in range(flag_length)]
while any(len(c) > 1 for c in candidates):
    r.sendlineafter(b'> ', b'flag')
    ciphertext = base64.b64decode(r.recvline()[17:])
    for i in range(flag_length):
        candidates[i].discard(ciphertext[i])
print(b''.join(map(bytes, candidates)).decode())
