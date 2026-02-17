"""
QUEUE DATA STRUCTURE (FIFO)
First In First Out
"""

from collections import deque

class Queue:
    def __init__(self):
        self.queue = deque()

    def enqueue(self, item):
        self.queue.append(item)
        print(f"{item} added")

    def dequeue(self):
        if self.queue:
            return self.queue.popleft()
        return "Queue empty"

    def display(self):
        print("Queue:", list(self.queue))


if __name__ == "__main__":
    q = Queue()
    q.enqueue("Customer 1")
    q.enqueue("Customer 2")
    print("Served:", q.dequeue())
    q.display()
