from multiprocessing import Process

def tugas(id):
    print(f"Proses {id} sedang jalan")

if __name__ == "__main__":
    proses = []
    for i in range(4):
        p = Process(target=tugas, args=(i,))
        proses.append(p)
        p.start()

    for p in proses:
        p.join()
