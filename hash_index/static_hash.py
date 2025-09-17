class Node:
    def __init__(self, key, value):
        self.key, self.value, self.next = key, value, None

class HashTable:
    def __init__(self, size=10):
        self.table = [None] * size

    def _hash(self, key):
        return hash(key) % len(self.table)

    def insert(self, key, value):
        idx = self._hash(key)
        new_node = Node(key, value)
        if not self.table[idx]:
            self.table[idx] = new_node
        else:
            cur = self.table[idx]
            while cur.next:
                cur = cur.next
            cur.next = new_node

    def search(self, key):
        idx = self._hash(key)
        cur = self.table[idx]
        while cur:
            if cur.key == key:
                return cur.value
            cur = cur.next
        return None

if __name__ == "__main__":
    ht = HashTable()
    ht.insert("id1", "Alice")
    ht.insert("id2", "Bob")
    print("Search id1:", ht.search("id1"))
