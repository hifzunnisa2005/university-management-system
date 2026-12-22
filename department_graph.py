"""Undirected graph of connections between university departments."""

from collections import deque


class DepartmentGraph:
    def __init__(self, departments):
        self.adjacency = {department: [] for department in departments}

    def add_department(self, department):
        if department not in self.adjacency:
            self.adjacency[department] = []

    def remove_department(self, department):
        if department not in self.adjacency:
            return
        for neighbor in self.adjacency[department]:
            self.adjacency[neighbor].remove(department)
        del self.adjacency[department]

    def add_connection(self, first, second):
        if first not in self.adjacency or second not in self.adjacency:
            raise ValueError("Both departments must exist in the graph.")
        if first == second:
            raise ValueError("A department cannot connect to itself.")
        if second not in self.adjacency[first]:
            self.adjacency[first].append(second)
            self.adjacency[second].append(first)

    def display(self):
        return {
            department: neighbors.copy()
            for department, neighbors in self.adjacency.items()
        }

    def breadth_first_search(self, start):
        if start not in self.adjacency:
            raise ValueError("That department is not in the graph.")
        visited = {start}
        order = []
        queue = deque([start])
        while queue:
            department = queue.popleft()
            order.append(department)
            for neighbor in self.adjacency[department]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)
        return order

    def depth_first_search(self, start):
        if start not in self.adjacency:
            raise ValueError("That department is not in the graph.")
        visited = set()
        order = []
        stack = [start]
        while stack:
            department = stack.pop()
            if department in visited:
                continue
            visited.add(department)
            order.append(department)
            for neighbor in reversed(self.adjacency[department]):
                if neighbor not in visited:
                    stack.append(neighbor)
        return order
