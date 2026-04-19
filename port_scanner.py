import socket

target = input("Enter IP: ")

ports = [22, 80, 443]

for port in ports:
    s = socket.socket()
    result = s.connect_ex((target, port))
    
    if result == 0:
        print(f"Port {port} is OPEN")
    
    s.close()