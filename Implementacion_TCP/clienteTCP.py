import socket

HOST = '127.0.0.1'
PORT = 65432

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect((HOST, PORT)) 
    
    mensaje = input("Escribe algo para enviar al servidor: ")
    
    s.sendall(mensaje.encode())
    data = s.recv(1024)        
    
    print(f"[/] El servidor me devolvió: {data.decode()}")

