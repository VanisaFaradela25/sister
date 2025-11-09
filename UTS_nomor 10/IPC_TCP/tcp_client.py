import socket

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect(("localhost", 9999))

while True:
    pesan = input("Ketik pesan ke server (atau ketik 'keluar' untuk berhenti): ")
    if pesan.lower() == "keluar":
        break

    client_socket.send(pesan.encode())
    data = client_socket.recv(1024).decode()
    print(f"Balasan dari server: {data}\n")

client_socket.close()
