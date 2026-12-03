from Crypto.Util.strxor import strxor
import pyperclip
while True:
    input_1 = input("msg - ").encode("utf-8")
    key = input("key - ").encode("utf-8")
    pyperclip.copy(strxor(input_1, key).decode("utf-8"))
    print(strxor(input_1, key))
