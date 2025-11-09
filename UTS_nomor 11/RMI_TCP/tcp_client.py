import socket
import json

while True:
    fungsi = input("Masukkan fungsi (tambah/kali/keluar): ")
    if fungsi == "keluar":
        break

    a = int(input("Masukkan nilai a: "))
    b = int(input("Masukkan nilai b: "))

    pesan = {"fungsi": fungsi, "argumen": [a, b]}
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect(("localhost", 8888))
    client.send(json.dumps(pesan).encode())

    hasil = client.recv(1024).decode()
    print("Hasil:", hasil, "\n")

    client.close()
