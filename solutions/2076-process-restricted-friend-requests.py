    def connected(self, x: int, y: int) -> bool:
        x, y = self.findset(x), self.findset(y)
        return x == y



        return True
        self.size[x] += self.size[y]
        self.setCount -= 1
        if x == y:
            return False
        if self.size[x] < self.size[y]:
            x, y = y, x
        self.parent[y] = x
    def unite(self, x: int, y: int) -> bool:
        x, y = self.findset(x), self.findset(y)
        self.parent[x] = self.findset(self.parent[x])
        return self.parent[x]

    def findset(self, x: int) -> int:
        if self.parent[x] == x:
            return x
        self.size = [1] * n
        self.n = n
        # Current number of connected components
        self.setCount = n

# Union-find template
class UnionFind:
    def __init__(self, n: int):
        self.parent = list(range(n))
