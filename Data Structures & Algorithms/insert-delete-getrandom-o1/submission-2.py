class RandomizedSet:
    import random
    '''
    Goal: Find a O(1) way to track unique values and return a random value

    Brute force:
    use a set and add values into the set 
    remove() for o1 removal
    quick search
    but random cause o(n) because we need to grab all set values

    optimized:
    we use two containers, a list to track values, and a dict to track the postion of where a number is
    in the list
    - We are essentailly using map + pointers to treat a list as a set

    for remove two approaches, use pointers for o1 indexing, 
    1. Use filler values in the list, Swap int value for none 
        - Found issue wehn talking outlopud, we would have none values when trying to do random
        - all data in list has to be valid for random, cant treat it like a stack and just move rsp
    2. use pointers and a tempv alue to do a basic postion swap

    after this we delete the key fromt he dict aswell


    failking test acse

    ["insert","insert","insert","insert","getRandom","getRandom","getRandom","getRandom","remove","remove","remove","remove"]
[[2],[2],[1],[1],[],[],[],[],[2],[2],[1],[1]]

    dict {2:0, 1:1}
    list [2,1]
    '''

    def __init__(self):
        self.index_map = {}
        self.val_list = []
        

    def insert(self, val: int) -> bool:
        if val in self.index_map:
            # alr exists
            return False
        self.val_list.append(val) # [1,2,3]
        self.index_map[val] = len(self.val_list) - 1
        return True

    def remove(self, val: int) -> bool:
        if val not in self.index_map:
            return False
        # move last elm to cur index
        # swap 2
        # [1,2,3,4] move 4 to 2
        temp = self.val_list[-1] # 4
        self.val_list[-1] = val # [1,2,3,2]
        self.val_list[self.index_map[val]] = temp # [1,4,3,2]
        self.index_map[temp] = self.index_map[val]
        #remove 2
        self.val_list.pop()
        del self.index_map[val]

        return True
        

    def getRandom(self) -> int:
        return random.choice(self.val_list)


# Your RandomizedSet object will be instantiated and called as such:
# obj = RandomizedSet()
# param_1 = obj.insert(val)
# param_2 = obj.remove(val)
# param_3 = obj.getRandom()