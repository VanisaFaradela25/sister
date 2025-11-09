import socket
import json

client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server_addr = ("localhost", 9999)

while True:
    fungsi = input("Masukkan fungsi (tambah/kali/keluar): ")
    if fungsi == "keluar":
        break

    a = int(input("Masukkan nilai a: "))
    b = int(input("Masukkan nilai b: "))

    pesan = {"fungsi": fungsi, "argumen": [a, b]}
    client.sendto(json.dumps(pesan).encode(), server_addr)
    data, _ = client.recvfrom(1024)
    print("Hasil:", data.decode(), "\n")

client.close()
