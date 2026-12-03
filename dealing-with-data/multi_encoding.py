import sys


try:
    entered_password = open(sys.argv[1], "rb").read()
except FileNotFoundError:
    print("Input file not found...")
    sys.exit(1)
correct_password = b"ecdgbwfi"

print(f"Read {len(entered_password)} bytes.")


entered_password = bytes.fromhex(entered_password.decode("l1"))
print(f'first =  {entered_password}')
entered_password = bytes.fromhex(entered_password.decode("l1"))
print(f'second =  {entered_password}')
entered_password = bytes.fromhex(entered_password.decode("l1"))
print(f'third =  {entered_password}')
entered_password = bytes.fromhex(entered_password.decode("l1"))
print(f'fourth =  {entered_password}')
print(f'right one =  {correct_password}')

if entered_password == correct_password:
    print("Congrats! Here is your flag:")
    print(open("/flag").read().strip())
else:
    print("Incorrect!")
    sys.exit(1)
