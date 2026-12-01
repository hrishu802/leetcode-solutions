
            if prev != -1:
                new_parent[u] = prev

            last[c] = u

            for v in children[u]:
                dfs1(v)

            last[c] = prev

        dfs1(0)

        # Build modified tree
        new_children = [[] for _ in range(n)]

        for i in range(1, n):
            new_children[new_parent[i]].append(i)

        # Calculate subtree sizes
        ans = [1] * n

        def dfs2(u):
            for v in new_children[u]:
                dfs2(v)
                ans[u] += ans[v]

        dfs2(0)

        return ans
