class TimeMap:

    def __init__(self):
        self.store = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.store[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        left, right = 0, len(self.store[key]) - 1
        while left <= right:
            mid = (left + right) // 2
            if self.store[key][mid][0] == timestamp:
                return self.store[key][mid][1]
            elif self.store[key][mid][0] > timestamp:
                right = mid - 1
            else:
                left = mid + 1
        ind = min(left, right)
        return self.store[key][ind][1] if ind >= 0 else ""