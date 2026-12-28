# def h(word):
#     total = sum(ord(c) for c in word)


word = "app"
word2 = "le"

print(sum(ord(c) for c in word + word2) % 8)

class HashTable:
    def __init__(self, size=8):
        self.size = size
        self.cells = [[] for _ in range(size)]
    
    def index(self, key):
        return sum(ord(c) for c in key) % self.size

    def put(self, key, value):
        cell = self.cells[self.index(key)]
        for pair in cell:
            if pair[0] == key:
                pair[1] = value
                return
        cell.append([key, value])

    def get(self, key):
        for k, v in self.cells[self.index(key)]:
            if k == key:
                return v
        return None


from collections import Counter

counts = Counter("mississippi")
print(counts)