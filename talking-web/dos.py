import threading
import socket
import time

succeful = 0
fails = 0
lock = threading.Lock()

def flood():
    global succeful, fails
    while True:
        try:
            s = socket.create_connection(("10.0.0.2", 31337), timeout=1)
            with lock:
                succeful += 1
            try:
                s.recv(1024)   # blocks until the SERVER times out (~1s) and closes it
            except OSError:
                pass
            finally:
                s.close()
        except OSError:
            with lock:
                fails += 1

for _ in range(300):
    threading.Thread(target=flood, daemon=True).start()

while True:
    time.sleep(2)
    print(f'succeful={succeful} fails={fails}', flush=True)