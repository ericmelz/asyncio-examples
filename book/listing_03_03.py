import socket


server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

server_address = ('127.0.0.1', 8000)
server_socket.bind(server_address)
server_socket.listen()

connections = []

try:
    while True:
        connection, client_address = server_socket.accept()
        print(f"connected to {client_address}")
        connections.append(connection)

        buffer = b''
        while buffer[-2:] != b'\r\n':
            data = connection.recv(2)
            if not data:
                break
            print(f"I received {data}")
            buffer += data
            print(f"all data is {buffer}")
        connection.sendall(b'Reply: ' + buffer)
finally:
    connection.close()

