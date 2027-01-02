class SmallestInfiniteSet:
    def __init__(self):
        self.current = 1
        self.added_back = []

    def popSmallest(self) -> int:
        if self.added_back:
            self.added_back.sort()
            return self.added_back.pop(0)

        num = self.current
        self.current += 1
        return num

    def addBack(self, num: int) -> None:
        if num < self.current and num not in self.added_back:
            self.added_back.append(num)


# Your SmallestInfiniteSet object will be instantiated and called as such:
# obj = SmallestInfiniteSet()
# param_1 = obj.popSmallest()
# obj.addBack(num)

