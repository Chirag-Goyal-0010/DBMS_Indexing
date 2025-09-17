"""
Buffer Tree Demo
Buffer trees batch inserts into a buffer before flushing to children.
This reduces disk I/O by grouping operations.
"""

class BufferTree:
    def __init__(self, buffer_limit=3):
        self.buffer = []
        self.disk = []
        self.buffer_limit = buffer_limit

    def insert(self, key):
        self.buffer.append(key)
        if len(self.buffer) >= self.buffer_limit:
            self.flush()

    def flush(self):
        print("Flushing buffer to disk:", self.buffer)
        self.disk.extend(sorted(self.buffer))
        self.buffer.clear()

    def search(self, key):
        if key in self.buffer:
            return True
        return key in self.disk

if __name__ == "__main__":
    bt = BufferTree()
    for val in [10, 5, 7, 20, 3, 15]:
        bt.insert(val)
    print("Disk after flushes:", bt.disk)
    print("Search 7:", bt.search(7))
    print("Search 100:", bt.search(100))
