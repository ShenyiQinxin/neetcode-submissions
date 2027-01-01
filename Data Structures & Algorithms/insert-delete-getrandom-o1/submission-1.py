class RandomizedSet:

    def __init__(self):
        self.arr = []
        self.valIdx = {}
        

    def insert(self, val: int) -> bool:
        if val in self.valIdx:
            return False
        self.arr.append(val)
        self.valIdx[val] = len(self.arr)-1
        return True
        
    def remove(self, val: int) -> bool:
        if val not in self.valIdx:
            return False
        if self.valIdx[val] == len(self.arr)-1:
            self.arr.pop()
            del self.valIdx[val]
        else:
            # remove from arr
            idx = self.valIdx[val]
            lastVal = self.arr[-1]
            self.arr[idx] = lastVal
            self.arr.pop()
            # remove from valIdx
            self.valIdx[lastVal] = idx
            del self.valIdx[val]
            

        return True
        

    def getRandom(self) -> int:
        return random.choice(self.arr)
        
        


# Your RandomizedSet object will be instantiated and called as such:
# obj = RandomizedSet()
# param_1 = obj.insert(val)
# param_2 = obj.remove(val)
# param_3 = obj.getRandom()