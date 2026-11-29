class TimeMap:

    def __init__(self):
        self.map = defaultdict(list)
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.map[key].append((timestamp, value))
        

    def get(self, key: str, timestamp: int) -> str:
        values = self.map[key] 
        if len(values) == 0:
            return ""

        low, high = 0, len(values)
        while low < high:
            mid = (low + high) // 2
            if values[mid][0] > timestamp:
                high = mid
            else:
                low = mid + 1
        # Low is first value such that low > timestamp
        # Low - 1 is last value such that low <= timestamp
        index = low - 1
        return values[index][1] if (0 <= index <= len(values)-1 and values[index][0] <= timestamp) else ""

        
