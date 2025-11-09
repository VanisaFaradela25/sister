from mpi4py import MPI
import numpy as np
import math

comm = MPI.COMM_WORLD
rank = comm.Get_rank()
size = comm.Get_size()

if rank == 0:
    data = np.arange(1, 11, dtype='i')  
    n = len(data)
    counts = [n // size + (1 if i < n % size else 0) for i in range(size)]
    displs = [sum(counts[:i]) for i in range(size)]
else:
    data = None
    counts = None
    displs = None

counts = comm.bcast(counts, root=0)
displs = comm.bcast(displs, root=0)
sub_data = np.empty(counts[rank], dtype='i')
comm.Scatterv([data, counts, displs, MPI.INT], sub_data, root=0)
sub_fact = np.array([math.factorial(x) for x in sub_data], dtype='i')
if rank == 0:
    result = np.empty(len(data), dtype='i')
else:
    result = None

comm.Gather(sub_fact, result, root=0)

if rank == 0:
    print(f"Faktorial semua elemen: {result}")
