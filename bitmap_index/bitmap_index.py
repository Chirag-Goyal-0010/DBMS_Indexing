class BitmapIndex:
    def __init__(self, column):
        self.bitmaps = {}
        for i, val in enumerate(column):
            if val not in self.bitmaps:
                self.bitmaps[val] = [0]*len(column)
            self.bitmaps[val][i] = 1

    def query(self, value):
        return self.bitmaps.get(value, [])

if __name__ == "__main__":
    column = ["M", "F", "F", "M", "M"]
    idx = BitmapIndex(column)
    print("Bitmap for M:", idx.query("M"))
    print("Bitmap for F:", idx.query("F"))
