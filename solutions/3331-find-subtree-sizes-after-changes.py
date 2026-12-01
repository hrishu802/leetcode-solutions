
            if prev != -1:
                new_parent[u] = prev

            last[c] = u

            for v in children[u]:
                dfs1(v)

            last[c] = prev

        dfs1(0)

        new_children = [[] for _ in range(n)]

            prev = last[c]
            c = ord(s[u]) - ord('a')
        def dfs1(u):

        last = [-1] * 26
        new_parent = parent[:]

            children[parent[i]].append(i)
        for i in range(1, n):
        children = [[] for _ in range(n)]

        n = len(parent)
    def findSubtreeSizes(self, parent: List[int], s: str) -> List[int]:
class Solution:
        for i in range(1, n):
            new_children[new_parent[i]].append(i)
