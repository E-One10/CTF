from Cryptodome.PublicKey import RSA
from Cryptodome.Util.number import bytes_to_long, inverse, long_to_bytes
from factordb.factordb import FactorDB

public_key = RSA.importKey(open('ch34/pubkey.pem', 'r').read())
f = FactorDB(public_key.n)
f.connect()
p, q = f.get_factor_list()
c, d = bytes_to_long(open('ch34/flag.enc', 'rb').read()), inverse(public_key.e, (p - 1) * (q - 1))
print('Decrypted text:', long_to_bytes(pow(c, d, public_key.n)).decode(errors='ignore'))
