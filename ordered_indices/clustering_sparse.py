class SparseIndex:
    def __init__(self, data, block_size=2):
        self.index = {data[i]: i for i in range(0, len(data), block_size)}

    def search(self, key):
        candidates = [k for k in self.index.keys() if k <= key]
        if not candidates:
            return None
        nearest = max(candidates)
        return self.index[nearest]

if __name__ == "__main__":
    data = [10, 20, 30, 40, 50]
    sparse = SparseIndex(data)
    print("Sparse Index:", sparse.index)
    print("Search 30:", sparse.search(30))
