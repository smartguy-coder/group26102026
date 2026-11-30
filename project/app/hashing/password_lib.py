from pwdlib import PasswordHash



password_hash = PasswordHash.recommended()
hash = password_hash.hash("herminetincture")
print(hash)
hash = password_hash.hash("herminetincture")
print(hash)
hash = password_hash.hash("herminetincture")
print(hash)
hash = password_hash.hash("herminetincture")
print(hash)
hash = password_hash.hash("herminetincture")
print(hash)
hash = password_hash.hash("herminetincture")
print(hash)
hash = password_hash.hash("herminetincture")
print(hash)
hash = password_hash.hash("herminetincture")
print(hash)
hash333 = password_hash.hash("herminetincture")
print(hash333)

my_password = "herminetincture1"

is_valid = password_hash.verify(my_password, hash333)
print(is_valid)
