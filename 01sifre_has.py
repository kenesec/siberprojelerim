import hashlib

metin = "kenan123"
bayt_metin = metin.encode()

hash_objesi = hashlib.sha256(bayt_metin)
hashli_hal = hash_objesi.hexdigest()

print("senin gizli kodun burada!:", hashli_hal)
