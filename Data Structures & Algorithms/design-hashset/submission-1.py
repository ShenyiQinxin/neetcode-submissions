class MyHashSet:

    def __init__(self):
        self.buckets = [[] for _ in range(1000)]
        

    def add(self, key: int) -> None:
        idx = key % 1000
        for e in self.buckets[idx]:
            if key == e:
                return
        self.buckets[idx].append(key)     

    def remove(self, key: int) -> None:
        idx = key % 1000
        for e in self.buckets[idx]:
            if key == e:
                self.buckets[idx].remove(key)
                return


    def contains(self, key: int) -> bool:
        idx = key % 1000
        for e in self.buckets[idx]:
            if key == e:
                return True
        return False



        


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)