import socket
import json

def tambah(a, b):
    return a + b

def kali(a, b):
    return a * b

fungsi_tersedia = {
    "tambah": tambah,
    "kali": kali
}

server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server.bind(("localhost", 9999))
print("UDP Server siap menerima permintaan...")

while True:
    data, addr = server.recvfrom(1024)
    pesan = json.loads(data.decode())
    fungsi = pesan["fungsi"]
    argumen = pesan["argumen"]
    print(f"Memanggil {fungsi}{tuple(argumen)} dari {addr}")

    if fungsi in fungsi_tersedia:
        hasil = fungsi_tersedia[fungsi](*argumen)
        server.sendto(str(hasil).encode(), addr)
    else:
        server.sendto(b"Fungsi tidak ditemukan!", addr)
