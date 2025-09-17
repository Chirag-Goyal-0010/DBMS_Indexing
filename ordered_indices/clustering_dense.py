class DenseIndex:
    def __init__(self, data):
        self.index = {k: i for i, k in enumerate(data)}

    def search(self, key):
        return self.index.get(key, None)

if __name__ == "__main__":
    data = [10, 20, 30, 40, 50]
    dense = DenseIndex(data)
    print("Dense Index:", dense.index)
    print("Search 30:", dense.search(30))