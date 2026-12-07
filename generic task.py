from typing import Generic, TypeVar, List, Deque
from collections import deque


# ============================================================
# Generic Type
# ============================================================

T = TypeVar("T")


# ============================================================
# Generic Stack
# ============================================================

class Stack(Generic[T]):
    def __init__(self):
        self.items: List[T] = []

    # Add an item to the stack
    def push(self, item: T) -> None:
        self.items.append(item)

    # Remove and return the top item
    def pop(self) -> T:
        if self.is_empty():
            raise IndexError("Cannot pop from an empty stack.")

        return self.items.pop()

    # Return the top item without removing it
    def peek(self) -> T:
        if self.is_empty():
            raise IndexError("Cannot peek at an empty stack.")

        return self.items[-1]

    # Check whether the stack is empty
    def is_empty(self) -> bool:
        return len(self.items) == 0

    # Return number of items
    def size(self) -> int:
        return len(self.items)

    def __str__(self) -> str:
        return str(self.items)


# ============================================================
# Stack[int] Example
# ============================================================

print("===== INTEGER STACK =====")

int_stack: Stack[int] = Stack()

int_stack.push(10)
int_stack.push(20)
int_stack.push(30)

print("Stack:", int_stack)
print("Top element:", int_stack.peek())
print("Size:", int_stack.size())
print("Is empty?", int_stack.is_empty())

print("Popped:", int_stack.pop())
print("Stack after pop:", int_stack)


# ============================================================
# Stack[str] Example
# ============================================================

print("\n===== STRING STACK =====")

str_stack: Stack[str] = Stack()

str_stack.push("Python")
str_stack.push("Java")
str_stack.push("C++")

print("Stack:", str_stack)
print("Top element:", str_stack.peek())
print("Size:", str_stack.size())
print("Is empty?", str_stack.is_empty())

print("Popped:", str_stack.pop())
print("Stack after pop:", str_stack)


# ============================================================
# Test popping from an empty stack
# ============================================================

print("\n===== EMPTY STACK TEST =====")

empty_stack: Stack[int] = Stack()

try:
    empty_stack.pop()
except IndexError as e:
    print("Error:", e)


# Also test peek() on an empty stack
try:
    empty_stack.peek()
except IndexError as e:
    print("Error:", e)


# ============================================================
# OPTIONAL: Generic Queue[T]
# ============================================================

class Queue(Generic[T]):
    def __init__(self):
        self.items: Deque[T] = deque()

    # Add item to the back
    def enqueue(self, item: T) -> None:
        self.items.append(item)

    # Remove and return the front item
    def dequeue(self) -> T:
        if self.is_empty():
            raise IndexError("Cannot dequeue from an empty queue.")

        return self.items.popleft()

    # Return front item without removing it
    def peek(self) -> T:
        if self.is_empty():
            raise IndexError("Cannot peek at an empty queue.")

        return self.items[0]

    def is_empty(self) -> bool:
        return len(self.items) == 0

    def size(self) -> int:
        return len(self.items)

    def __str__(self) -> str:
        return str(list(self.items))


# ============================================================
# Generic Queue Example
# ============================================================

print("\n===== GENERIC QUEUE =====")

queue: Queue[str] = Queue()

queue.enqueue("Ali")
queue.enqueue("Sara")
queue.enqueue("Ahmad")

print("Queue:", queue)
print("Front:", queue.peek())
print("Size:", queue.size())

print("Dequeued:", queue.dequeue())
print("Queue after dequeue:", queue)
