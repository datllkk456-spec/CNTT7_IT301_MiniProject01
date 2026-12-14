
"""Phần 2 (AI-1): đo thời gian lấy hết n phần tử bằng ba cách cài hàng đợi."""
import timeit
from collections import deque
from ctdl import LinkedQueue


def do_goi_het(cac_n):
    """Với từng n: dựng sẵn list, LinkedQueue, deque; đo thời gian lấy hết."""
    ket_qua = []

    for n in cac_n:
        # Dựng dữ liệu trước khi đo thời gian
        ds = list(range(n))

        hang_lien_ket = LinkedQueue()
        for i in range(n):
            hang_lien_ket.enqueue(i)

        hang_deque = deque(range(n))

        # Đo thời gian lấy hết phần tử
        ms_list = timeit.timeit(
            lambda: [ds.pop(0) for _ in range(n)],
            number=1
        ) * 1000

        ms_linked = timeit.timeit(
            lambda: [hang_lien_ket.dequeue() for _ in range(n)],
            number=1
        ) * 1000

        ms_deque = timeit.timeit(
            lambda: [hang_deque.popleft() for _ in range(n)],
            number=1
        ) * 1000

        ket_qua.append((
            n,
            round(ms_list, 1),
            round(ms_linked, 1),
            round(ms_deque, 1)
        ))

    return ket_qua
