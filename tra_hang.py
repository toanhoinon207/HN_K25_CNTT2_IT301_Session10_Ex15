
from collections import deque


class TwoStackQueue:
    # Hàng đợi sử dụng hai ngăn xếp.
    # _in nhận phiếu mới, _out dùng để lấy phiếu ra.

    def __init__(self):
        self._in = []
        self._out = []

    def enqueue(self, ticket):
        self._in.append(ticket)

    def dequeue(self):
        if not self._out:
            while self._in:
                self._out.append(self._in.pop())

        if not self._out:
            raise IndexError("hàng đợi rỗng")

        return self._out.pop()

    def peek(self):
        if not self._out:
            while self._in:
                self._out.append(self._in.pop())

        if not self._out:
            raise IndexError("hàng đợi rỗng")

        return self._out[-1]

    def size(self):
        return len(self._in) + len(self._out)

class DequeQueue:
    def __init__(self):
        self._queue = deque()

    def enqueue(self, ticket):
        self._queue.append(ticket)

    def dequeue(self):
        if not self._queue:
            raise IndexError("hàng đợi rỗng")

        return self._queue.popleft()

    def peek(self):
        if not self._queue:
            raise IndexError("hàng đợi rỗng")

        return self._queue[0]

    def size(self):
        return len(self._queue)


if __name__ == "__main__":
    q = TwoStackQueue()

    for t in ("TH01", "TH02", "TH03"):
        q.enqueue(t)

    print("Xử lý:", q.dequeue(), q.dequeue())
    print("Đầu hàng:", q.peek())
    print("Xử lý:", q.dequeue())
