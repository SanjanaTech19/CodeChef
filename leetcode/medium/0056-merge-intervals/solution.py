class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        if not intervals:
            return []
        
        intervals.sort()
        merged = [intervals[0]]

        for current in intervals[1:]:
            last = merged[-1]
            if current[0] <= last[-1]:
                if current[-1] > last[-1]:
                    last[1] = current[-1]
            else:
                merged.append(current)
        return merged