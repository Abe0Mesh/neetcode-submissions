from collections import OrderedDict
class LRUCache:
    '''
    bf
    - each put we just reorder a container based on its use, 
    - O(N) / O(n)

    op
    - 
    '''

    def __init__(self, capacity: int):
        self.od = OrderedDict()
        self.cap = capacity

    def get(self, key: int) -> int:
        if key in self.od:
            # shift they key we used to the right
            # return val
            self.od.move_to_end(key)
            return self.od[key]
        else:
            return -1
        # return key if exists
        # else reutrn -1

    def put(self, key: int, value: int) -> None:
        ## if  exits: update value of key
        # else, add key val pair, if new addition causes capacitt overflow
        # drop least recently uesd key
        if key in self.od:
            self.od[key] = value
            self.od.move_to_end(key) 
        else:
            if len(self.od) >= self.cap:
                self.od.popitem(last=False)
                self.od[key] = value
                self.od.move_to_end(key)

            else:
                self.od[key] = value
                self.od.move_to_end(key)


