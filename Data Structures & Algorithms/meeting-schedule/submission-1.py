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
            # start, end = interval.start, interval.end
            maximum = max(maximum, interval.end)
        calendar = [0] * maximum
        for interval in intervals:
            for i in range(interval.start, interval.end):
                if calendar[i]:
                    # for time, avail in enumerate(calendar):
                    #     print(time, avail)
                    return False
                calendar[i] = 1
        # print('hello')
        # for time, avail in enumerate(calendar):
        #     print(time, avail)
        return True
