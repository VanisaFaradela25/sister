import socket
import struct
import json

multicast_group = '224.1.1.1'
server_address = ('', 5008)

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
group = socket.inet_aton(multicast_group)
mreq = struct.pack('4sL', group, socket.INADDR_ANY)
sock.setsockopt(socket.IPPROTO_IP, socket.IP_ADD_MEMBERSHIP, mreq)

server = ('224.1.1.1', 5007)

print("Client Multicast siap.")
print("Fungsi: tambah(a, b), kali(a, b)\n")

while True:
    fungsi = input("Masukkan fungsi (tambah/kali/keluar): ")
    if fungsi == "keluar":
        break

    a = int(input("Masukkan nilai a: "))
    b = int(input("Masukkan nilai b: "))

    pesan = {"fungsi": fungsi, "argumen": [a, b]}
    sock.sendto(json.dumps(pesan).encode(), server)

    data, _ = sock.recvfrom(1024)
    hasil = json.loads(data.decode())
    print("Hasil dari server:", hasil, "\n")
