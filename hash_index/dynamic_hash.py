class ExtendibleHash:
    def __init__(self, bucket_size=2):
        self.global_depth = 1
        self.bucket_size = bucket_size
        self.directory = [ [] for _ in range(2) ]

    def _hash(self, key):
        return bin(hash(key))[2:].zfill(self.global_depth)[-self.global_depth:]

    def insert(self, key):
        h = self._hash(key)
        idx = int(h, 2)
        bucket = self.directory[idx]

        if key in bucket:
            return  # Avoid duplicates

        if len(bucket) < self.bucket_size:
            bucket.append(key)
        else:
            self.split()
            self.insert(key)  # Re-insert after split

    def split(self):
        self.global_depth += 1
        new_directory = []
        for bucket in self.directory:
            new_directory.append([])
            new_directory.append([])

        # Redistribute all keys in old directory to new buckets
        for bucket in self.directory:
            for key in bucket:
                h = bin(hash(key))[2:].zfill(self.global_depth)[-self.global_depth:]
                idx = int(h, 2)
                new_directory[idx].append(key)

        self.directory = new_directory

    def search(self, key):
        h = self._hash(key)
        idx = int(h, 2)
        return key in self.directory[idx]


if __name__ == "__main__":
    eh = ExtendibleHash()
    for k in range(6):
        eh.insert(k)
    print("Directory:", eh.directory)
    print("Search 3:", eh.search(3))
