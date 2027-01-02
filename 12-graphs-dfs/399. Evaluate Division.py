class Solution:
    def calcEquation(self, equations, values, queries):
        graph = {}

        for i in range(len(equations)):
            a, b = equations[i]
            graph.setdefault(a, []).append((b, values[i]))
            graph.setdefault(b, []).append((a, 1 / values[i]))

        def dfs(a, b, visited):
            if a not in graph or b not in graph:
                return -1.0

            if a == b:
                return 1.0

            visited.add(a)

            for neighbor, weight in graph[a]:
                if neighbor not in visited:
                    result = dfs(neighbor, b, visited)

                    if result != -1.0:
                        return weight * result

            return -1.0

        result = []

        for a, b in queries:
            result.append(dfs(a, b, set()))

        return result