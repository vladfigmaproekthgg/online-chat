import socket
import threading
import random

clients = []

def handle_client(client_socket):
    while True:
        try:
            msg = client_socket.recv(1024).decode()
            if not msg:
                break
            for c in clients:
                if c != client_socket:
                    c.send(msg.encode())
        except:
            break
    clients.remove(client_socket)
    client_socket.close()

def start_server():
    code = str(random.randint(1000, 9999))  # генеруємо 4-значний код
    print(code)

    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind(('0.0.0.0', 5500))  # порт для клієнтів
    server.listen()

    while True:
        client_socket, addr = server.accept()
        clients.append(client_socket)
        thread = threading.Thread(target=handle_client, args=(client_socket,))
        thread.start()

if __name__ == "__main__":
    start_server()
