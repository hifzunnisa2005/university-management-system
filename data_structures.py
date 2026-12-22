"""Simple stack, queue, and singly linked list implementations."""

from collections import deque


class Stack:
    """Last-in, first-out collection used for student access history."""

    def __init__(self):
        self._items = []

    def push(self, item):
        self._items.append(item)

    def pop(self):
        if self.is_empty():
            raise IndexError("The history stack is empty.")
        return self._items.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("The history stack is empty.")
        return self._items[-1]

    def is_empty(self):
        return len(self._items) == 0

    def display(self):
        return list(self._items)


class Queue:
    """First-in, first-out collection used for admission requests."""

    def __init__(self):
        self._items = deque()

    def enqueue(self, item):
        self._items.append(item)

    def dequeue(self):
        if self.is_empty():
            raise IndexError("The admission queue is empty.")
        return self._items.popleft()

    def front(self):
        if self.is_empty():
            raise IndexError("The admission queue is empty.")
        return self._items[0]

    def is_empty(self):
        return len(self._items) == 0

    def display(self):
        return list(self._items)


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    """Singly linked list of registration numbers for processed admissions."""

    def __init__(self):
        self.head = None

    def insert_beginning(self, data):
        node = Node(data)
        node.next = self.head
        self.head = node

    def insert_end(self, data):
        node = Node(data)
        if self.head is None:
            self.head = node
            return
        current = self.head
        while current.next is not None:
            current = current.next
        current.next = node

    def search(self, value):
        current = self.head
        while current is not None:
            if current.data == value:
                return True
            current = current.next
        return False

    def display(self):
        values = []
        current = self.head
        while current is not None:
            values.append(current.data)
            current = current.next
        return values

    def count(self):
        total = 0
        current = self.head
        while current is not None:
            total += 1
            current = current.next
        return total
