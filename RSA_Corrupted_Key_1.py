from Cryptodome.Cipher import PKCS1_v1_5
from Cryptodome.PublicKey import RSA
from Cryptodome.Util.number import bytes_to_long, inverse
from factordb.factordb import FactorDB

with open('ch33/private.dump', 'r') as f:
    N = bytes_to_long(bytes.fromhex(''.join(filter(lambda x: x in '0123456789abcdef', f.read()[37:1742]))))
e, f = 65537, FactorDB(N)
f.connect()
p, q = f.get_factor_list()
cipher = PKCS1_v1_5.new(RSA.construct((N, e, inverse(e, (p - 1) * (q - 1)))))
print('Decrypted text:', cipher.decrypt(open('ch33/secret.dat', 'rb').read(), False).decode())
