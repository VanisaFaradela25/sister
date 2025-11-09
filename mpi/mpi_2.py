from multiprocessing import Process, Queue
import numpy as np

def worker(sub_data, q, rank):
    local_sum = np.sum(sub_data)
    print(f"Proses {rank} menerima {sub_data}, jumlah lokal = {local_sum}")
    q.put(local_sum)

if __name__ == "__main__":
    data = np.arange(20, dtype=int)  # Data dari 0 sampai 19
    print(f"Data awal: {data}")

    n_processes = 4
    chunk_size = len(data) // n_processes

    q = Queue()
    processes = []

    # Bagi data ke beberapa proses
    for i in range(n_processes):
        sub_data = data[i*chunk_size:(i+1)*chunk_size]
        p = Process(target=worker, args=(sub_data, q, i))
        processes.append(p)
        p.start()

    # Tunggu semua proses selesai
    for p in processes:
        p.join()

    # Kumpulkan hasil (seperti Reduce di MPI)
    total_sum = 0
    while not q.empty():
        total_sum += q.get()

    print(f"\nJumlah total dari semua elemen = {total_sum}")

