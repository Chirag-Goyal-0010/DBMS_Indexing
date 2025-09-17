class Node:
    def __init__(self, point, axis):
        self.point, self.axis, self.left, self.right = point, axis, None, None

def build_kdtree(points, depth=0):
    if not points:
        return None
    k = len(points[0])
    axis = depth % k
    points.sort(key=lambda x: x[axis])
    median = len(points)//2
    node = Node(points[median], axis)
    node.left = build_kdtree(points[:median], depth+1)
    node.right = build_kdtree(points[median+1:], depth+1)
    return node

if __name__ == "__main__":
    pts = [(2,3), (5,4), (9,6), (4,7), (8,1)]
    tree = build_kdtree(pts)
    print("KD-Tree root:", tree.point)
