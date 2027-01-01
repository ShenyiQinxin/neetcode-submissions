class MyHashSet:

    def __init__(self):
        self.capacity = 1000
        self.buckets = [[] for _ in range(self.capacity)]
        

    def add(self, key: int) -> None:
        idx = key % self.capacity
        bucket = self.buckets[idx]
        for e in bucket:
            if e == key:
                return
        bucket.append(key)
        

    def remove(self, key: int) -> None:
        idx = key % self.capacity
        bucket = self.buckets[idx]
        for e in bucket:
            if e == key:
                bucket.remove(e)
                return
        

    def contains(self, key: int) -> bool:
        idx = key % self.capacity
        bucket = self.buckets[idx]
        for e in bucket:
            if e == key:
                return True
        return False
        


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)