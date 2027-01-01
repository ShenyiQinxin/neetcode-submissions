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
        if val in self.valIdx:
            idx = self.valIdx[val]
            if idx != len(self.arr)-1:
                # remove from the arr
                endVal = self.arr[len(self.arr)-1]
                self.arr[idx] = endVal
                self.arr.pop()
                # remove from the map
                self.valIdx[endVal] = idx 
                del self.valIdx[val]
            else:
                self.arr.pop()
                del self.valIdx[val]
            return True
        else:
            return False

        
    def getRandom(self) -> int:
        return random.choice(self.arr)

        


# Your RandomizedSet object will be instantiated and called as such:
# obj = RandomizedSet()
# param_1 = obj.insert(val)
# param_2 = obj.remove(val)
# param_3 = obj.getRandom()