import base64
import sys


entered_password = b'MDAwMTAxMDEwMTEwMTEwMTEwMTAwMTAwMDAxMTAwMTAwMTAwMTAwMDExMTAwMDAxMDExMDExMDEwMDEwMTAwMA=='
entered_password = base64.b64encode(entered_password)
entered_password = entered_password[::-1]
print(entered_password)