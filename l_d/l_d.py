# signer = Signer()
#     value = signer.sign("My")
    
#     try:
#         original = signer.unsign(value)
#         print(f"original value : {original}")
#     except BadSignature:
#         print("tampering")
    
#     a = {"crypto":original}

a = {"name" : "suresh","role":"developer","age":21}
b = dict.keys(a)
print(b)
c = dict.values(a)
print(c)

k = [2,4,5,6]
t = k[0:3:3]
print(t)