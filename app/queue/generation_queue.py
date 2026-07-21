from collections import deque


class GenerationQueue:

    def __init__(self):
        self.queue = deque()

    def add(self, file):

        self.queue.append(file)

    def get(self):

        if self.queue:

            return self.queue.popleft()

        return None

    def empty(self):

        return len(self.queue) == 0