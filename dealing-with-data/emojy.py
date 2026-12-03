import sys


try:
    entered_password = open("pqfg", "rb").read()
except FileNotFoundError:
    print("Input file not found...")
    sys.exit(1)
correct_password = "bcmpbhud".encode("utf-16")
print(correct_password)

print(f"Read {len(entered_password)} bytes.")


entered_password = bytes.fromhex(entered_password.decode("l1"))


