import socket

server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server_socket.bind(('10.131.0.68', 6666))
print("Server is running on 131.0.68:6666")
while True:
    data, addr = server_socket.recvfrom(1024)
    print(f"Received message: {data.decode()} from {addr}")
    with open('users.json', 'a') as f:
        f.write(data.decode() + '\n')
        f.close()