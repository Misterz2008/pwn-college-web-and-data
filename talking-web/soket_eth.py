import socket

send_mac = bytes.fromhex("9e8d584f9e56")
receive_mac = bytes.fromhex("de1fec3bd10b")
type_pac = b"\xff\xff"
payload = b"hello"


s = socket.socket(socket.AF_PACKET, socket.SOCK_RAW)
s.bind(("eth0", 0))
data_send = receive_mac + send_mac + type_pac + payload
s.send(data_send)
