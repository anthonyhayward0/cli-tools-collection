import socket, sys
host, port = sys.argv[1], int(sys.argv[2])
s = socket.socket()
s.settimeout(2)
try:
    s.connect((host, port))
    print(f"{host}:{port} open")
except Exception as e:
    print(f"Closed: {e}")
finally:
    s.close()
