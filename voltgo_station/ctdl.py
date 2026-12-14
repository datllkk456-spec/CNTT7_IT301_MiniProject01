
"""Phần 1 (AI-0): thư viện cấu trúc dữ liệu tuyến tính của VoltGo.

LinkedQueue và LinkedStack lưu dữ liệu bằng các Node nối nhau;
không dùng list hay collections.deque bên trong.
"""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedQueue:
    """Hàng đợi: vào ở cuối (tail), ra ở đầu (head)."""

    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def is_empty(self):
        return self.head is None

    def peek(self):
        if self.head is None:
            raise IndexError("hàng đợi rỗng")
        return self.head.value

    def to_list(self):
        ket_qua = []
        current = self.head
        while current is not None:
            ket_qua.append(current.value)
            current = current.next
        return ket_qua

    def enqueue(self, value):
        node_moi = Node(value)

        if self.head is None:
            self.head = node_moi
            self.tail = node_moi
        else:
            self.tail.next = node_moi
            self.tail = node_moi

        self._size += 1

    def dequeue(self):
        if self.head is None:
            raise IndexError("hàng đợi rỗng")

        value = self.head.value
        self.head = self.head.next
        self._size -= 1

        if self.head is None:
            self.tail = None

        return value

    def size(self):
        return self._size

    def roi_hang(self, value):
        current = self.head
        previous = None

        while current is not None:
            if current.value == value:
                if previous is None:
                    self.head = current.next
                else:
                    previous.next = current.next

                if current is self.tail:
                    self.tail = previous

                self._size -= 1

                if self.head is None:
                    self.tail = None

                return True

            previous = current
            current = current.next

        return False


class LinkedStack:
    """Ngăn xếp: thêm và lấy ở đầu danh sách liên kết (head là đỉnh)."""

    def __init__(self):
        self.head = None
        self._size = 0

    def is_empty(self):
        return self.head is None

    def push(self, value):
        node_moi = Node(value, self.head)
        self.head = node_moi
        self._size += 1

    def pop(self):
        if self.head is None:
            raise IndexError("ngăn xếp rỗng")

        value = self.head.value
        self.head = self.head.next
        self._size -= 1

        return value

    def peek(self):
        if self.head is None:
            raise IndexError("ngăn xếp rỗng")

        return self.head.value

    def size(self):
        return self._size

    def clear(self):
        self.head = None
        self._size = 0
