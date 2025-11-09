from mpi4py import MPI
import numpy as np

comm = MPI.COMM_WORLD
rank = comm.Get_rank()
size = comm.Get_size()

if rank == 0:
    data = np.arange(1, 24, dtype='i') 
    print(f"Data awal: {data}")
    n = len(data)
    counts = [n//size + (1 if i < n % size else 0) for i in range(size)]
    displs = [sum(counts[:i]) for i in range(size)]
else:
    data = None
    counts = None
    displs = None

counts = comm.bcast(counts, root=0)
displs = comm.bcast(displs, root=0)

sub_data = np.empty(counts[rank], dtype='i')

comm.Scatterv([data, counts, displs, MPI.INT], sub_data, root=0)

local_even = np.sum(sub_data % 2 == 0)
local_odd = np.sum(sub_data % 2 != 0)

total_even = comm.reduce(local_even, op=MPI.SUM, root=0)
total_odd = comm.reduce(local_odd, op=MPI.SUM, root=0)

if rank == 0:
    print(f"Jumlah genap = {total_even}, Jumlah ganjil = {total_odd}")
