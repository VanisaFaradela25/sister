import socket
import struct
import json
import time

def tambah(a, b):
    return a + b

def kali(a, b):
    return a * b

fungsi_tersedia = {
    "tambah": tambah,
    "kali": kali
}

multicast_group = '224.1.1.1'
server_address = ('', 5007)

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind(server_address)

group = socket.inet_aton(multicast_group)
mreq = struct.pack('4sL', group, socket.INADDR_ANY)
sock.setsockopt(socket.IPPROTO_IP, socket.IP_ADD_MEMBERSHIP, mreq)

print("Server Multicast siap menerima pesan...")

while True:
    data, address = sock.recvfrom(1024)
    pesan = json.loads(data.decode())
    fungsi = pesan["fungsi"]
    argumen = pesan["argumen"]

    print(f"Memanggil {fungsi}{tuple(argumen)} dari {address}")

    if fungsi in fungsi_tersedia:
        hasil = fungsi_tersedia[fungsi](*argumen)
        response = {"hasil": hasil}
    else:
        response = {"error": "Fungsi tidak ditemukan"}

    sock.sendto(json.dumps(response).encode(), (multicast_group, 5008))
    time.sleep(0.5)
