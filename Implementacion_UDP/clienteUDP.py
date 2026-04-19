import socket

HOST = '127.0.0.1'
PORT = 65433

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
    mensaje = input("Escribe algo para enviar al servidor UDP: ")
    s.sendto(mensaje.encode(), (HOST, PORT))  
    data, _ = s.recvfrom(1024)              
    print(f"[/] El servidor me devolvió: {data.decode()}")