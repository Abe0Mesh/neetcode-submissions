class RandomizedSet:

    '''
    Goal: Create a O(1) get random, and have a container to quciklly insert and remove

    bf:

    use hashset, o1 insrt and removes
    keep a min and max val member varaible and use that as random number range (scatch this)

    what if we just call set.pop()
    '''

    def __init__(self):
        self.set_num = set()


    def insert(self, val: int) -> bool:
        if val in self.set_num:
            return False
        self.set_num.add(val)
        return True

    def remove(self, val: int) -> bool:
        if val not in self.set_num:
            return False
        self.set_num.remove(val)
        return True

    def getRandom(self) -> int:
        popped = self.set_num.pop()
        self.set_num.add(popped)
        return popped
        

        


# Your RandomizedSet object will be instantiated and called as such:
# obj = RandomizedSet()
# param_1 = obj.insert(val)
# param_2 = obj.remove(val)
# param_3 = obj.getRandom()