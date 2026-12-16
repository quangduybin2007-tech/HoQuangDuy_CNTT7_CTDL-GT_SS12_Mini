from collections import deque
from timeit import timeit
from ctdl import LinkedQueue


def do_goi_het(cac_n):
    ket_qua = []
    for n in cac_n:
        ds = list(range(n))
        hang = LinkedQueue()
        for i in range(n):
            hang.enqueue(i)
        dq = deque(range(n))

        def lay_list():
            while ds:
                ds.pop(0)

        def lay_linked():
            while not hang.is_empty():
                hang.dequeue()

        def lay_deque():
            while dq:
                dq.popleft()

        ket_qua.append((
            n,
            round(timeit(lay_list, number=1) * 1000, 1),
            round(timeit(lay_linked, number=1) * 1000, 1),
            round(timeit(lay_deque, number=1) * 1000, 1),
        ))
    return ket_qua
