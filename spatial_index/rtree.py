class RTreeNode:
    def __init__(self, rect=None, children=None):
        self.rect = rect
        self.children = children or []

def rect_contains(r, p):
    x1,y1,x2,y2 = r
    px,py = p
    return x1 <= px <= x2 and y1 <= py <= y2

class RTree:
    def __init__(self, rect):
        self.root = RTreeNode(rect, [])

    def insert(self, point):
        self.root.children.append(RTreeNode((point[0],point[1],point[0],point[1])))

    def search(self, point):
        return any(rect_contains(c.rect, point) for c in self.root.children)

if __name__ == "__main__":
    rt = RTree((0,0,10,10))
    rt.insert((2,3))
    rt.insert((5,5))
    print("Search (5,5):", rt.search((5,5)))
    print("Search (9,9):", rt.search((9,9)))
