"""
STACK DATA STRUCTURE (LIFO)
Last In First Out
"""

class Stack:
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)
        print(f"{item} pushed")

    def pop(self):
        if not self.is_empty():
            return self.items.pop()
        return "Stack is empty"

    def peek(self):
        if not self.is_empty():
            return self.items[-1]

    def is_empty(self):
        return len(self.items) == 0


if __name__ == "__main__":
    stack = Stack()
    stack.push("Book A")
    stack.push("Book B")
    print("Top item:", stack.peek())
    print("Removed:", stack.pop())
