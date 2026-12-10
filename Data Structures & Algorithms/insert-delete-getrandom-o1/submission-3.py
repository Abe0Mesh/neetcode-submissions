import random

class RandomizedSet:

    '''
    goal: add and remove and get random in o(1)
    bf;
    - keep a big list, then search through it to remove

    optimize:
    - Map for quick look up and insertion 
    - List to track all unique data, 
    - to delete lsit data in o(1) we use the map to track WHERE the key is inside the array, 

    - {Key is Val : Values is index in array} 
    '''

    def __init__(self):
        self.mp = {} 
        self.vals = [] 
        

    def insert(self, val: int) -> bool:
        if val in self.mp:
            return False
        self.vals.append(val)
        self.mp[val] = len(self.vals) - 1
        return True
        

    def remove(self, val: int) -> bool:
        if val not in self.mp:
            return False
        idx = self.mp[val] 
        temp = self.vals[-1] # now were holding the last value
        self.vals[-1] = val 

        self.vals[idx] = temp # now prev last value take the val at index were delling
        self.mp[temp] = idx

        del self.mp[val]
        self.vals.pop()
        return True

        

    def getRandom(self) -> int:
        return random.choice(self.vals)
        


# Your RandomizedSet object will be instantiated and called as such:
# obj = RandomizedSet()
# param_1 = obj.insert(val)
# param_2 = obj.remove(val)
# param_3 = obj.getRandom()