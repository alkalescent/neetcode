"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        maximum = 0
        for interval in intervals:
            maximum = max(maximum, interval.end)
        calendar = [0] * maximum
        for interval in intervals:
            for i in range(interval.start, interval.end):
                if calendar[i]:
                    return False
                calendar[i] = 1
        return True