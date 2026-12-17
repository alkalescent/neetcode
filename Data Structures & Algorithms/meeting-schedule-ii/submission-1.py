"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        maximum = 0
        for interval in intervals:
            maximum = max(maximum, interval.end)
        calendar = [0] * maximum
        for interval in intervals:
            for i in range(interval.start, interval.end):
                calendar[i] += 1
        return max(calendar) if calendar else 0