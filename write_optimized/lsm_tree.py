class LSMTree:
    def __init__(self, threshold=3):
        self.memtable = {}
        self.disk = []
        self.threshold = threshold

    def insert(self, key, value):
        self.memtable[key] = value
        if len(self.memtable) >= self.threshold:
            self.flush()

    def flush(self):
        print("Flushing memtable to disk…")
        self.disk.append(dict(sorted(self.memtable.items())))
        self.memtable.clear()

    def search(self, key):
        if key in self.memtable:
            return self.memtable[key]
        for segment in reversed(self.disk):
            if key in segment:
                return segment[key]
        return None

if __name__ == "__main__":
    lsm = LSMTree()
    lsm.insert(1, "A")
    lsm.insert(2, "B")
    lsm.insert(3, "C")
    lsm.insert(4, "D")  # triggers flush
    print("Search 2:", lsm.search(2))
