from mpi4py import MPI
import numpy as np

comm = MPI.COMM_WORLD
rank = comm.Get_rank()
size = comm.Get_size()

if rank == 0:
    data = np.arange(20, dtype='i')
    print(f"Data awal: {data}")
else:
    data = None

sub_data = np.empty(5, dtype='i')
comm.Scatter(data, sub_data, root=0)

local_sum = np.sum(sub_data)
print(f"Proses {rank} menerima {sub_data}, jumlah lokal = {local_sum}")

total_sum = comm.reduce(local_sum, op=MPI.SUM, root=0)

if rank == 0:
    print(f"\nJumlah total dari semua elemen = {total_sum}")

