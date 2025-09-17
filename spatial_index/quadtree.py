class QuadTree:
    def __init__(self, boundary, capacity=2):
        self.boundary = boundary  # (x, y, w, h)
        self.capacity = capacity
        self.points = []
        self.divided = False

    def insert(self, point):
        x, y, w, h = self.boundary
        px, py = point
        if not (x <= px < x+w and y <= py < y+h):
            return False
        if len(self.points) < self.capacity:
            self.points.append(point)
            return True
        if not self.divided:
            self.subdivide()
        return (self.nw.insert(point) or self.ne.insert(point) or
                self.sw.insert(point) or self.se.insert(point))

    def subdivide(self):
        x, y, w, h = self.boundary
        hw, hh = w/2, h/2
        self.nw = QuadTree((x, y, hw, hh))
        self.ne = QuadTree((x+hw, y, hw, hh))
        self.sw = QuadTree((x, y+hh, hw, hh))
        self.se = QuadTree((x+hw, y+hh, hw, hh))
        self.divided = True

if __name__ == "__main__":
    qt = QuadTree((0,0,8,8))
    for p in [(1,1), (2,5), (7,3), (6,6)]:
        qt.insert(p)
    print("Points in root:", qt.points)
