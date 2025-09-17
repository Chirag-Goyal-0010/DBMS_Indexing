class CompositeIndex:
    def __init__(self):
        self.index = {}

    def insert(self, key_tuple, record):
        self.index[key_tuple] = record

    def search(self, key_tuple):
        return self.index.get(key_tuple)

if __name__ == "__main__":
    ci = CompositeIndex()
    ci.insert(("Alice", 25), {"id": 1, "city": "NY"})
    ci.insert(("Bob", 30), {"id": 2, "city": "LA"})
    print(ci.search(("Alice", 25)))
