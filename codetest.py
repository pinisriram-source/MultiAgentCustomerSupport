import hashlib

text = "Hello World"

hash_value = hashlib.sha256(text.encode()).hexdigest()

print(hash_value)