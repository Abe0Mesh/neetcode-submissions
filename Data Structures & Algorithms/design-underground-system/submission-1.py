class UndergroundSystem:
    '''
    Goal: Calculate timmes between train stations

    Brute fruce:
    1. each id gets a dict, value is a 2d array, [[station,time]]
    2. when we get to get average we search the id and match up trips then calculate durations
    time/space: O(N^2)/O(n^2)

    optimizing:
    1. my abbove approach has an issue, we arnt garnteed trips will be closed and we cant get a and b data in one fucntion without the help of hte ohter
    So what if we used a queu, 
    check in appends to the queue
    check out pops
    ___
    quque seems overkill
    as its id specific
    what if I used a dict, 
    key = id
    value is most recent check in time, a id cant check in twice
    when we get to check out we grab value from the check in dict, 
    calulate check out time and add that to a second dict key = (a,b) = [list of durations] 


["checkIn","checkOut","checkIn","checkOut","getAverageTime","getAverageTime"]
[[1,"A",1],[1,"B",6],[1,"B",7],[1,"A",15],["A","B"],["B","A"]]

[a,1] 
    '''
    def __init__(self):
        self.durs = {}
        self.user_check_in = {}

    def checkIn(self, id: int, stationName: str, t: int) -> None:
        self.user_check_in[id] = (stationName, t)

    def checkOut(self, id: int, stationName: str, t: int) -> None:
        station_start, start_time = self.user_check_in[id]
        trip = (station_start,stationName)
        if trip not in self.durs:
            self.durs[trip] = (0,0) # total time & trip counts
        past_total, past_count = self.durs.get(trip)
        new_total = (past_total + (t - start_time))
        self.durs[trip] = (new_total, past_count + 1)
        
    def getAverageTime(self, startStation: str, endStation: str) -> float:
        # check out - chin in = dur
        total, count = self.durs[(startStation,endStation)]
        return total / count
