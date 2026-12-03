key = 0x2d
msg = input('msg- ')

# encrypt: XOR every byte with the key
data = msg.encode('utf-8')
encrypted = bytes(b ^ key for b in data)
print(encrypted)
#hex_dec = key^encrypted_msg
#res = bytes.fromhex(hex_dec).decode('utf-8')
#print(res)