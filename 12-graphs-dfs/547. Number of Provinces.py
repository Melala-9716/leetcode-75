class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        visited = set()
        provinces = 0

        for i in range(len(isConnected)):
            if i not in visited:
                provinces += 1
                stack = [i]

                while stack:
                    city = stack.pop()

                    if city not in visited:
                        visited.add(city)

                        for j in range(len(isConnected)):
                            if isConnected[city][j] == 1 and j not in visited:
                                stack.append(j)

        return provinces