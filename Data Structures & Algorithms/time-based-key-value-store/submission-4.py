class TimeMap:

    '''
    goal: find data using time range aswell as a key
    timestamp_prev <= timestamp.
    bf; 
    keep a list for each key
    use a map to list ds
    we just index into map then search list for closest time stamp thats <=ts

    get is o N other two are o1
    optimize: 
    find a way to search oru vals list in shroter then o (N)
    [(1,happy) (2,sad) (3,cool) ] e.g timestamp is target 

    '''

    def __init__(self):
        self.mp = {} 


    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.mp:
            self.mp[key] = [] 
        self.mp[key].append((timestamp, value))
        

    def get(self, key: str, timestamp: int) -> str:
        best = "" 
        if key not in self.mp:
            return best
        vals = self.mp[key] # list of (timestamp,value) ordered crongolgocaily 

        l = 0
        r = len(vals) - 1
        

        while l <= r:
            mid = (l + r) // 2

            t, val = vals[mid]

            if t <= timestamp:
                best = val
                l = mid + 1
            else:
                r = mid - 1 # time is too far ahead

        return best


